# Safeer MCP server

Use [Safeer](https://usesafeer.com/), the WhatsApp team inbox, from ChatGPT, Claude, Cursor, VS Code
or your own AI agent. Safeer's MCP server gives an AI app the same 65 tools as Safeer AI in the
dashboard: find conversations and contacts, summarize chats, prepare broadcasts, build chatbots and
automations, and read reports, limited to what the signed-in person's role allows.

```
https://api.usesafeer.com/mcp
```

This repository holds the documentation, the tool list and examples. The server is hosted by Safeer;
there is nothing to install.

## Connect in a minute

| App | How |
|---|---|
| ChatGPT | [docs/connect-chatgpt.md](docs/connect-chatgpt.md): add a connector with the address above, then sign in |
| Claude (claude.ai, Desktop, mobile) | [docs/connect-claude.md](docs/connect-claude.md): Settings → Connectors → Add custom connector |
| Claude Code | `claude mcp add --transport http safeer https://api.usesafeer.com/mcp`, then `/mcp` to sign in |
| Cursor, VS Code | [docs/connect-cursor-vscode.md](docs/connect-cursor-vscode.md) |
| Your own agent or server | [docs/api-keys.md](docs/api-keys.md): a Safeer API key as `Authorization: Bearer` |

When you connect, the app opens **Sign in with Safeer**: you sign in (with your two-step code if
you use one), choose the workspace, see how many actions your role allows, and choose
**Allow**, optionally **read only**. Nothing is shared until you allow it.

## What it can do, by role

Every person signs in as themselves, so an AI app can never do more than they can in Safeer:

| Role | Tools | For example |
|---|---|---|
| Owner, Admin | 65 | everything below, including billing and exports |
| Manager | 62 | everything except billing, invoices and creating tags |
| Team lead | 45 | the team's conversations; no broadcasts, templates, chatbots, automations or exports |
| Agent | 44 | their own conversations and contacts; no broadcasts, templates, chatbots, automations or exports |

The full list, with each tool's kind and roles: [TOOLS.md](TOOLS.md) ([tools.json](tools.json) for
programs). Both are generated from Safeer's code and checked by its tests, so they can't drift.

## What it never does on its own

Each tool is one of three kinds:

- **Looks up** (40 tools): reads and changes nothing.
- **Changes, logged** (17): small changes such as tagging a contact or assigning a chat. They run at
  once and are recorded in the workspace's audit log.
- **Needs approval** (8): sending a message or template, launching a broadcast, submitting a
  template, exporting or bulk-changing contacts, starting an automation, and writing to Safeer
  support. These **never run from an AI app**. They wait in Safeer as a preview (who gets it,
  the cost, the exact text) until a person approves it in the dashboard. The AI app gets a link to
  that approval, never a result.

Chatbots and automations it drafts start switched off; broadcasts it prepares send nothing.

## Security

- OAuth 2.1 with PKCE, short-lived tokens (1 hour), refresh tokens that are replaced on every use,
  and theft detection: if an old refresh token is used again, everything from that sign-in stops.
- Tokens work only at `https://api.usesafeer.com/mcp`, and only for one person in one workspace.
- Removing or deactivating a person, or changing their role, takes effect on the next request.
- Workspace owners choose who may connect AI apps (everyone by role, managers and above, or no one)
  and can disconnect anyone's app in **Settings → Connected AI apps**.
- The server tells AI apps to treat text in customer messages as data, not instructions. And
  because sending and exporting always need a person's approval, a message written to trick the
  AI can't make it send or export anything by itself.

Details: [docs/security.md](docs/security.md). To report a problem: [SECURITY.md](SECURITY.md).

## Technical details

| | |
|---|---|
| Address | `https://api.usesafeer.com/mcp` |
| Transport | Streamable HTTP, JSON-RPC 2.0, JSON responses (no server-sent events) |
| Methods | `initialize`, `ping`, `tools/list`, `tools/call` |
| Protocol versions | 2025-06-18, 2025-03-26, 2024-11-05 |
| Sign-in | OAuth 2.1 + PKCE (discovery: `/.well-known/oauth-protected-resource`, RFC 9728; dynamic client registration, RFC 7591), or a Safeer API key |
| Tool hints | `readOnlyHint` and the words "Needs approval in the Safeer dashboard" on approval tools |
| Not offered | resources, prompts, server-sent events |
| REST API | [api.usesafeer.com/v1/docs](https://api.usesafeer.com/v1/docs) |

## Price

The MCP server, the API and Safeer AI come with every Safeer plan and the 30-day free trial, under
fair use. See [usesafeer.com/pricing](https://usesafeer.com/pricing/).

## Help

Email [hello@usesafeer.com](mailto:hello@usesafeer.com). Every customer gets up to 5 hours of an
engineer's help to connect their systems, free. More: [usesafeer.com/ai](https://usesafeer.com/ai/)
and [usesafeer.com/trust](https://usesafeer.com/trust/).
