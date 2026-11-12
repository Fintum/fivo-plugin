"""Fail when the manifests disagree on the MCP server URL or the version, or break a catalog's limits."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVER_URL = "https://core.fivo.ai/mcp/v1"
MAX_REGISTRY_DESCRIPTION = 100
MAX_SKILL_DESCRIPTION = 1024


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
    manifests = ["plugin.json", ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json",
                 ".antigravity-plugin/plugin.json", "gemini-extension.json", "server.json"]
    found = {name: load(name)["version"] for name in manifests}
    found[".claude-plugin/marketplace.json"] = marketplace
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
        if len(fields.get("description", "")) > MAX_SKILL_DESCRIPTION:
            problems.append(f"{skill}: description over {MAX_SKILL_DESCRIPTION} characters")
    return problems


def main() -> int:
    problems = [f"{name}: {url} is not {SERVER_URL}" for name, url in server_urls().items() if url != SERVER_URL]
    found = versions()
    if len(set(found.values())) != 1:
        problems.append(f"versions differ: {found}")
    if len(load("server.json")["description"]) > MAX_REGISTRY_DESCRIPTION:
        problems.append(f"server.json: description over {MAX_REGISTRY_DESCRIPTION} characters")
    problems += skill_problems()
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
