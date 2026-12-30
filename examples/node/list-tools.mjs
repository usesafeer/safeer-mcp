// List the Safeer MCP tools your API key may use, then search contacts.
//
//   SAFEER_API_KEY=sfr_live_... node list-tools.mjs "Sarah"
//
// Node.js 18+ (built-in fetch), no packages. For an agent that signs in as a person, use an MCP
// client library with OAuth support instead; the requests are the same.

const URL = 'https://api.usesafeer.com/mcp'

async function rpc(method, params) {
  const response = await fetch(URL, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${process.env.SAFEER_API_KEY}`,
      'Content-Type': 'application/json',
      Accept: 'application/json, text/event-stream',
    },
    body: JSON.stringify({ jsonrpc: '2.0', id: 1, method, ...(params ? { params } : {}) }),
  })
  const reply = await response.json()
  if (reply.error) throw new Error(`${method}: ${reply.error.message}`)
  if (!response.ok) throw new Error(`${method}: HTTP ${response.status} ${reply.detail ?? ''}`)
  return reply.result
}

const { tools } = await rpc('tools/list')
for (const tool of tools) {
  const note = tool.description.includes('Needs approval') ? ' (needs approval in Safeer)' : ''
  console.log(`${tool.name.padEnd(32)} ${tool.title}${note}`)
}

const query = process.argv[2]
if (query && tools.some((t) => t.name === 'search_contacts')) {
  const result = await rpc('tools/call', { name: 'search_contacts', arguments: { query } })
  console.log(JSON.stringify(JSON.parse(result.content[0].text), null, 2))
}
