#!/usr/bin/env python3
"""Measure the parts of an edit that can be measured, and make a contact sheet.

  python3 check_video.py video.mp4 [--sheet sheet.png] [--from 30 --to 45 --every 0.2] [--width 360] [--safe-zone] [--sheet-only] [--json]

Needs ffmpeg and ffprobe. Results are leads for a person or agent to look at, not a verdict.
"""
import argparse, json, re, shutil, statistics, subprocess, sys


def run(*args):
    return subprocess.run(args, capture_output=True, text=True, errors="replace")


def ff(path, *args):
    return run("ffmpeg", "-hide_banner", "-nostats", "-i", path, *args, "-f", "null", "-").stderr


def probe(path):
    r = run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path)
    if r.returncode:
        sys.exit(f"error: cannot read {path}\n{r.stderr.strip()}")
    d = json.loads(r.stdout)
    video = [s for s in d["streams"] if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")]
    if not video:
        sys.exit(f"error: no video in {path}")
    audio = any(s["codec_type"] == "audio" for s in d["streams"])
    w, h = video[0]["width"], video[0]["height"]
    turn = next((abs(int(x["rotation"])) for x in video[0].get("side_data_list", []) if "rotation" in x), 0)
    if turn in (90, 270):
        w, h = h, w
    return w, h, float(d["format"]["duration"]), audio


def clock(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def raw(path, *args):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", path, *args, "-"], capture_output=True).stdout


def find_cuts(path, w, h, crop="", fps=10, gap=4):
    """Compare tiny color frames 0.4 s apart, so slides and wipes count as well as hard cuts."""
    gw, gh = (18, 32) if h > w else (32, 18)
    data = raw(path, "-an", "-vf", f"{crop}fps={fps},scale={gw}:{gh}:flags=area,format=rgb24", "-f", "rawvideo")
    size = gw * gh * 3
    frames = [data[i:i + size] for i in range(0, len(data) - size + 1, size)]
    # share of the picture that changed clearly
    change = []
    for a, b in zip(frames, frames[gap:]):
        moved = sum(abs(a[j] - b[j]) > 24 or abs(a[j + 1] - b[j + 1]) > 24 or abs(a[j + 2] - b[j + 2]) > 24
                    for j in range(0, size, 3))
        change.append(moved * 3 / size)
    cuts = []
    for i, c in enumerate(change):
        if c < 0.38 or c < max(change[max(0, i - 6):i + 7]):
            continue
        first = i  # walk back to where the change began, so every cut is timed the same way
        while first > 0 and i - first < gap + 2 and change[first - 1] >= c * 0.5:
            first -= 1
        at = round((first + gap) / fps, 2)
        if not cuts or at - cuts[-1] > 0.6:
            cuts.append(at)
    return cuts


def mostly_still(path, w, h, crop="", fps=4, share=0.97):
    """Catch a still picture even when a small counter or caption keeps ticking."""
    gw, gh = (18, 32) if h > w else (32, 18)
    data = raw(path, "-an", "-vf", f"{crop}fps={fps},scale={gw}:{gh}:flags=area,format=rgb24", "-f", "rawvideo")
    size = gw * gh * 3
    frames = [data[i:i + size] for i in range(0, len(data) - size + 1, size)]
    spans, start = [], None
    for i, (a, b) in enumerate(zip(frames, frames[1:])):
        same = sum(abs(a[j] - b[j]) <= 18 and abs(a[j + 1] - b[j + 1]) <= 18 and abs(a[j + 2] - b[j + 2]) <= 18
                   for j in range(0, size, 3))
        still = same / (size / 3) >= share
        if still and start is None:
            start = i / fps
        elif not still and start is not None:
            spans.append((start, i / fps - start))
            start = None
    if start is not None:
        spans.append((start, (len(frames) - 1) / fps - start))
    return spans


def even_pace(cuts, near=0.12):
    """Find a length that keeps repeating, even when some cuts were missed or added.

    Returns (length, cuts followed by another one that much later, cuts looked at), or None.
    """
    if len(cuts) < 12:
        return None
    chance = (len(cuts) - 1) / (cuts[-1] - cuts[0]) * 2 * near  # how often that happens by luck
    best = None
    for tenths in range(8, 61):
        length = tenths / 10
        starts = [c for c in cuts if c + length <= cuts[-1] + near]
        if len(starts) < 8:
            break
        matched = [c for c in starts if any(abs(d - c - length) <= near for d in cuts)]
        if not best or len(matched) / len(starts) > best[1] / best[2]:
            best = (length, len(matched), len(starts), matched[0] if matched else 0.0)
    share = best[1] / best[2] if best else 0
    return best if share >= 0.5 and share - chance >= 0.3 else None


def measure(path):
    w, h, dur, audio = probe(path)
    out = []
    add = lambda rule, at, text: out.append({"rule": rule, "at": at, "text": text})

    # Find dark bars first, so cuts are judged on the picture and not on the bars.
    crops = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", ff(path, "-an", "-vf", "fps=1,cropdetect=limit=24:round=2:reset=0"))
    crop, pw, ph = "", w, h
    if crops:
        cw, ch, cx, cy = map(int, crops[-1])
        if cw > 0 and ch > 0 and (cw < w * 0.92 or ch < h * 0.92):
            add(26, 0, f"Dark bars: the picture only uses {cw}x{ch} of {w}x{h}.")
            crop, pw, ph = f"crop={cw}:{ch}:{cx}:{cy},", cw, ch

    cuts = find_cuts(path, pw, ph, crop)
    edges = [0.0] + cuts + [dur]
    shots = [b - a for a, b in zip(edges, edges[1:])]
    steady = even_pace(cuts)
    if steady:
        add(18, steady[3], f"Even pace: {steady[1]} of {steady[2]} cuts have another cut {steady[0]:.1f} s later. Vary the shots.")
    elif len(shots) >= 7:
        inner = shots[1:-1]
        usual = statistics.median(inner)
        same = sum(abs(s - usual) <= max(0.12, usual * 0.15) for s in inner)
        if same / len(inner) >= 0.6:
            add(18, 0, f"About {len(shots)} shots, and {same} of them last {usual:.1f} s. Vary them.")

    first = ff(path, "-an", "-frames:v", "1", "-vf", "signalstats,metadata=print")
    low, high = (re.search(rf"lavfi\.signalstats\.{k}=([\d.]+)", first) for k in ("YMIN", "YMAX"))
    if low and high and float(high[1]) - float(low[1]) < 12:
        add(16, 0, "The first frame is blank. It is also the thumbnail.")

    log = ff(path, "-an", "-vf", "scale=320:-2,freezedetect=n=0.001:d=3")
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", log)]
    lengths = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", log)]
    for i, s in enumerate(starts):
        length = lengths[i] if i < len(lengths) else dur - s
        last = s + length > dur - 0.5
        if length > (5 if last else 3):
            add(21 if last else 19, s, f"Nothing moves for {length:.1f} s." + (" Long for an ending." if last else ""))
    for s, length in mostly_still(path, pw, ph, crop, dur):
        last = s + length > dur - 0.5
        if length > (5 if last else 3) and not any(f["rule"] in (19, 21) and s < f["at"] + 8 and f["at"] < s + length for f in out):
            add(21 if last else 19, s, f"Almost nothing moves for {length:.1f} s." + (" Long for an ending." if last else ""))

    loud = peak = None
    if not audio:
        add(30, 0, "There is no sound track. Fine if silence is on purpose.")
    else:
        log = ff(path, "-vn", "-af", "ebur128=peak=true")
        tail = log[log.rfind("Summary:"):]
        i, p = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", tail), re.search(r"(?:True )?[Pp]eak:\s+(-?[\d.]+|-inf) dBFS", tail)
        loud = float(i[1]) if i else None
        peak = float(p[1]) if p else None
        lra = re.search(r"LRA:\s+(-?[\d.]+)", tail)
        lra_n = float(lra[1]) if lra else None
        if loud is not None and loud < -50:
            add(29, 0, "The sound track is silent.")
        elif loud is not None and lra_n is not None and lra_n < 1.5:
            add(29, 0, f"Loudness is {loud} LUFS on a steady tone or bed. -14 to -16 is for a mixed voice video.")
        elif loud is not None and not -17 <= loud <= -13:
            add(29, 0, f"Loudness is {loud} LUFS. Aim for -14 to -16.")
        if peak is not None and peak > -0.9:
            add(29, 0, f"Peaks reach {peak} dBTP. Keep them at or under -1.")

    return {"file": path, "size": f"{w}x{h}", "seconds": round(dur, 2), "shots": len(shots),
            "cuts": [round(c, 2) for c in cuts], "loudness": loud, "peak": peak, "findings": out}


def sheet(path, out, start=0.0, end=None, every=None, width=None, safe_zone=False):
    """Grids of up to 60 frames. Long videos get several files: sheet.png, sheet-2.png and so on."""
    w, h, dur, _ = probe(path)
    end = min(end or dur, dur)
    span = end - start
    if span <= 0:
        sys.exit("error: --to must be later than --from")
    step = every or (0.5 if span <= 40 else min(max(0.5, span / 60), max(1.0, span / 240)))
    count = max(1, int(span / step + 1e-6))
    cols = 10 if h > w else 6
    tw = width or (180 if h > w else 320)
    box = ""
    if (safe_zone or h > w) and h > w:
        box = f",drawbox=x=iw*120/1080:y=ih*288/1920:w=iw*768/1080:h=ih*960/1920:color=0x00e5ff@0.85:t=2"
    stem, dot, ext = out.rpartition(".")
    if not dot:
        stem, ext = out, "png"
    notes = []
    for n, first in enumerate(range(0, count, 60)):
        size = min(60, count - first)
        at = start + first * step
        name = f"{stem}.{ext}" if n == 0 else f"{stem}-{n + 1}.{ext}"
        c = min(cols, size)
        vf = (f"fps=1/{step}:round=up:start_time=0,scale={tw}:-2{box},"
              f"tile={c}x{-(-size // c)}:padding=4:color=0x333333")
        r = run("ffmpeg", "-y", "-loglevel", "error", "-ss", str(at), "-t", str(size * step), "-i", path,
                "-vf", vf, "-frames:v", "1", "-update", "1", name)
        if r.returncode:
            sys.exit(f"error: could not write the sheet\n{r.stderr.strip()}")
        rows = ", ".join(clock(at + i * step) for i in range(0, size, c))
        notes.append(f"{name}: one frame every {step:.2f} s, {c} per row. Rows start at {rows}")
    return "\n".join(notes)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--sheet", metavar="PNG", help="also write a contact sheet to look at")
    ap.add_argument("--from", dest="start", type=float, default=0.0, metavar="S", help="start of the sheet, in seconds")
    ap.add_argument("--to", dest="end", type=float, metavar="S", help="end of the sheet, in seconds")
    ap.add_argument("--every", type=float, metavar="S", help="seconds between frames on the sheet")
    ap.add_argument("--width", type=int, metavar="PX", help="thumbnail width on the sheet")
    ap.add_argument("--safe-zone", action="store_true", help="draw the 9:16 text safe box on the sheet")
    ap.add_argument("--sheet-only", action="store_true", help="write the sheet without re-running measurements")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"error: {tool} is not installed. See https://ffmpeg.org/download.html")
    if a.every is not None and a.every <= 0:
        sys.exit("error: --every must be above 0")
    if a.sheet_only:
        if not a.sheet:
            sys.exit("error: --sheet-only needs --sheet PNG")
        print(sheet(a.video, a.sheet, a.start, a.end, a.every, a.width, a.safe_zone))
        return
    r = measure(a.video)
    note = sheet(a.video, a.sheet, a.start, a.end, a.every, a.width, a.safe_zone) if a.sheet else None
    if a.json:
        print(json.dumps({**r, "sheet": note}, indent=2))
        return
    print(f"{r['file']}  {r['size']}, {r['seconds']} s, about {r['shots']} shots"
          + (f", {r['loudness']} LUFS, peak {r['peak']} dBTP" if r["loudness"] is not None else ""))
    for f in r["findings"]:
        print(f"  {clock(f['at'])}  rule {f['rule']}  {f['text']}")
    print(f"\n{len(r['findings'])} finding(s). It cannot judge fonts, words, b-roll, sound effects or taste, so look at the frames.")
    if note:
        print(note)


if __name__ == "__main__":
    main()
