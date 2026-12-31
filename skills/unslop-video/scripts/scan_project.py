#!/usr/bin/env python3
"""Flag template habits in the source of a coded video (HyperFrames, Remotion, GSAP, CSS).

  python3 scan_project.py path/to/project [--skip folder]

Counts habits across the whole project, because one fade is fine and forty are not.
"""
import argparse, collections, os, re, sys

SKIP = {".git", "node_modules", "dist", "build", "out", "renders", ".cache", ".hyperframes"}
EXT = (".html", ".tsx", ".jsx", ".ts", ".js", ".css", ".vue", ".svelte")
SOUND = re.compile(r"""(?:src=|staticFile\(|new Audio\()\s*\{?\s*(?:staticFile\()?["'`]([^"'`]+\.(?:mp3|wav|m4a|ogg|aac))["'`]""", re.I)

FONT = re.compile(r"""font-?family["']?\s*:\s*["'`]?\s*["']?([A-Za-z][\w -]+)""", re.I)
GENERIC = {"inherit", "sans-serif", "serif", "monospace", "system-ui", "ui-sans-serif", "ui-monospace", "initial", "var"}
SCENE = re.compile(r"""(?:data-composition-src=|class="[^"]*\bclip\b[^"]*")[^>]*data-duration="([\d.]+)"|data-duration="([\d.]+)"[^>]*(?:data-composition-src=|class="[^"]*\bclip\b[^"]*")|<(?:Series|TransitionSeries)?\.?Sequence\b[^>]*durationInFrames=\{(\d+)\}""")
MOVE = re.compile(r"""duration\s*:\s*([\d.]+)[^}\n]{0,80}?ease\s*:\s*["']([^"']+)["']""")
ENTER = re.compile(r"""gsap\.from\([^)]*opacity\s*:\s*0""")
FONT_FILE = re.compile(r"""@font-face|\.woff2?|\.otf|\.ttf|next/font|FontFace""", re.I)
EMPTY_CLIP = re.compile(r"""<div\b[^>]*class="[^"]*\bclip\b[^"]*"[^>]*>\s*</div>""")

# rule, how many before it is a habit, pattern, message
HABITS = [
    (1, 1, re.compile(r"-webkit-text-stroke|WebkitTextStroke|paint-order\s*:\s*stroke", re.I), "outlined caption text"),
    (1, 1, re.compile(r"(?:The ?Bold ?Font|Komika|Bangers|\bAnton\b|\bImpact\b)", re.I), "default caption font"),
    (5, 3, re.compile("[\U0001F300-\U0001FAFF\u2728\u26A1\u2705]"), "emoji"),
    (8, 1, re.compile(r"background-clip\s*:\s*text|WebkitBackgroundClip|bg-clip-text", re.I), "gradient text"),
    (8, 1, re.compile(r"text-shadow\s*:[^;]*\b0(?:px)?\s+0(?:px)?\s+\d|textShadow\s*:\s*[\"'`]0(?:px)? 0(?:px)? \d", re.I), "glowing text"),
    (11, 6, re.compile(r"opacity\s*:\s*0\b[^}\n]{0,60}\by\s*:\s*[1-9]|\by\s*:\s*[1-9][^}\n]{0,60}opacity\s*:\s*0\b|fade-?in-?up|fadeUp", re.I), "fade and slide up"),
    (13, 1, re.compile(r"repeat\s*:\s*-1|animation[^;\n]*\binfinite\b", re.I), "endless loop"),
    (13, 1, re.compile(r"Math\.sin\([^)]*(?:frame|time)", re.I), "breathing or floating loop"),
    (14, 1, re.compile(r"glitch|light-?leak|page-?curl", re.I), "transition pack effect"),
    (15, 1, re.compile(r"ease\s*:\s*[\"'](?:linear|none)[\"'][^}\n]*\b(?:x|y|scale)\s*:|\b(?:x|y|scale)\s*:[^}\n]*ease\s*:\s*[\"'](?:linear|none)[\"']"), "movement with no easing"),
]


def files(root, skip=()):
    if os.path.isfile(root):
        yield root
        return
    for base, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and d not in skip]
        for n in sorted(names):
            if n.endswith(EXT) and not n.endswith(".min.js"):
                yield os.path.join(base, n)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--skip", action="append", default=[], metavar="FOLDER", help="folder name to leave out, can be repeated")
    args = ap.parse_args()
    root = args.path
    if not os.path.exists(root):
        sys.exit(f"error: {root} does not exist")
    hits, sounds, count = collections.defaultdict(list), collections.defaultdict(list), 0
    fonts, scenes, moves = (collections.defaultdict(list) for _ in range(3))
    enters, empty, named_fonts, font_files = [], [], set(), False
    for f in files(root, args.skip):
        count += 1
        try:
            lines = open(f, encoding="utf-8").read().splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        name = os.path.relpath(f, root) if os.path.isdir(root) else f
        for i, line in enumerate(lines, 1):
            for m in SOUND.finditer(line):
                sounds[m[1]].append(f"{name}:{i}")
            for m in FONT.finditer(line):
                if m[1].strip().lower() not in GENERIC:
                    fonts[m[1].strip()].append(f"{name}:{i}")
            for m in SCENE.finditer(line):
                scenes[m[1] or m[2] or m[3]].append(f"{name}:{i}")
            for m in MOVE.finditer(line):
                moves[f"{m[1]} s {m[2]}"].append(f"{name}:{i}")
            if ENTER.search(line):
                enters.append(f"{name}:{i}")
            if EMPTY_CLIP.search(line):
                empty.append(f"{name}:{i}")
            if FONT_FILE.search(line):
                font_files = True
            for m in FONT.finditer(line):
                face = m[1].strip()
                if face.lower() not in GENERIC:
                    named_fonts.add(face)
            for k, (_, _, rx, _) in enumerate(HABITS):
                hits[k] += [f"{name}:{i}"] * len(rx.findall(line))
    found = [(rule, len(hits[k]), text, hits[k]) for k, (rule, least, _, text) in enumerate(HABITS) if len(hits[k]) >= least]
    found += [(28, len(w), f"uses of {s}", w) for s, w in sounds.items() if len(w) >= 4]
    if len(fonts) >= 4:
        found.append((7, len(fonts), "font families: " + ", ".join(sorted(fonts)[:8]) + (" ..." if len(fonts) > 8 else ""), [w[0] for w in fonts.values()]))
    total = sum(map(len, scenes.values()))
    found += [(18, len(w), f"scenes of the same length ({s})", w) for s, w in scenes.items() if len(w) >= 6 and len(w) >= total * 0.3]
    found += [(15, len(w), f"moves with the same speed ({s})", w) for s, w in moves.items() if len(w) >= 6]
    if len(enters) >= 4:
        found.append((12, len(enters), "scenes that enter the same way", enters))
    if empty:
        found.append((19, len(empty), "empty scenes with nothing new in them", empty))
        if empty[0].endswith(":2") or empty[0].endswith(":1"):
            found.append((16, 1, "the first scene is empty", empty[:1]))
    if named_fonts and not font_files:
        found.append((7, len(named_fonts), "font named with no font file: " + ", ".join(sorted(named_fonts)[:6]), [next(iter(fonts.values()))[0]] if fonts else empty[:1] or ["?"]))
    for rule, n, text, where in sorted(found, key=lambda x: x[0]):
        first = list(dict.fromkeys(where))[:3]
        print(f"rule {rule:<3} {n:>3} x {text}   {', '.join(first)}{' ...' if len(set(where)) > 3 else ''}")
    print(f"\n{len(found)} habit(s) in {count} file(s). A lead, not a verdict: render it and look.")


if __name__ == "__main__":
    main()
