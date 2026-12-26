"""Regenerate reference/changelog.md from the mod's CHANGELOG.md.

    python _tools/changelog_from_mod.py <path to the H-60 repo's CHANGELOG.md>

The mod's Stable changelog is the source for every release from 0.7.3 on. The
releases before it (0.6 and older) are kept as written in
_tools/changelog_legacy.md and appended unchanged. Run this at every Stable
release, after the release PR has written the new block in the mod.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "reference" / "changelog.md"
LEGACY = ROOT / "_tools" / "changelog_legacy.md"

FRONT = """---
title: Changelog
lead: What changed in each Stable release of the H-60 pack.
keywords: [changelog, release notes, version, update]
---

This page is generated from the mod's own Stable changelog. Numbers such as
`#672` are pull requests in the [mod repository]({{ site.links.github }}).

"""

VERSION = re.compile(r"^\*\*(\d[\d.]*)[^*]*\*\*\s*$")


def is_heading(body):
    """A section line: 'FIXED:', 'FLIGHT MODEL (HeliSim):', 'MAJOR FEATURE UPDATES'."""
    text = body.rstrip(":").strip()
    words = re.sub(r"\(.*?\)", "", text)
    letters = [c for c in words if c.isalpha()]
    return bool(letters) and all(c.isupper() for c in letters) and len(text) < 60


def convert(text):
    out = []
    top = None      # indent of this release's section lines
    base = None     # indent of the first bullet under the current section
    for raw in text.replace("\r\n", "\n").split("\n"):
        line = raw.rstrip()
        m = VERSION.match(line)
        if m:
            out += ["", f"## {m.group(1)}", ""]
            top = base = None
            continue
        if not line.strip():
            continue
        stripped = line.lstrip()
        indent = len(line) - len(stripped)
        if not stripped.startswith("- "):
            out.append(stripped)
            continue
        body = stripped[2:].replace("{{", "{ {").replace("{%", "{ %")
        if top is None:
            top = indent
        if indent <= top and is_heading(body):
            title = body.rstrip(":").strip()
            title = title[0] + title[1:].lower() if title.isupper() else title[0] + re.sub(r"^[A-Z /]+", lambda g: g.group(0).lower(), title[1:])
            out += ["", f"### {title}", ""]
            base = None
            continue
        if base is None:
            base = indent
        depth = max(0, (indent - base) // 2)
        out.append("  " * depth + "- " + body)
    return "\n".join(out).strip() + "\n"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    mod = Path(sys.argv[1]).read_text(encoding="utf-8")
    body = convert(mod)
    legacy = LEGACY.read_text(encoding="utf-8").strip() + "\n" if LEGACY.exists() else ""
    OUT.write_text(FRONT + body + ("\n" + legacy if legacy else ""), encoding="utf-8", newline="\n")
    print(f"wrote {OUT} ({body.count(chr(10) + '## ') + 1} releases from the mod)")


if __name__ == "__main__":
    main()
