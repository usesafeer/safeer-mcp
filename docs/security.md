# How Safeer keeps AI apps in check

## Who the AI acts as

An AI app always acts as **one person in one workspace**: the person who signed in (or who made the
API key). Every request checks, live, that this person is still an active member, what their role
allows, and which data that role may see. A tool their role can't use is not even listed to the app.

## Sign in with Safeer (OAuth 2.1)

| | |
|---|---|
| Flow | Authorization code with PKCE (S256 only). No implicit flow, no passwords given to the app |
| Discovery | `/.well-known/oauth-protected-resource` (RFC 9728) → `/.well-known/oauth-authorization-server` (RFC 8414) |
| App registration | Dynamic client registration (RFC 7591), rate-limited. Registering grants nothing: a person must still allow the app |
| Where you're sent back | Only to an address the app registered: `https://` anywhere, `http://` only on your own computer, or an app's own scheme. The consent page shows it in plain words, and marks apps Safeer recognises (ChatGPT, Claude, VS Code) |
| Codes | One use, 60 seconds. A second use cancels everything issued from that sign-in |
| Access tokens | 1 hour. Bound to `https://api.usesafeer.com/mcp` (RFC 8707); refused by Safeer's other APIs |
| Refresh tokens | 30 days, replaced on every use. An old one used again cancels the whole sign-in (theft detection) |
| Storage | Codes, tokens and client secrets are kept only as SHA-256 hashes |
| Revocation | RFC 7009 endpoint for apps; **Settings → Connected AI apps → Disconnect** for people |
| Consent page | Part of the Safeer dashboard, protected against cross-site requests |

## What an AI app can't do

- **Approve its own actions.** Sending messages or templates, launching broadcasts, submitting
  templates, exporting or bulk-changing contacts and starting automations create a pending action
  with a preview. Only a person signed in to the Safeer dashboard can approve it.
- **Reach another workspace.** A token belongs to one workspace; ids from another one are not found.
- **Outlive the person's access.** Removing or deactivating a member, or a workspace owner switching
  AI apps off for that role, stops their apps on the next request.
- **Do more than the role.** Agents see only their own conversations, team leads their team's;
  people who see customers' numbers masked get them masked through MCP too.

## Workspace controls

Owners and admins choose in **Settings → Connected AI apps**:

- who may connect AI apps: everyone (each limited by their role), managers and above, or no one;
- see every connected app in the workspace, who connected it and when it was last used;
- disconnect any of them.

Connecting, disconnecting and policy changes are written to the audit log.

## Your data

Safeer's own AI features send text to AI providers that don't keep it or train on it
([privacy policy](https://usesafeer.com/privacy/#ai)). What an outside AI app (ChatGPT, Claude…)
does with the answers it reads from Safeer is governed by that app's terms and your settings there.

## Report a problem

[SECURITY.md](../SECURITY.md).
