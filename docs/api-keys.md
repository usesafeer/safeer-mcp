# Use the MCP server with an API key

Use an API key when no person is there to sign in: your own agent on a server, a scheduled job,
a CI pipeline. People using ChatGPT, Claude, Cursor or VS Code should sign in instead (no key to
keep safe, and it stops when they leave).

## Get a key

1. In Safeer, open **Settings → Developers** (workspace owners and admins).
2. **Create key**, give it a name you'll recognise, tick only the permissions the agent needs
   (for example *Read contacts* and *Read conversations*), and choose when it expires.
3. Copy the key once: it starts with `sfr_live_` and isn't shown again.

The key acts as the person who made it and can never do more than both their role and the ticked
permissions allow. Actions that need approval wait in Safeer for a person, exactly as with sign-in.

## Call it

```bash
curl https://api.usesafeer.com/mcp \
  -H "Authorization: Bearer $SAFEER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

The server is stateless: `initialize` is supported but not required before `tools/list` or
`tools/call`. Examples in Python and Node.js: [../examples](../examples).

## Limits

300 requests a minute per key and 600 per workspace. Each response carries `RateLimit-Limit`,
`RateLimit-Remaining` and `RateLimit-Reset`; a `429` comes with `Retry-After`.

## If a key leaks

Revoke it in **Settings → Developers**. It stops at once.
