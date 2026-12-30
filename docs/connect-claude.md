# Connect Safeer to Claude

Works in claude.ai, Claude Desktop and the Claude mobile apps (a connector added on the web is
available in the apps too). On Team and Enterprise plans an owner may need to add the connector for
the organization first.

1. In Claude, open **Settings → Connectors** and choose **Add custom connector**.
2. Name: `Safeer`. Remote MCP server URL: `https://api.usesafeer.com/mcp`. Leave the advanced
   OAuth fields empty: Claude registers itself.
3. Choose **Add**, then **Connect**. Claude opens **Sign in with Safeer**.
4. Sign in to Safeer, choose the workspace, and choose **Allow** (or **read only**).
5. In a chat, open the tools menu, make sure Safeer is on, and ask, for example:
   - "Which agent had the slowest response time this week?"
   - "Find the contact with phone number +1 415 555 0134 and tag them VIP."
   - "Build a chatbot that asks for the order number and hands the chat to my team."

Actions that need approval (sending, launching, exporting) wait in Safeer until a person approves
them in the dashboard; Claude gets a link to the approval.

**Claude Code:**

```bash
claude mcp add --transport http safeer https://api.usesafeer.com/mcp
```

Then type `/mcp` in Claude Code, pick `safeer` and sign in. For a machine without a browser, use an
API key instead ([api-keys.md](api-keys.md)):

```bash
claude mcp add --transport http safeer https://api.usesafeer.com/mcp \
  --header "Authorization: Bearer sfr_live_..."
```

**Stop it any time:** in Safeer, **Settings → Connected AI apps → Disconnect**.
