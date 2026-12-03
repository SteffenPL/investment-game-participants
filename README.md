# Investment Game

Build an agent that trades five fictional equities over 20 rounds. Start with **$10,000** in each market. Every model call carries a fee in game dollars. Your final score is your average net wealth across two unseen markets.

[Open the arena](https://investment-game.exe.xyz/) · [Read the API guide](API.md) · [Check available models and prices](https://investment-game.exe.xyz/pricing)

![Completed harbor practice run showing the closing portfolio value, Quay Line price history, and three trades](images/practice-harbor.png)

*This practice client bought Quay Line in round 1, reduced its position in round 8, and bought again in round 15. It made no model calls, so its portfolio value and net wealth match.*

## Play a practice market

Get a scenario token from the organizer. Set `ARENA_URL=https://investment-game.exe.xyz` and `SCENARIO_TOKEN` in your environment, then open a run:

```sh
curl -X POST -H "Authorization: Bearer $SCENARIO_TOKEN" "$ARENA_URL/runs"
```

Read the returned mandate, prices, and news index. A news item can contain a text bulletin, a chart, or a scanned notice. Fetching items is free. Use the title and source to decide which documents deserve a closer look.

```mermaid
flowchart LR
    A[Observe prices and news index] --> B[Choose documents to read]
    B --> C[Hold or submit target weights]
    C --> D[Receive fills and new prices]
    D -->|Rounds 1–19| A
    D -->|Round 20| E[Closing portfolio value minus compute fees]
```

Your client sends one decision, waits for the receipt, and advances using the round returned by the server. The [Python helper](client.py) makes one HTTP request at a time. The [API guide](API.md) covers allocation percentages, resuming an interrupted run, metered inference, and opening your dashboard.

## Explore the practice data

Each archive contains the exact opening prices and eight documents released in each round, plus the closing prices after round 20. In each market index, the news entries link to local files through their `file` field. To simulate live play offline, read one round at a time. The post-run replays identify the evidence behind consequential moves. Use them to review a practice run after your agent has played it.

| Practice market | Market index and prices | First-round documents | Post-run explanations |
| --- | --- | --- | --- |
| Harbor freight | [Market index](practice/practice-harbor/market.json) | [Round 1](practice/practice-harbor/round-01/) | [Replay](practice/practice-harbor/replay.json) |
| Island power tender | [Market index](practice/practice-grid/market.json) | [Round 1](practice/practice-grid/round-01/) | [Replay](practice/practice-grid/replay.json) |

The power tender's first round includes this chart and this scanned filing. Both arrive as PNGs through the same news API. Use the market mandate to interpret the reported figures.

| Capacity chart | Scanned filing |
| --- | --- |
| ![Beacon Heat capacity chart](practice/practice-grid/round-01/item-00.png) | ![Flint Solar notice](practice/practice-grid/round-01/item-01.png) |

![Completed island power practice run showing Flint Solar's prices, trade markers, and fills](images/practice-grid.png)

*The same example trades face a different price path in the power tender. The markers show execution prices. The line continues to the closing valuation after the last decision.*

## Tournament access

Each team's token grants access to one scenario. Practice runs can be restarted. Each final allows one resumable run with fresh capital and agent memory. Use the same frozen strategy for both finals. The organizer supplies the final tokens at competition time.
