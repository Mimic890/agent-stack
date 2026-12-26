#!/usr/bin/env python3
"""Refresh GitHub stats in stack.yaml and regenerate README.md.

Usage: python scripts/sync.py [--no-network]
"""
from __future__ import annotations

import datetime as dt
import re
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

from ruamel.yaml import YAML
from ruamel.yaml.scalarstring import FoldedScalarString

ROOT = Path(__file__).resolve().parent.parent
STACK = ROOT / "stack.yaml"
README = ROOT / "README.md"
API = "https://api.github.com/repos/{}"
TIMEOUT = 20


def fetch_repo(repo: str, token: str | None) -> dict | None:
    headers = {"User-Agent": "agent-stack-sync", "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(API.format(repo), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return json.load(r)
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
        print(f"  ! {repo}: {e}", file=sys.stderr)
        return None


def sync_stats(data, offline: bool) -> bool:
    """Update the auto `github:` block of every entry. Returns True if anything changed."""
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    today = dt.date.today()
    changed = False
    for e in data.get("entries", []):
        gh = e.get("github")
        if not gh or not gh.get("repo"):
            continue
        if offline:
            continue
        info = fetch_repo(str(gh["repo"]), token)
        if info is None:
            continue
        new = {
            "stars": info.get("stargazers_count", gh.get("stars")),
            "pushed": str(info.get("pushed_at") or "")[:10],
            "license": ((info.get("license") or {}).get("spdx_id") or "none"),
        }
        if new["license"] == "NOASSERTION":
            new["license"] = "custom"
        for k, v in new.items():
            if k == "pushed":
                v = dt.date.fromisoformat(v) if v else gh.get("pushed")
            if gh.get(k) != v:
                gh[k] = v
                changed = True
        gh["checked"] = today
    return changed


def slug(text: str) -> str:
    """GitHub heading anchor: lowercase, drop non-word chars, spaces -> hyphens."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def q(s: str) -> str:
    """Escape a cell/line for markdown."""
    return " ".join(str(s).split())


def fence(cmd: str) -> str:
    cmd = str(cmd).rstrip()
    lang = "json" if cmd.lstrip().startswith("{") or cmd.lstrip().startswith("//") else "sh"
    return f"```{lang}\n{cmd}\n```"


def render(data) -> str:
    titles = {c["id"]: c["title"] for c in data.get("categories", [])}
    order = [c["id"] for c in data.get("categories", [])]
    entries = list(data.get("entries", []))

    head: list[str] = []
    head.append("# agent-stack")
    head.append("")
    head.append(
        "My AI stack — what I actually use. This is not a \"top 50 tools\" list: "
        "everything here is something I've tried myself, and each category is ranked "
        "from \"I use this daily\" to \"worth knowing about\"."
    )
    head.append("")
    head.append("🧪 tested, not in daily use · ⏳ not tested yet · unmarked = in daily use")
    head.append("")
    head.append("> Generated from [`stack.yaml`](stack.yaml) by `scripts/sync.py`. "
                "Edit that file, not this one.")
    head.append("")

    toc: list[str] = ["<details><summary>Contents</summary>", ""]
    out: list[str] = []

    for cid in order:
        items = sorted(
            (e for e in entries if e.get("category") == cid),
            key=lambda e: (e.get("rank", 999), str(e.get("name", "")).lower()),
        )
        if not items:
            continue
        title = titles.get(cid, cid)
        out.append(f"## {title}")
        out.append("")
        toc.append(f"- [{title}](#{slug(title)})")
        for i, e in enumerate(items, 1):
            name = e.get("name", e.get("id", "?"))
            url = e.get("url", "")
            if e.get("used"):
                badge = ""
            elif e.get("tested"):
                badge = " 🧪"
            else:
                badge = " ⏳"
            plain = f"{i}. {name}{badge}"
            out.append(f"### {i}. [{name}]({url}){badge}")
            out.append("")
            toc.append(f"  - {i}. [{name}](#{slug(plain)})")
            if e.get("summary"):
                out.append(q(e["summary"]))
                out.append("")
            if e.get("description"):
                out.append(q(e["description"]))
                out.append("")
            if e.get("notes"):
                out.append(f"*{q(e['notes'])}*")
                out.append("")
            gh = e.get("github") or {}
            if gh.get("stars") is not None:
                bits = [f"{gh.get('stars'):,}★".replace(",", " "),
                        f"last push {gh.get('pushed', '?')}",
                        f"license {gh.get('license', '?')}"]
                out.append("`" + " · ".join(bits) + "`")
                out.append("")
            install = e.get("install") or []
            if install:
                out.append("<details><summary>Install</summary>")
                out.append("")
                for step in install:
                    out.append(f"**{step.get('agent', '?')}**")
                    out.append("")
                    out.append(fence(step.get("cmd", "")))
                    out.append("")
                out.append("</details>")
                out.append("")
    toc += ["", "</details>", ""]

    checks = [str((e.get("github") or {}).get("checked")) for e in entries]
    checks = [c for c in checks if c and c != "None"]
    stamp = max(checks) if checks else ""
    out.append("---")
    out.append("")
    out.append(f"Last GitHub check: {stamp}")
    out.append("")
    return "\n".join(head + toc + out)


def main() -> int:
    offline = "--no-network" in sys.argv
    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.width = 120
    yaml.indent(mapping=2, sequence=4, offset=2)
    data = yaml.load(STACK.read_text(encoding="utf-8"))

    changed = sync_stats(data, offline)
    if changed and not offline:
        with STACK.open("w", encoding="utf-8") as f:
            yaml.dump(data, f)

    readme = render(data)
    old = README.read_text(encoding="utf-8") if README.exists() else ""
    if readme != old:
        README.write_text(readme, encoding="utf-8")
        print("README.md updated")
    else:
        print("README.md up to date")
    print("stack.yaml updated" if changed else "stack.yaml up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
