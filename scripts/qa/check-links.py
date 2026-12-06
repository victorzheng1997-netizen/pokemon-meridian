#!/usr/bin/env python3
"""Check relative links in the project's Markdown files.

Finds links to files that don't exist and #anchors that no heading produces
(GitHub's heading slugs). Web links (http, https, mailto) are skipped.

Usage: python3 scripts/qa/check-links.py [--verbose]
Exit code 1 when any link is broken.
"""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"(?<!!)\[(?:[^\]\[]|\[[^\]]*\])*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
HTML_ID = re.compile(r"<a\s+(?:name|id)=\"([^\"]+)\"")


def slug(text):
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


_anchor_cache = {}


def anchors(path):
    if path not in _anchor_cache:
        seen, out, fenced = {}, set(), False
        for line in path.read_text(errors="replace").splitlines():
            if FENCE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            out.update(HTML_ID.findall(line))
            m = HEADING.match(line)
            if not m:
                continue
            base = slug(m.group(2))
            n = seen.get(base, 0)
            seen[base] = n + 1
            out.add(base if n == 0 else f"{base}-{n}")
        _anchor_cache[path] = out
    return _anchor_cache[path]


def links(path):
    fenced = False
    for number, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        line = re.sub(r"`[^`]*`", "", line)
        for m in list(LINK.finditer(line)) + list(IMAGE.finditer(line)):
            yield number, m.group(1)


def main():
    verbose = "--verbose" in sys.argv
    files = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    broken, checked = [], 0
    for name in files:
        path = ROOT / name
        if not path.exists():
            continue
        for number, target in links(path):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            checked += 1
            file_part, _, anchor = target.partition("#")
            dest = (path.parent / unquote(file_part)).resolve() if file_part else path
            if file_part and not dest.exists():
                broken.append((name, number, target, "missing file"))
                continue
            if anchor and dest.suffix == ".md" and dest.is_file():
                if unquote(anchor).lower() not in anchors(dest):
                    broken.append((name, number, target, "missing anchor"))
    for name, number, target, why in broken:
        print(f"{name}:{number}  {why}  {target}")
    print(f"{checked} relative links in {len(files)} Markdown files, {len(broken)} broken")
    if verbose:
        print("Anchors are GitHub heading slugs; <a id> and <a name> tags count too.")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
