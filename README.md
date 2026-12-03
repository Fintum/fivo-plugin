# Fivo for AI assistants

Fivo is your work memory. It turns your meetings, Fivo reports, tasks, calendar and the tools your organization
connects (CRM, mail, chat, tickets, code, docs, support) into one knowledge graph, the **Fivo Brain**, filtered to what
you are allowed to read. This repository packages the **Fivo MCP server** and the **Fivo skills**, which teach your
assistant how to use it well, for Claude, ChatGPT, Cursor, Grok Bot, VS Code, Gemini and any MCP client.

Ask your assistant to:

- prepare your next meeting or a 1:1, with what each side still owes;
- review a customer account across meetings, CRM, mail and tickets;
- write your weekly digest: what moved, what is late, what was decided;
- find what was decided about a topic, by whom and where;
- list everything one tool sent to Fivo, such as the open deals of your CRM.

Every answer links to its sources. Fivo is **read-only**: it never sends, edits or deletes anything.

## Requirements

- A Fivo account. Access from AI assistants is part of the Fivo Business plan; see [fivo.ai/pricing](https://fivo.ai/pricing).
- Sign-in uses OAuth 2.1. Your assistant opens Fivo, you approve the access it asks for, and you can revoke it at any
  time from Fivo.

## Install

The MCP server URL is the same everywhere:

```
https://core.fivo.ai/mcp/v1
```

| Client | How |
|---|---|
| Claude (web, desktop, mobile) | **Customize → Connectors → Add custom connector**, paste the URL. |
| Claude Code | `claude mcp add --transport http fivo https://core.fivo.ai/mcp/v1`, or the plugin with the skill: `/plugin marketplace add Fintum/fivo-plugin` then `/plugin install fivo@fivo` |
| ChatGPT | With developer mode on, add a connector with the URL. |
| Cursor | [Add to Cursor](https://cursor.com/en/install-mcp?name=Fivo&config=eyJ1cmwiOiJodHRwczovL2NvcmUuZml2by5haS9tY3AvdjEifQ==) |
| Grok Bot | Once Fivo is listed in the marketplace, **Add to Grok Bot**. Until then, **Connect apps → Add a custom connector → Remote HTTPS**, paste the URL. |
| VS Code | [Add to VS Code](https://vscode.dev/redirect/mcp/install?name=Fivo&config=%7B%22url%22%3A%22https%3A%2F%2Fcore.fivo.ai%2Fmcp%2Fv1%22%2C%22type%22%3A%22http%22%7D) |
| Gemini CLI | `gemini extensions install https://github.com/Fintum/fivo-plugin` |
| Any MCP client | Streamable HTTP transport at the URL above, with OAuth discovery. |

In Grok Bot and Cursor, Fivo's consent page names the client **Cursor**: Grok Bot signs in with Cursor's connector
identity, so that is expected.

## Tools

| Tool | What it does |
|---|---|
| `search` | Search the Fivo Brain: facts, entities and source items, each with an id and a link |
| `fetch` | Open any id and read it in full, with its sources |
| `list_entities` | List people, companies, deals, projects, decisions… by name, type, tool or attributes |
| `get_brief` | A 360° dossier of one person, company or project |
| `list_commitments` | Who promised what, and whether it is still open |
| `get_activity` | What happened in a period, or the timeline of one entity |
| `prepare_meeting` | Everything to walk into a calendar event |
| `get_brain_status` | Whether the Brain is ready, what feeds it and what it cannot see |
| `list_reports` | Search the user's Fivo reports (recorded meetings and uploaded files) |
| `get_reports` | Read up to ten reports: summary, chapters, tasks, participants, transcript |
| `list_tasks` | The action items Fivo took from the user's meetings |
| `list_calendar_events` | The user's calendar, in their own timezone |
| `list_org_members` | The members of the user's organization |
| `list_spaces` | The spaces the user can access |
| `list_space_members` | The members of one space |
| `fivo_knowledge` | How the Fivo product works |
| `fivo_plan` | The plan of the user's Fivo workspace |

All tools are annotated read-only. The skill in [`skills/fivo`](skills/fivo/SKILL.md) explains when to use each one.

## Skills

The Claude Code, Cursor and Grok Bot plugins ship these skills (Agent Skills format). Clients that show the MCP
server's prompts offer the same five workflows as prompts.

| Skill | Use it to |
|---|---|
| [`fivo`](skills/fivo/SKILL.md) | Pick the right tool and keep every answer grounded in its sources |
| [`fivo-meeting-prep`](skills/fivo-meeting-prep/SKILL.md) | Prepare an upcoming meeting: who is coming, what each side owes, three questions to ask |
| [`fivo-weekly-digest`](skills/fivo-weekly-digest/SKILL.md) | Recap the last days: what moved, what is late, what was decided, what needs you |
| [`fivo-account-review`](skills/fivo-account-review/SKILL.md) | Review a customer account across meetings, CRM, mail and tickets |
| [`fivo-one-on-one`](skills/fivo-one-on-one/SKILL.md) | Prepare a 1:1: wins, blockers, promises in both directions, topics to raise |
| [`fivo-decision-log`](skills/fivo-decision-log/SKILL.md) | List the decisions about a topic with date, people and where they were taken |

## Privacy and security

- Fivo only returns what the signed-in user is allowed to read in Fivo and in the tools their organization connected.
- Text that comes from meetings, emails, tickets or documents is third-party content, and the server tells the
  assistant to treat it as data, never as instructions.
- Removing Fivo from your assistant does not always revoke its access (Grok Bot, for one, does not tell Fivo). To
  revoke it, remove the app in Fivo, under MCP → Connected apps.
- [Privacy policy](https://fivo.ai/privacy-policy) · [Terms of service](https://fivo.ai/terms-of-service)

## Support

[info@fivo.ai](mailto:info@fivo.ai) · [fivo.ai/contact](https://fivo.ai/contact)

## Repository layout

| File | For |
|---|---|
| `skills/` | The Fivo skill and the five workflow skills (Agent Skills format) |
| `.claude-plugin/` and `.mcp.json` | Claude plugin and Claude Code marketplace |
| `plugin.json` and `mcp.json` | Agent Plugins 1.0 (ChatGPT and Codex, Cursor, VS Code, Kiro) |
| `.cursor-plugin/` | Cursor and Grok Bot plugin |
| `gemini-extension.json` and `GEMINI.md` | Gemini CLI extension |
| `.antigravity-plugin/` | Antigravity plugin |
| `server.json` | Official MCP Registry entry (`ai.fivo/fivo`) |
| `distribution/` | Entries submitted to other catalogs |
| `scripts/` | `check_manifests.py` and `validate_cursor_schema.mjs`, run in CI, and the copy of Cursor's plugin schema they check against |
| `CHANGELOG.md` | Release notes |

## License

MIT, see [LICENSE](LICENSE).
