# Connect Safeer to ChatGPT

ChatGPT adds remote MCP servers as **connectors**. Custom connectors are available on ChatGPT's paid
plans; on some plans an admin of your ChatGPT workspace has to allow them first. OpenAI renames these
menus from time to time; if a step looks different, search ChatGPT's help for "custom connector" or
"developer mode".

1. In ChatGPT, open **Settings → Apps & Connectors**. Under **Advanced settings**, turn on
   **Developer mode** if your plan shows it.
2. Choose **Create** (or **Add custom connector**).
3. Name: `Safeer`. MCP server URL: `https://api.usesafeer.com/mcp`. Authentication: **OAuth**.
4. Save. ChatGPT opens **Sign in with Safeer** in a new window.
5. Sign in to Safeer, choose the workspace, and choose **Allow** (tick **read only** if you only want
   ChatGPT to look things up).
6. Back in ChatGPT, turn the Safeer connector on in a chat and ask, for example:
   - "Which customers are still waiting for a reply in Safeer?"
   - "Summarize my latest WhatsApp chat with Sarah Miller."
   - "Draft a broadcast to my VIP customers."

When ChatGPT wants to send a message, launch a broadcast or export contacts, Safeer answers with a
link: open it, check the preview in Safeer and approve it there. ChatGPT can't approve it for you.

**Stop it any time:** in Safeer, **Settings → Connected AI apps → Disconnect**. It stops at once.
