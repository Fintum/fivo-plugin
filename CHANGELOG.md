# Changelog

## 1.1.0

- `.cursor-plugin/marketplace.json`, so the repository can be imported as a team marketplace in Grok Bot and Cursor.
- Grok Bot: the Cursor plugin follows the schema of Cursor's plugin catalog, which Grok Bot installs from. `author`
  keeps only `name` and `email` (info@fivo.ai), and the manifest adds `category`, `tags` and
  `minClientVersions.cursor` 3.13.0. There is no `auth` block: the client discovers OAuth from the server URL.
- Five workflow skills for clients that do not show the MCP server's prompts, such as Grok Bot: `fivo-meeting-prep`,
  `fivo-weekly-digest`, `fivo-account-review`, `fivo-one-on-one` and `fivo-decision-log`.
- The `fivo` skill points to them, and says that in Grok Bot and Cursor Fivo's consent page names the client "Cursor".
- `scripts/check_manifests.py` checks the Cursor manifest against a copy of Cursor's schema
  (`scripts/schemas/cursor-plugin.schema.json`: keys, author, name, client versions and paths) and fails on an MCP
  `auth` block without `CLIENT_ID`, and a skill whose `description` is not on one line. CI also validates the manifest
  against that schema with Ajv and its formats, as Cursor's catalog does (`scripts/validate_cursor_schema.mjs`), and
  fails when the copy drifts from Cursor's schema on `main`.
- README: how to install in Grok Bot and the list of skills.

## 1.0.1 — 2026-11-12

- OpenAI's short description is 30 characters or fewer, as its portal requires: "Work memory, with sources".
- Every manifest moves to 1.0.1, to submit it to OpenAI as a new version over the 1.0.0 draft.

## 1.0.0 — 2026-11-12

- The Fivo MCP server (`https://core.fivo.ai/mcp/v1`) and the `fivo` skill, packaged for Claude, Claude Code, ChatGPT,
  Cursor, VS Code, Gemini CLI, Antigravity, the official MCP Registry (`ai.fivo/fivo`) and the Docker MCP Catalog.
- Fivo's official logo (square SVG and 512 px PNG) and support at info@fivo.ai.
- Suggested prompts that fit any account, and OpenAI review test cases on the review account's own reports.
- `scripts/check_manifests.py` keeps the server URL and the version equal across manifests in CI, and a `v*` tag
  publishes the entry to the MCP Registry.
