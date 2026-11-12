# Fivo MCP tools

All tools are read-only (`readOnlyHint: true`, `destructiveHint: false`). Ids are opaque: pass them back as returned.
`ent:` is an entity, `fact:` a fact, `src:` a source item from a connected tool, `doc:` a Fivo report.

## Brain

| Tool | What it returns | Main parameters |
|---|---|---|
| `search` | Facts with their sources, entities with their attributes, and source items with an excerpt, each with an id to `fetch` and the URL to act in the source tool | `query` (required), `kinds` (`fact`, `entity`, `source`), `graph` (`org`, `personal`, `all`), `since`, `until`, `providers`, `limit` (1–50, default 10) |
| `fetch` | The full readable text of any id, its URL and metadata. A source also brings, quoted between markers, the text Fivo received from it | `id` (required) |
| `list_entities` | People, companies, projects, deals, decisions, commitments… by name, type, tool or attributes; with `related_to`, the neighbours of one entity and how they relate | `name`, `types`, `related_to`, `relations`, `since`, `providers`, `attributes`, `sort` (`recent`, `mentions`), `graph`, `limit` (1–50), `cursor` |
| `get_brief` | A 360° dossier of one entity: facts by relation, the people, companies and projects around it, its sources by kind, open commitments and what changed recently | `entity` (an `ent:` id, a member's email or an exact name, required), `since` |
| `list_commitments` | Who promised what, whether it is open, kept or dropped, when it is due and which task fulfilled it | `person` (`me` by default, `anyone`, an entity id or a member's email), `status` (`open`, `kept`, `dropped`, `any`), `due_before`, `overdue`, `graph`, `limit`, `cursor` |
| `get_activity` | What happened in a window across every source (counts by family and kind, plus the sources newest first); with `about`, the timeline of one entity | `since` (7 days back by default), `until`, `about`, `providers`, `activity_kinds` (e.g. `task`, `call`, `meeting`, `email`, `note`), `limit` (1–100, default 15), `cursor` |
| `prepare_meeting` | Everything to walk into a calendar event: each attendee's card with recent facts and the commitments they owe, the user's open commitments, previous reports with them | `event_id` from `list_calendar_events` (required) |
| `get_brain_status` | Whether each Brain (organization, personal) is active, building, frozen or waiting, what feeds it, how fresh it is and what it cannot see | — |

Entity types for `list_entities`: `Person`, `Company`, `Project`, `Task`, `Deal`, `Record`, `Document`, `Topic`,
`Decision`, `Challenge`, `Commitment`, `Customer`, `Plan`.

## Fivo reports, tasks and calendar

| Tool | What it returns | Main parameters |
|---|---|---|
| `list_reports` | Fivo's own reports (recorded meetings and uploaded files), most recent first, metadata only | `search_query`, `participant_name` (one name), `date_from`, `date_to`, `limit_days` (60 by default; `null` for all history), `space_id`, `related_to`, `brain`, `limit`, `offset` |
| `get_reports` | One to ten reports by id: summary, chapters, tasks, participants, tags; for one report, its transcript by page or by query; with `brain=true`, what the Brain learned from it | `report_ids` (required, at most 10), `include` (`summary`, `chapters`, `tasks`, `participants`, `tags`, `transcript`), `transcript_page`, `transcript_query`, `brain` |
| `list_tasks` | The action items Fivo took from the user's meetings (open ones by default, full history) | `status`, `assignee`, `due_before`, `overdue`, `limit_days`, `space_id`, `brain`, `limit`, `offset` |
| `list_calendar_events` | The user's calendar events, in the user's timezone (today plus 7 days by default) | `date_from`, `date_to`, `participant`, `brain`, `limit`, `offset` |

## Organization and product

| Tool | What it returns | Main parameters |
|---|---|---|
| `list_org_members` | The active members of the user's organization, with role and owner flag | `brain`, `limit`, `offset` |
| `list_spaces` | The spaces the user can access | — |
| `list_space_members` | The members of one space | `space_id` from `list_spaces` |
| `fivo_knowledge` | How the Fivo product works and how an assistant connects to it | — |
| `fivo_plan` | The plan of the user's Fivo workspace and its state. It never takes payments: plan changes happen in Fivo | — |
