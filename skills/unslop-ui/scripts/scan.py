#!/usr/bin/env python3
"""Flag code-level UI slop. Layout, tone, and judgment still need a human or agent look."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "build",
    ".next",
    "coverage",
    "media",
    "examples",
    "gallery",
}

TEXT_EXT = {
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".css",
    ".scss",
    ".html",
    ".vue",
    ".svelte",
    ".mdx",
}

RULES = [
    ("left-border", re.compile(r"border-l-(?:2|4|8)|border-left\s*:|border-inline-start\s*:", re.I), "Colored or thick left border"),
    ("gradient-text", re.compile(r"bg-clip-text|background-clip\s*:\s*text", re.I), "Gradient text"),
    ("purple-gradient", re.compile(r"from-(?:purple|violet|indigo|fuchsia)-|to-(?:purple|violet|indigo|fuchsia)-", re.I), "Purple/indigo gradient utility"),
    ("glow", re.compile(r"shadow-\[0_0_|drop-shadow|glow", re.I), "Glow or colored shadow"),
    ("sparkle", re.compile(r"IconSparkles|sparkles|✨", re.I), "Sparkle decoration"),
    ("emoji-icon", re.compile(r"[🏠📥🚀💰⚠️📈🔥😬✨🎉✅❌]"), "Emoji used as UI decoration"),
    ("eyebrow", re.compile(r"tracking-widest|uppercase.*text-xs|eyebrow", re.I), "Possible eyebrow / all-caps label"),
    ("middle-dot", re.compile(r"\s·\s"), "Middle-dot joined metadata"),
    ("welcome-back", re.compile(r"Welcome back", re.I), "Greeting leftover"),
    ("view-link", re.compile(r">\s*View\s*<", re.I), "Tiny View link"),
]


def iter_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            if path.suffix.lower() in TEXT_EXT:
                yield path


def scan_file(path: Path):
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    findings = []
    for i, line in enumerate(text.splitlines(), 1):
        for rule_id, pattern, label in RULES:
            if pattern.search(line):
                findings.append(
                    {
                        "file": str(path),
                        "line": i,
                        "rule": rule_id,
                        "label": label,
                        "text": line.strip()[:200],
                    }
                )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan UI source for common slop tells")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = Path(args.path).resolve()
    findings = []
    files = [root] if root.is_file() else list(iter_files(root))
    for path in files:
        findings.extend(scan_file(path))
    if args.json:
        json.dump(findings, sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        if not findings:
            print("No code-level tells found. Still render the screen.")
            return 0
        for item in findings:
            print(f"{item['file']}:{item['line']}  {item['rule']}  {item['label']}")
            print(f"  {item['text']}")
        print(f"\n{len(findings)} finding(s). Scanner is a lead, not a verdict.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
