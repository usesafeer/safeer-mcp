# Safeer MCP tools

Generated from Safeer's tool registry; do not edit by hand. Machine-readable copy: [tools.json](tools.json).

**65 tools.** A person's AI app gets only the tools their role allows:

| Role | Tools |
|---|---|
| Owner | 65 |
| Admin | 65 |
| Manager | 62 |
| Team lead | 45 |
| Agent | 44 |

Kinds: **Looks up** runs at once and changes nothing. **Changes, logged** runs at once and is written to the workspace's audit log. **Needs approval** never runs from an AI app: a person approves a preview (recipients, cost, exact text) in Safeer.

Roles: O owner, A admin, M manager, TL team lead, Ag agent.

## Your account and plan

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `create_support_request` | Send a request to Safeer support | Needs approval | O A M TL Ag |
| `get_billing` | See your plan, trial and usage | Looks up | O A |
| `get_my_account` | Check your account and email confirmation | Looks up | O A M TL Ag |
| `get_setup_progress` | See which setup steps are done | Looks up | O A M TL Ag |
| `list_invoices` | List your invoices | Looks up | O A |
| `list_my_support_requests` | See your support requests | Looks up | O A M TL Ag |
| `list_plans` | See Safeer's plans and prices | Looks up | O A M TL Ag |
| `list_whatsapp_numbers` | See your connected WhatsApp numbers | Looks up | O A M TL Ag |
| `resend_confirmation_email` | Send a new email confirmation link | Changes, logged | O A M TL Ag |

## Automation

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `get_automation_rule` | Read an automation rule | Looks up | O A M |
| `list_automation_runs` | See recent automation runs and failures | Looks up | O A M |
| `list_automations` | List your automations | Looks up | O A M |
| `trigger_automation` | Start an automation | Needs approval | O A M |

## Broadcasts

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `create_broadcast_draft` | Prepare a broadcast to a segment, tag or list of contacts | Changes, logged | O A M |
| `get_broadcast_stats` | See how a broadcast performed | Looks up | O A M |
| `launch_broadcast` | Launch a broadcast | Needs approval | O A M |
| `list_broadcasts` | List your broadcasts | Looks up | O A M |

## Chatbot and automation builder

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `draft_automation_rule` | Draft an automation rule from a description | Changes, logged | O A M |
| `draft_chatbot` | Draft a chatbot from a description | Changes, logged | O A M |
| `edit_chatbot_draft` | Change a chatbot draft | Changes, logged | O A M |
| `get_ai_build_status` | Check on a chatbot or automation the AI is drafting | Looks up | O A M |
| `get_chatbot` | Read a chatbot and its steps | Looks up | O A M |
| `suggest_chatbot_improvements` | Suggest improvements to a chatbot | Changes, logged | O A M |

## Contacts

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `add_contact_note` | Add a note to a contact | Changes, logged | O A M TL Ag |
| `add_contact_tags` | Tag a contact | Changes, logged | O A M TL Ag |
| `count_segment` | Count the contacts in a segment | Looks up | O A M TL Ag |
| `create_contact` | Add a new contact | Changes, logged | O A M TL Ag |
| `create_segment` | Create a segment from tags or activity | Changes, logged | O A M TL |
| `create_tag` | Create a tag | Changes, logged | O A |
| `explain_import_review` | Explain a contact import and its red cells | Looks up | O A M |
| `export_contacts` | Export contacts to a file | Needs approval | O A M |
| `find_contact_by_field` | Find a contact by phone, email or one of your custom fields | Looks up | O A M TL Ag |
| `get_contact` | Show a contact's details | Looks up | O A M TL Ag |
| `link_to_contacts` | Open Contacts with filters | Looks up | O A M TL Ag |
| `list_contact_fields` | List your custom contact fields | Looks up | O A M TL Ag |
| `list_contact_notes` | Read a contact's notes | Looks up | O A M TL Ag |
| `list_segments` | List your segments | Looks up | O A M TL Ag |
| `list_tags` | List your tags | Looks up | O A M TL Ag |
| `search_contacts` | Find contacts by name, phone number, email or tag | Looks up | O A M TL Ag |
| `search_notes` | Search contact notes | Looks up | O A M TL Ag |
| `update_contact` | Update a contact's name, phone, email or other details | Changes, logged | O A M TL Ag |
| `update_contacts_in_bulk` | Change many contacts at once (for example everyone with plan = gold) | Needs approval | O A M TL Ag |

## Conversations

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `add_internal_note` | Add an internal note for your team | Changes, logged | O A M TL Ag |
| `assign_conversation` | Assign a conversation to a teammate or team | Changes, logged | O A M TL Ag |
| `get_conversation` | Show a conversation's details | Looks up | O A M TL Ag |
| `get_messages` | Read the messages of a conversation | Looks up | O A M TL Ag |
| `resolve_conversation` | Resolve (close) a conversation | Changes, logged | O A M TL Ag |
| `search_conversations` | Find conversations, e.g. customers still waiting for a reply | Looks up | O A M TL Ag |
| `suggest_reply` | Suggest a reply to a customer | Looks up | O A M TL Ag |
| `summarize_conversation` | Summarize a conversation | Looks up | O A M TL Ag |

## General

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `translate_text` | Translate text | Looks up | O A M TL Ag |

## Messages

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `send_message` | Reply to a customer with a text message | Needs approval | O A M TL Ag |
| `send_template` | Send an approved template message | Needs approval | O A M TL Ag |

## Reports

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `report_agents` | Agent performance: response times, resolved chats, workload | Looks up | O A M TL Ag |
| `report_broadcasts` | Broadcast results for a period | Looks up | O A M TL Ag |
| `report_messaging` | Delivery report: sent, delivered, read, failed and cost | Looks up | O A M TL Ag |
| `report_overview` | Overview of conversations, response times and spend | Looks up | O A M TL Ag |

## Tasks

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `complete_task` | Mark a task done | Changes, logged | O A M TL Ag |
| `create_followup_task` | Create a task or a follow-up reminder | Changes, logged | O A M TL Ag |
| `list_tasks` | List tasks | Looks up | O A M TL Ag |

## Team

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `list_members` | List your teammates | Looks up | O A M TL Ag |
| `list_teams` | List your teams | Looks up | O A M TL Ag |

## Templates

| Tool | What it does | Kind | Roles |
|---|---|---|---|
| `create_template` | Draft and submit a new template | Needs approval | O A M |
| `get_template_status` | Check whether a template is approved | Looks up | O A M TL Ag |
| `list_templates` | List your WhatsApp templates | Looks up | O A M TL Ag |
