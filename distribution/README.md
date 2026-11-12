# Catalog entries

Files submitted to catalogs that keep their own copy of a server's entry. The server URL and version must match the
manifests at the repository root (`python scripts/check_manifests.py`).

| Catalog | Entry | How it is submitted |
|---|---|---|
| Docker MCP Catalog | `docker/fivo/` | Pull request to `docker/mcp-registry`, adding `servers/fivo/` with these three files (`task remote-wizard` generates the same layout). Docker reviews the OAuth block: Fivo uses OAuth 2.1 with dynamic client registration and CIMD. |
