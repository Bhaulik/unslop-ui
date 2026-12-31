# Fixes by tool

Look up the fix, then check the result by looking at frames.

## Finished file, FFmpeg only

You can fix sound, trims, framing and length. You cannot remove captions or effects that are burned in, so ask for the project or the clean footage. Always write a new file and keep the original.

```bash
# Look at it: timestamped contact sheets for any length (add --safe-zone for 9:16 feeds)
python3 <skill-dir>/scripts/check_video.py in.mp4 --sheet sheet.png --sheet-only

# Cut the slow intro (re-encodes, so the cut is exact)
ffmpeg -ss 3.2 -i in.mp4 -c:v libx264 -crf 18 -c:a aac out.mp4

# Turn a wide video into a tall one by cropping to the subject. 0.35 is how far across it sits.
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih:(iw-ih*9/16)*0.35:0,scale=1080:1920" -c:a copy out.mp4

# Set loudness for social video
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:v copy -c:a aac out.mp4

# Music under a voice, ducking when someone speaks
ffmpeg -i voice.wav -i music.mp3 -filter_complex \
  "[0]asplit[v][key];[1]volume=0.35[m];[m][key]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[bed];[v][bed]amix=duration=first:normalize=0" mix.wav
```

## CapCut, Premiere, Resolve, Final Cut

You usually cannot edit these for the person. Give exact steps with times.

- **Captions:** turn off the word-by-word animation and the highlight. Set three to seven words a line. Remove the outline, add a soft shadow or a plain strip.
- **Zooms:** delete the scale keyframes first. Then put back only the ones that land on a point.
- **Transitions:** select all, delete, watch it. Add one back where the place changes.
- **Sound effects:** mute that track and watch it. Unmute only what you missed.
- **Silence removal:** lower the strength or add 100 to 200 ms of padding, then restore the pauses before key lines by hand.

## Coded video: HyperFrames, Remotion, GSAP

Run `python3 scripts/scan_project.py <project>` from this skill's folder. It counts habits across every scene. Use `--skip <folder>` for other videos kept in the same project.

| Habit in the code | Do this |
| --- | --- |
| One `fadeUp` helper used everywhere | Delete the helper. Give each scene the move its content suggests, and let some things simply be there. |
| `sin(time)` scale or float | Remove it. Hold still. |
| The same easing constant for everything | Three settings: arrive, leave, large move. |
| Text sized for a desktop page | Look at a frame at phone width. Raise anything you squint at. |
| Scenes all the same length | Set each length from its reading time and what happens in it. |
| One whoosh file in a loop over the cuts | Delete the loop. Place two or three sounds by hand. |
| A font name with no font file | Load the file, then check a rendered frame. |

Make sure a frame looks the same whenever it is rendered: no random values, timers or network calls while rendering.

## When the footage is the problem

Say so. Offer the smallest useful thing to record: one phone clip of the real product, one screen recording, one sentence from the person who made it. That beats any effect.
