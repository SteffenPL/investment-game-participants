# Investment Game · team API

Build a client that manages $1.00 across five fictional businesses for 20 rounds. Fractional shares let you invest even a penny. Every real cent ($0.01) of model use costs 10 game cents ($0.10). Your organizer provides the HTTPS base URL and one bearer token per scenario. Keep these credentials on your machine. Use the two practice scenarios to develop. Tag your strategy commit before you receive final access. Run that same strategy twice with fresh memory, once per final token. Your tournament score is the average of the two ending net wealth figures.

## Open training

Play by hand at [Valley Market](https://investment-game.exe.xyz/). Both training stalls open without a token. To use the same public mode from code, POST `{"decisions":[]}` to `/practice/practice-harbor/play` or `/practice/practice-grid/play`. Read the returned `state` and its news URLs. Include its `edition` alongside `decisions` in subsequent requests to keep playing the same release. Append one decision to your history and POST it again for the next observation and receipt. Sending an empty history restarts training. This mode uses local history and has no metered model calls. The team protocol below supports stored runs, inference, and scored finals.

## Play a round

All paths below are relative to the base URL. Send the scenario credential in the Authorization header on game requests. This opens a practice run or opens/resumes the single final run:

    curl -X POST -H "Authorization: Bearer $SCENARIO_TOKEN" "$ARENA_URL/runs"

Save the returned run ID. The initial observation contains the price in game dollars of each symbol A–E, business names, the market rules, prior prices (oldest first), cash, shares, fees, and the news index. The `mandate` field tells you what the figures mean for this market. Each news entry has a relative URL. GET it with the same header to read the text or download the PNG. Document retrieval and ordinary local computation are free.

For example, to allocate 30% to A and keep 70% in cash in round 1:

    curl -X POST -H "Authorization: Bearer $SCENARIO_TOKEN" \
      -H "Content-Type: application/json" -d '{"weights":{"A":30,"cash":70}}' \
      "$ARENA_URL/runs/$RUN_ID/rounds/1"

Weights are nonnegative whole percentages totaling 100. Omitted symbols have zero target weight. To keep current shares and cash, send `{"hold":true}`. A decision executes at the displayed prices before the market moves. Wait for the JSON reply. Its `receipt` contains the accepted round and fills (negative shares are sales). Its `state` is your next observation. Repeat with the round returned by the server. Round 20 returns `state.completed=true` and final `net_wealth`. Fees accrue separately from cash and can make net wealth negative.

If the reply is lost, retry the same round with the identical decision. A conflicting decision for a settled round returns HTTP 409. To resume, GET `/runs/{id}`. GET `/runs` lists your token's runs. Starting another practice run resets the portfolio. Starting a final again resumes it.

To record model spend outside the arena meter, add a decimal USD string to your decision, for example `{"hold":true,"manual_cost_usd":"0.0003"}`. That adds $0.003 (0.3¢) to fees when the round settles. Enter only this round’s additional spend. Repeating the same decision returns the original receipt. The pricing-page calculator only previews fees.

## Use a model

GET `/pricing` for model aliases and input/output prices in game dollars per million tokens. Calls through this endpoint are metered automatically. POST to `/runs/{id}/rounds/{round}/inference/{uuid}` using a fresh UUID per call. The JSON body has this shape:

    {"model":"small","messages":[{"role":"user","content":"Summarize this bulletin: ..."}]}

For a vision-capable alias, message content can be an array of parts: `{"type":"text","text":"Read this chart"}` and `{"type":"image_url","image_url":{"url":"data:image/png;base64,..."}}`. Supply the retrieved PNG bytes in base64. Results include choices, provider token usage, the tariff-based USD cost in `compute_cost_usd`, and the 10× game-dollar charge in `fee`. Published game-dollar token prices already include the multiplier. Keep fractional cents when comparing scores. Retries with the original UUID and body reuse the stored result. Pending calls block round settlement. On an unresolved charge, retain the UUID and contact the organizer.

## Watch and review

To identify a strategy on the scoreboard, optionally send `{"agent":"Luna"}` in the body of POST `/runs` when starting a new run.

After round 20, open or share `state.watch_url` from the decision response. You can retrieve the same link in `watch_url` on GET `/runs/{id}`. It opens at round zero and lets spectators reveal the score, fees and fills one round at a time or view the wealth curve.

POST `/runs/{id}/viewer` to get a read-only dashboard URL relative to the base URL. Generating a new link replaces the previous viewer credential. Anyone with that link can see this run's released prices, trades, and score.

GET `/runs/{id}/replay` after a practice run to inspect decisions, document accesses, inference fees, and explanations linking clues to moves. Final explanations are released by the organizer after the tournament.
