"""Single-request helper. The team's strategy owns the decision loop and retries."""

import json
import os
from urllib.request import Request, urlopen


def arena_request(method, path, payload=None):
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError("Use a path relative to the arena.")
    data = None if payload is None else json.dumps(payload).encode()
    req = Request(
        os.environ["ARENA_URL"].rstrip("/") + path,
        method=method,
        data=data,
        headers={
            "Authorization": "Bearer " + os.environ["SCENARIO_TOKEN"],
            "Content-Type": "application/json",
        },
    )
    with urlopen(req, timeout=210) as response:
        if response.headers.get_content_type() == "application/json":
            return json.load(response)
        return response.read()
