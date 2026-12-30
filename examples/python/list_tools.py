"""List the Safeer MCP tools your API key may use, then search contacts.

    SAFEER_API_KEY=sfr_live_... python list_tools.py "Sarah"

Standard library only (Python 3.10+). For an agent that signs in as a person, use an MCP client
library with OAuth support instead; the requests are the same.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request

URL = "https://api.usesafeer.com/mcp"


def rpc(method: str, params: dict | None = None) -> dict:
    body = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        body["params"] = params
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {os.environ['SAFEER_API_KEY']}",
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        reply = json.load(response)
    if "error" in reply:
        raise SystemExit(f"{method}: {reply['error']['message']}")
    return reply["result"]


def main() -> None:
    tools = rpc("tools/list")["tools"]
    for tool in tools:
        note = " (needs approval in Safeer)" if "Needs approval" in tool["description"] else ""
        print(f"{tool['name']:32} {tool['title']}{note}")
    query = sys.argv[1] if len(sys.argv) > 1 else ""
    if query and any(t["name"] == "search_contacts" for t in tools):
        result = rpc("tools/call", {"name": "search_contacts", "arguments": {"query": query}})
        print(json.dumps(json.loads(result["content"][0]["text"]), indent=2))


if __name__ == "__main__":
    main()
