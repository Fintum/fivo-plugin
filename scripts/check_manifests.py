"""Fail when the manifests disagree on the MCP server URL or the version, or break a catalog's limits."""

import json
import re
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
SERVER_URL = "https://core.fivo.ai/mcp/v1"
MAX_REGISTRY_DESCRIPTION = 100
MAX_SKILL_DESCRIPTION = 1024
BLOCK_SCALAR = re.compile(r"[>|][-+0-9]*\s*(#.*)?")
CURSOR_MANIFEST = ".cursor-plugin/plugin.json"
CURSOR_SCHEMA = "scripts/schemas/cursor-plugin.schema.json"
CURSOR_PATH_FIELDS = ("logo", "skills", "mcpServers", "rules", "agents", "commands", "hooks")
MCP_CONFIGS = (".mcp.json", "mcp.json")


def load(relative: str) -> dict:
    return json.loads((ROOT / relative).read_text())


def server_urls() -> dict[str, str]:
    return {
        ".mcp.json": load(".mcp.json")["mcpServers"]["fivo"]["url"],
        "mcp.json": load("mcp.json")["mcpServers"]["fivo"]["url"],
        "gemini-extension.json": load("gemini-extension.json")["mcpServers"]["fivo"]["httpUrl"],
        ".antigravity-plugin/mcp_config.json": load(".antigravity-plugin/mcp_config.json")["mcpServers"]["fivo"]["serverUrl"],
        "server.json": load("server.json")["remotes"][0]["url"],
    }


def versions() -> dict[str, str]:
    marketplace = load(".claude-plugin/marketplace.json")["plugins"][0]["version"]
    manifests = ["plugin.json", ".claude-plugin/plugin.json", CURSOR_MANIFEST,
                 ".antigravity-plugin/plugin.json", "gemini-extension.json", "server.json"]
    found = {name: load(name)["version"] for name in manifests}
    found[".claude-plugin/marketplace.json"] = marketplace
    found[".cursor-plugin/marketplace.json"] = load(".cursor-plugin/marketplace.json")["metadata"]["version"]
    return found


def skill_problems() -> list[str]:
    problems = []
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        front = re.match(r"---\n(.*?)\n---\n", skill.read_text(), re.S)
        if front is None:
            problems.append(f"{skill}: no frontmatter")
            continue
        fields = dict(re.findall(r"^(\w+): (.+)$", front.group(1), re.M))
        if fields.get("name") != skill.parent.name:
            problems.append(f"{skill}: name {fields.get('name')!r} is not its folder {skill.parent.name!r}")
        description = fields.get("description", "")
        if not description:
            problems.append(f"{skill}: no description")
        if BLOCK_SCALAR.fullmatch(description.strip()):
            problems.append(f"{skill}: description must be on one line")
        if len(description) > MAX_SKILL_DESCRIPTION:
            problems.append(f"{skill}: description over {MAX_SKILL_DESCRIPTION} characters")
        if ": " in description:
            problems.append(f"{skill}: description contains ': ', which breaks simple YAML parsers")
    return problems


def path_values(value: object) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [item for item in value if isinstance(item, str)]
    return []


def cursor_path_problems(field: str, value: str) -> list[str]:
    if field == "logo" and value.startswith("https://"):
        return []
    path = PurePosixPath(value.replace("\\", "/"))
    if path.is_absolute() or ".." in path.parts:
        return [f"{CURSOR_MANIFEST}: {field} {value!r} must be relative to the plugin root, without '..'"]
    if not (ROOT / path).exists():
        return [f"{CURSOR_MANIFEST}: {field} {value!r} does not exist"]
    return []


def cursor_problems() -> list[str]:
    """Check the Cursor manifest against the copy of Cursor's schema; CI runs the full schema with Ajv (validate_cursor_schema.mjs)."""
    schema = load(CURSOR_SCHEMA)
    manifest = load(CURSOR_MANIFEST)
    allowed = schema["properties"]
    problems = [f"{CURSOR_MANIFEST}: key {key!r} is not allowed by Cursor's schema" for key in manifest if key not in allowed]
    problems += [f"{CURSOR_MANIFEST}: missing {key!r}" for key in schema["required"] if key not in manifest]
    if not re.fullmatch(allowed["name"]["pattern"], manifest.get("name", "")):
        problems.append(f"{CURSOR_MANIFEST}: name {manifest.get('name')!r} does not match {allowed['name']['pattern']}")

    author_schema = schema["$defs"]["author"]
    author = manifest.get("author", {})
    problems += [f"{CURSOR_MANIFEST}: author.{key} is not allowed (only {', '.join(author_schema['properties'])})"
                 for key in author if key not in author_schema["properties"]]
    problems += [f"{CURSOR_MANIFEST}: author.{key} is missing" for key in author_schema["required"] if key not in author]

    semver = schema["$defs"]["semver"]["pattern"]
    for client, version in manifest.get("minClientVersions", {}).items():
        if version != "never" and not re.fullmatch(semver, version):
            problems.append(f"{CURSOR_MANIFEST}: minClientVersions.{client} {version!r} is neither a version nor 'never'")

    for field in CURSOR_PATH_FIELDS:
        for value in path_values(manifest.get(field)):
            problems += cursor_path_problems(field, value)
    return problems


def mcp_auth_problems() -> list[str]:
    """An auth block without CLIENT_ID leaves the Cursor and Grok Bot plugin without a connector (cursor/plugins#1299)."""
    return [f"{name}: server {server!r} has an auth block without CLIENT_ID; drop it and let the client discover OAuth"
            for name in MCP_CONFIGS
            for server, config in load(name)["mcpServers"].items()
            if "auth" in config and not (config["auth"] or {}).get("CLIENT_ID")]


def main() -> int:
    problems = [f"{name}: {url} is not {SERVER_URL}" for name, url in server_urls().items() if url != SERVER_URL]
    found = versions()
    if len(set(found.values())) != 1:
        problems.append(f"versions differ: {found}")
    if len(load("server.json")["description"]) > MAX_REGISTRY_DESCRIPTION:
        problems.append(f"server.json: description over {MAX_REGISTRY_DESCRIPTION} characters")
    problems += skill_problems()
    problems += cursor_problems()
    problems += mcp_auth_problems()
    for problem in problems:
        print(problem, file=sys.stderr)
    if not problems:
        print(f"Manifests agree on {SERVER_URL} and version {next(iter(found.values()))}.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
