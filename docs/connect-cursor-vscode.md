# Connect Safeer to Cursor or VS Code

Both sign you in with Safeer the first time they use the server.

## Cursor

Add to `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "safeer": { "url": "https://api.usesafeer.com/mcp" }
  }
}
```

Open **Cursor Settings → MCP**, find `safeer` and choose **Connect** (or **Log in**) to sign in.

## VS Code (GitHub Copilot agent mode)

Add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "safeer": { "type": "http", "url": "https://api.usesafeer.com/mcp" }
  }
}
```

Start the server from the file (the **Start** link above it) and allow the sign-in when VS Code asks.

## With an API key instead

For a shared machine or a setup without a browser, use a Safeer API key
([api-keys.md](api-keys.md)) and add a header:

```json
{
  "mcpServers": {
    "safeer": {
      "url": "https://api.usesafeer.com/mcp",
      "headers": { "Authorization": "Bearer ${env:SAFEER_API_KEY}" }
    }
  }
}
```

Keep the key in an environment variable, never in a file you commit.
