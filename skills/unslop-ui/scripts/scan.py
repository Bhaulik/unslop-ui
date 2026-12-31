#!/usr/bin/env python3
"""Flag code-level UI slop on web and phone screens. Layout, tone, and judgment still need a human or agent look."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "dist", "build", ".next", "coverage"}
TEXT_EXT = {".js", ".jsx", ".ts", ".tsx", ".css", ".scss", ".html", ".vue", ".svelte", ".mdx", ".swift", ".kt", ".dart"}
HTML_EXT = {".html", ".htm"}
CSS_EXT = {".css", ".scss"}
ASSET_EXT = r"(?:svg|png|jpe?g|webp|gif|avif|ico)"
JS_NAV = {"userAgent", "platform", "language", "languages", "maxTouchPoints", "clipboard", "mediaDevices", "cookieEnabled", "onLine", "vendor", "appVersion", "hardwareConcurrency"}

# rule id, skill rule number, pattern, label
RULES = [
    ("left-border", 1, re.compile(r"\bborder-l-(?:2|4|8)\b|border-(?:left|inline-start)(?:-width)?\s*:\s*(?:[2-9]|1\d)(?:\.\d+)?px|borderLeftWidth\s*:\s*[{'\"]?(?:[2-9]|1\d)", re.I), "Colored or thick left border"),
    ("gradient-text", 11, re.compile(r"bg-clip-text|background-clip\s*:\s*text|-webkit-background-clip\s*:\s*text", re.I), "Gradient text"),
    ("purple-gradient", 11, re.compile(r"from-(?:purple|violet|indigo|fuchsia)-|to-(?:purple|violet|indigo|fuchsia)-|gradient\([^)]{0,120}(?:purple|violet|indigo|fuchsia|#(?:7c3aed|8b5cf6|6366f1|a855f7|9333ea|4f46e5|667eea|764ba2|7f5af0|c084fc|d946ef))|LinearGradient[^>]{0,80}(?:colors=|colors:)", re.I), "Purple or app-wide gradient"),
    ("glow", 11, re.compile(r"shadow-\[0_0_[^\]]*(?:#(?![0-9a-f]*000\b)|rgba?\(\s*(?!0\s*,\s*0\s*,\s*0)|hsla?\()|(?:class|className)=[\"'][^\"']*\b(?:glow|shadow-glow)\b|\.(?:glow|shadow-glow)\b|(?:box|text)-shadow\s*:\s*0(?:px)?\s+0(?:px)?\s+(?:[1-9]\d)px[^;]{0,80}(?:#(?![0-9a-f]*000\b)|rgba?\(\s*(?!0\s*,\s*0\s*,\s*0)|hsla?\()", re.I), "Glow or colored shadow"),
    ("sparkle", 22, re.compile(r"IconSparkles|lucide-sparkles?|wand-magic-sparkles|sticker-sparkle|sparkle-icon|\bsparkles?\b|__spark\b|class=[\"'][^\"']*\bspark\b|✨", re.I), "Sparkle decoration"),
    ("emoji-icon", 12, re.compile("[\U0001F300-\U0001FAFF\u2705\u274C\u26A0\u2B50\u26A1\u2728]"), "Emoji used as UI decoration"),
    ("eyebrow", 14, re.compile(r"tracking-(?:wide|wider|widest)|tracking-\[[^\]]*px\]|(?:class|className)=[\"'][^\"']*\beyebrow\b|\.eyebrow\b|letter-spacing\s*:\s*(?:0?\.[2-9]|[2-9]|0?\.\d+px)", re.I), "Possible eyebrow / all-caps label"),
    ("middle-dot", 44, re.compile(r"\s·\s"), "Middle-dot joined metadata"),
    ("welcome-back", 47, re.compile(r"Welcome back", re.I), "Greeting leftover"),
    ("view-link", 8, re.compile(r">\s*View\s*<", re.I), "Tiny View link"),
    ("ai-words", 27, re.compile(r"\b(?:seamless(?:ly)?|effortless(?:ly)?|supercharge|superpowers?|stunning|elevate your|unlock(?:\s+\w+){0,3}|empower(?:s|ed|ing)?|leverage|cutting[- ]edge|game[- ]chang(?:er|ing)|next[- ]generation|revolutionary|AI[- ]powered)\b", re.I), "AI marketing word"),
    ("vague-error", 33, re.compile(r"something went wrong|\boops\b|an error (?:has )?occurred", re.I), "Error that does not say what happened"),
    ("obvious-toast", 32, re.compile(r"\w+ed (?:out |in |up )?successfully|\bsuccess!", re.I), "Toast that may confirm the obvious"),
    ("greeting", 47, re.compile(r"good (?:morning|afternoon|evening)[,!]|here(?:'|’|&apos;)s what(?:'|’|&apos;)s happening", re.I), "Greeting instead of an answer"),
    ("button-arrow", 35, re.compile(r"(?:→|&rarr;)\s*</(?:button|a|Button|Link|Text|span)>|[\w)}]\s*(?:→|&rarr;)|lucide-arrow-right", re.I), "Arrow on a button or link"),
    ("separator", 44, re.compile(r"(?<!\|)[\w²$%+)]\s+[•|]\s+[\w$+(](?![^<]*\|)"), "Separator character between facts"),
    ("padded-number", 39, re.compile(r">\s*0[1-9]\s*<"), "Zero-padded number"),
    ("scroll-fade", 38, re.compile(r"whileInView|data-aos=|animate-(?:fade|slide)-(?:in|up)|initial=\{\{\s*opacity:\s*0|@keyframes\s+fade(?:In)?Up|animation\s*:[^;\n]*fade(?:In)?Up|blur-text|opacity:\s*0[^;]{0,40}translate|cf-rise|fade-in|reveal-on-scroll", re.I), "Content that fades in"),
    ("grid-background", 37, re.compile(r"bg-grid|bg-dots|\bgridW\b|\bd(?:otsW)\b|linear-gradient\([^;]{0,160}\b1px,\s*transparent\s+1px", re.I), "Grid background"),
    ("no-focus", 0, re.compile(r"(?<![\w-])outline\s*:\s*(?:none|0(?:px)?)(?![.\d])|\boutline-none\b", re.I), "Focus outline removed, check there is another focus style"),
    ("tiny-text", 0, re.compile(r"font-size\s*:\s*(?:[6-9]|1[0-3])px|fontSize\s*:\s*(?:[6-9]|1[0-3])\b|text-\[(?:[6-9]|1[0-3])px\]"), "Text at 13px or smaller"),
    ("vague-button", 16, re.compile(r">\s*(?:Submit|OK|Confirm|Get started|Start Free|Try it now)(?:\s*(?:→|&rarr;|✨|›))?\s*<|<(?:button|a)\b[^>]*>\s*<span>\s*(?:Submit|Get started|Start Free|Try it now)\s*</span>|title=[\"'](?:Submit|OK|Confirm)[\"']|value=[\"'](?:OK|Ok|Submit)[\"']|Are you sure\?", re.I), "Button or question that does not name the action"),
    ("small-input", 0, re.compile(r"(?:input|TextInput)\b[^{\n]*\{[^}\n]*font-size\s*:\s*(?:1[1-5]|[6-9])px|<input\b[^>]*font-size\s*:\s*(?:1[1-5]|[6-9])px|TextInput[^>]*fontSize\s*:\s*(?:1[1-5]|[6-9])\b", re.I), "Input under 16px (causes iOS Safari auto-zoom)"),
    ("tiny-target", 0, re.compile(r"(?:button|\.btn|paper-btn)\b[^{\n]*\{[^}\n]*(?:width|height)\s*:\s*(?:[1-2]\d|3[0-5])px", re.I), "Small button target, check it is at least 44px"),
    ("hover-only", 0, re.compile(r":hover::(?:after|before)", re.I), "Hover-only tooltip or label (invisible on touch screens)"),
    ("fake-link", 8, re.compile(r"<(?:div|span|li|tr)\b[^>]*\bon[Cc]lick=|<Text\b[^>]*\bonPress="), "Clickable element that is not a link or button"),
    ("zoom-locked", 0, re.compile(r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1\b", re.I), "Page stops people zooming in"),
    ("early-permission", 0, re.compile(r"request(?:Foreground|Background)?Permissions?Async|requestAuthorization\(|Notification\.requestPermission|requestWhenInUseAuthorization"), "Permission request, check it follows a tap that needs it"),
    ("welcome-carousel", 0, re.compile(r"\b(?:Onboarding|Welcome)(?:Carousel|Slides?|Swiper|Pager)\b|\b(?:SLIDES|onboardingSlides|introSlides)\b|class=[\"']slides[\"']"), "Welcome slides before the app"),
    ("beige", 42, re.compile(r"#(?:faf9f5|f5efe4|f5f0e8|faf7f2|f4efe6|fdfbf7|f0eee6)\b", re.I), "Cream page color, check it belongs to the brand"),
    ("default-font", 49, re.compile(r"font-family\s*:\s*Inter(?!\s+Fallback)\b|fontFamily\s*:\s*['\"]Inter['\"]|\bInter,", re.I), "Stock Inter, check the brand chose it"),
    ("invented-stat", 19, re.compile(r"(?<![@\w])\b(?:[3-9]|\d{2,})(?:\.\d+)?x\b|\b\d+(?:\.\d+)?x\s+(?:faster|better|more|the)\b|\bthousands of\b|\b\d+[KkMm]\+|\b\d{1,3}(?:,\d{3})+\+|\b\d{2,}\+\s+(?:happy |customers|users|people|sites|countries|languages|reviews)|\b\d+(?:\.\d+)?\s*billion\+?|\b\d+(?:\.\d+)?%\s+(?:of|fewer|more|faster|better|increase|reduction|uptime)|\b\d[\d,]*\s+times\b|\b\d+(?:\.\d+)?\s+million\b", re.I), "Stat with no source beside it"),
    ("i18n-leak", 36, re.compile(r"""(?:["'`])(?:sections|pages|common|home|nav)\.[A-Za-z][A-Za-z0-9_.]+(?:["'`])|(?<![\w.])(?:sections|pages|common|home)\.[A-Za-z][A-Za-z0-9_]+(?:\.[A-Za-z][A-Za-z0-9_]+)+"""), "Leaked translation key"),
    ("unlabeled-input", 2, re.compile(r"<input\b(?![^>]*(?:aria-label|aria-labelledby))[^>]*placeholder=|<TextInput\b(?![^>]*(?:accessibilityLabel|aria-label))[^>]*placeholder=", re.I), "Field with a placeholder and no label"),
    ("two-tone", 11, re.compile(r"<h[1-3][^>]*>[^<]{0,80}<span[^>]*(?:text-(?:purple|violet|indigo|fuchsia|lime|orange|emerald)|gradient|bg-clip-text)", re.I), "One word of the headline painted a different color"),
]

CSS_ONLY = {
    "left-border", "gradient-text", "purple-gradient", "glow", "grid-background", "beige",
    "tiny-text", "small-input", "tiny-target", "no-focus", "hover-only", "eyebrow",
    "scroll-fade", "default-font",
}
CLASS_RE = re.compile(r"\.(-?[_a-zA-Z]+[_a-zA-Z0-9-]*)")
USED_CLASS_RE = re.compile(r"""class(?:Name)?\s*=\s*["']([^"']+)""")
STYLE_RE = re.compile(r"<style\b[^>]*>(.*?)</style>", re.I | re.S)
SCRIPT_RE = re.compile(r"<script\b([^>]*)>(.*?)</script>", re.I | re.S)
TAG_RE = re.compile(r"<[^>]+>")
HREF_CSS_RE = re.compile(r"""href=["']([^"']+\.css)(?:\?[^"']*)?["']""", re.I)
PAYLOAD_RE = re.compile(r"__next_f|__NEXT_DATA__|application/(?:ld\+)?json", re.I)
CHALLENGE_RE = re.compile(r"Just a moment|cf-browser-verification|challenge-platform|Enable JavaScript and cookies", re.I)
ASSET_RE = re.compile(rf"\.{ASSET_EXT}\b|/static/|/_next/image|https?://", re.I)
QUOTE_RE = re.compile(r"""["“”']""")


def iter_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            if path.suffix.lower() in TEXT_EXT:
                yield path


def read(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def used_classes(html: str) -> set[str]:
    found: set[str] = set()
    for match in USED_CLASS_RE.finditer(html):
        found.update(match.group(1).split())
    return found


def visible_text(html: str) -> str:
    text = STYLE_RE.sub(" ", html)
    text = SCRIPT_RE.sub(" ", text)
    text = re.sub(r"<title\b[^>]*>.*?</title>", " ", text, flags=re.I | re.S)
    return TAG_RE.sub(" ", text)


def css_unused(chunk: str, used: set[str] | None) -> bool:
    if used is None:
        return False
    classes = CLASS_RE.findall(chunk)
    return bool(classes) and not any(name in used for name in classes)


def related_css(html_path: Path) -> list[Path]:
    found = []
    folder = html_path.parent / f"{html_path.stem}-css"
    if folder.is_dir():
        found.extend(sorted(folder.glob("*.css")))
    text = read(html_path) or ""
    for href in HREF_CSS_RE.findall(text):
        local = (html_path.parent / href.lstrip("/")).resolve()
        if local.is_file():
            found.append(local)
        name = Path(href.split("?")[0]).name
        sibling = html_path.parent / name
        if sibling.is_file():
            found.append(sibling)
    return list(dict.fromkeys(found))


def snippet(chunk: str, hit: re.Match) -> str:
    start = max(0, hit.start() - 40)
    end = min(len(chunk), hit.end() + 40)
    text = re.sub(r"\s+", " ", chunk[start:end]).strip()
    return text[:160]


def in_asset(chunk: str, hit: re.Match) -> bool:
    window = chunk[max(0, hit.start() - 80): min(len(chunk), hit.end() + 40)]
    return bool(ASSET_RE.search(window))


def in_quotes(chunk: str, hit: re.Match) -> bool:
    before = chunk[:hit.start()]
    return before.count('"') % 2 == 1 or before.count("'") % 2 == 1 or before.count("“") > before.count("”")


def in_title(chunk: str, hit: re.Match) -> bool:
    before = chunk[:hit.start()]
    after = chunk[hit.end():]
    return bool(re.search(r"<title\b", before, re.I) and re.search(r"</title>", after, re.I))


def skip_hit(rule_id: str, chunk: str, hit: re.Match) -> bool:
    if rule_id in {"glow", "default-font", "invented-stat"} and in_asset(chunk, hit):
        return True
    if rule_id == "sparkle" and in_asset(chunk, hit):
        window = chunk[max(0, hit.start() - 80): min(len(chunk), hit.end() + 40)]
        if not re.search(r"spark", window, re.I):
            return True
    if rule_id == "purple-gradient" and re.search(r"mask-image", chunk[max(0, hit.start() - 40): hit.end() + 10], re.I):
        return True
    if rule_id in {"separator", "middle-dot"}:
        if in_title(chunk, hit):
            return True
        window = chunk[max(0, hit.start() - 80): min(len(chunk), hit.end() + 20)]
        if re.search(r"og:title|twitter:title", window, re.I):
            return True
        if in_quotes(chunk, hit):
            return True
    if rule_id == "invented-stat":
        before = chunk[:hit.start()]
        if before.rfind("<") > before.rfind(">"):
            return True
        if in_quotes(chunk, hit):
            return True
        window = chunk[max(0, hit.start() - 60): min(len(chunk), hit.end() + 40)]
        if re.search(r"\[\d+\]|footnote|according to", window, re.I):
            return True
    if rule_id == "i18n-leak":
        key = hit.group(0).strip("\"'`")
        leaf = key.split(".")[-1]
        if leaf in JS_NAV or key.startswith("nav.") and leaf in JS_NAV:
            return True
        if re.search(r"\bnav\.(?:userAgent|platform|language|maxTouchPoints|querySelector)\b", chunk):
            return True
        if re.search(r"\bnav#", chunk):
            return True
    if rule_id == "no-focus" and re.search(r":focus-visible|focus-visible:|::after", chunk[max(0, hit.start() - 200): min(len(chunk), hit.end() + 200)], re.I):
        return True
    if rule_id == "unlabeled-input" and re.search(r"<label\b", chunk[:hit.start()], re.I):
        return True
    if rule_id == "eyebrow" and re.search(r"tracking-tighter", chunk, re.I) and not re.search(r"tracking-(?:wide|wider|widest)|\beyebrow\b", chunk, re.I):
        return True
    return False


def add(findings, path, line, rule_id, number, label, text):
    findings.append({
        "file": str(path),
        "line": line,
        "rule": rule_id,
        "skill_rule": number,
        "label": label,
        "text": text.strip()[:200],
    })


def chunks_for(line: str, css_mode: bool) -> list[str]:
    if css_mode and len(line) > 400:
        return [c for c in re.split(r"(?<=})", line) if c.strip()]
    return [line]


def scan_text(path: Path, text: str, used: set[str] | None, findings: list, css_mode: bool):
    for i, line in enumerate(text.splitlines() or [text], 1):
        for chunk in chunks_for(line, css_mode):
            for rule_id, number, pattern, label in RULES:
                if css_mode and rule_id not in CSS_ONLY and rule_id not in {"sparkle", "purple-gradient", "gradient-text"}:
                    continue
                if css_mode and rule_id != "sparkle" and css_unused(chunk, used):
                    continue
                hits = list(pattern.finditer(chunk)) if rule_id in {"invented-stat", "ai-words"} else ([pattern.search(chunk)] if pattern.search(chunk) else [])
                added = 0
                for hit in hits:
                    if not hit or skip_hit(rule_id, chunk, hit):
                        continue
                    line_before = chunk[:hit.start()].rsplit("\n", 1)[-1]
                    if "//" in line_before and not re.search(r"https?:", line_before):
                        continue
                    start = chunk[:hit.start()].rfind("/*")
                    if start != -1 and "*/" not in chunk[start:hit.start()]:
                        continue
                    if rule_id == "obvious-toast" and "console.log" in chunk[max(0, hit.start()-40):hit.end()]:
                        continue
                    add(findings, path, i, rule_id, number, label, snippet(chunk, hit))
                    added += 1
                    if added >= 8:
                        break


def is_payload(attrs: str, block: str) -> bool:
    if PAYLOAD_RE.search(attrs) or PAYLOAD_RE.search(block[:200]):
        return True
    stripped = block.lstrip()
    return len(block) > 800 and stripped[:1] in "{["


def drop_labeled_inputs(html: str, findings: list):
    ids = set(re.findall(r"""<label\b[^>]*\bfor=["']([^"']+)["']""", html, re.I))
    if not ids:
        return
    lines = html.splitlines()
    keep = []
    for item in findings:
        if item["rule"] == "unlabeled-input":
            line = lines[item["line"] - 1] if 0 < item["line"] <= len(lines) else item["text"]
            match = re.search(r"""\bid=["']([^"']+)["']""", line)
            if match and match.group(1) in ids:
                continue
        keep.append(item)
    findings[:] = keep


def scan_html(path: Path, html: str, findings: list):
    used = used_classes(html)
    bundled = path.stat().st_size > 80_000 or len(used) > 40
    css_used = used if bundled else None
    markup = STYLE_RE.sub(" ", html)
    scripts = SCRIPT_RE.findall(html)
    markup = SCRIPT_RE.sub(" ", markup)
    scan_text(path, markup, css_used, findings, css_mode=False)
    for block in STYLE_RE.findall(html):
        scan_text(path, block, css_used, findings, css_mode=True)
    for attrs, block in scripts:
        if is_payload(attrs, block):
            continue
        scan_text(path, block, None, findings, css_mode=False)
    visible = visible_text(html)
    for rule_id, number, pattern, label in RULES:
        if rule_id in CSS_ONLY:
            continue
        hit = pattern.search(visible)
        if rule_id == "separator" and hit and hit.start() < 80:
            hit = None
        if hit and skip_hit(rule_id, visible, hit):
            hit = None
        if hit and not any(item["file"] == str(path) and item["rule"] == rule_id for item in findings):
            add(findings, path, 1, rule_id, number, label, snippet(visible, hit))
    for css in related_css(path):
        css_text = read(css)
        if css_text:
            scan_text(css, css_text, css_used, findings, css_mode=True)
    drop_labeled_inputs(html, findings)


def scan_file(path: Path, used: set[str] | None = None):
    text = read(path)
    if text is None:
        return []
    findings: list = []
    suffix = path.suffix.lower()
    if suffix in HTML_EXT:
        scan_html(path, text, findings)
    elif suffix in CSS_EXT:
        scan_text(path, text, used, findings, css_mode=True)
    else:
        scan_text(path, text, None, findings, css_mode=False)
    seen, unique = set(), []
    for item in findings:
        key = (item["file"], item["line"], item["rule"], item["text"][:80]) if item["rule"] in {"invented-stat", "ai-words"} else (item["file"], item["line"], item["rule"])
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique


def skill_tag(item):
    n = item.get("skill_rule") or 0
    return f"rule {n}" if n else "check"


def snapshot_note(path: Path, text: str) -> str | None:
    if path.suffix.lower() not in HTML_EXT:
        return None
    if CHALLENGE_RE.search(text):
        return "This file looks like a bot-check shell. Open the live page."
    if not STYLE_RE.search(text) and HREF_CSS_RE.search(text) and path.stat().st_size > 8_000:
        return "This snapshot has no inline CSS. Open the live page before judging layout or type."
    if not STYLE_RE.search(text) and "<link" not in text.lower() and path.stat().st_size > 8_000:
        return "This snapshot looks unstyled. Open the live page before judging layout or type."
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan UI source for common slop tells")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = Path(args.path).resolve()
    findings = []
    files = [root] if root.is_file() else list(iter_files(root))
    html_used = None
    notes = []
    if root.is_file() and root.suffix.lower() in HTML_EXT:
        html = read(root) or ""
        html_used = used_classes(html)
        note = snapshot_note(root, html)
        if note:
            notes.append(note)
    for path in files:
        if path.suffix.lower() in CSS_EXT and html_used is not None:
            text = read(path)
            if text:
                scan_text(path, text, html_used, findings, css_mode=True)
            continue
        if path.suffix.lower() in HTML_EXT and path != root:
            text = read(path) or ""
            note = snapshot_note(path, text)
            if note:
                notes.append(f"{path}: {note}")
        findings.extend(scan_file(path))
    if args.json:
        json.dump({"notes": notes, "findings": findings} if notes else findings, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0
    for note in notes:
        print(note)
    if not findings:
        print("No known tells in the code. That proves little, so look at the screen.")
        return 0
    by_line = {}
    for item in findings:
        by_line.setdefault((item["file"], item["line"]), []).append(item)
    for (file, line), items in by_line.items():
        print(f"{file}:{line}")
        for item in items:
            print(f"  {item['rule']} ({skill_tag(item)}): {item['label']}")
            print(f"    {item['text'][:120]}")
    print(f"\n{len(findings)} finding(s). Scanner is a lead, not a verdict.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
