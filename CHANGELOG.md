# Changelog

## 1.0.0 (2027-01)

- Sign in with Safeer (OAuth 2.1 + PKCE, dynamic client registration) so ChatGPT, Claude, Cursor
  and VS Code can connect with just the server address. Every role can connect, limited by its role.
- Workspace policy for who may connect AI apps, and Settings → Connected AI apps to disconnect them.
- 65 tools (see TOOLS.md). `get_number_connection` stays in the dashboard only.

## 0.9.0 (2026-12-15)

- MCP server at `https://api.usesafeer.com/mcp` with API-key sign-in, the same tools as Safeer AI,
  and the approval rule for sending, broadcasts and exports.
