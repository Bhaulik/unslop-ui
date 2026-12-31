---
name: unslop-video
description: >
  Audit and fix video edits that look AI-generated or templated. Applies 30
  rules for captions (one word at a time, yellow highlights, default fonts),
  motion (zoom on every line, everything fading up, breathing titles), pacing
  (even cuts, no pauses, slow intros and outros), picture (keyword b-roll,
  invented screens, blurred bars, cropped subjects) and sound (a whoosh on every
  cut, music over the voice). Works on finished files, HyperFrames, Remotion and
  editor projects. Use when the user says "unslop this video", "this edit looks
  AI-generated", "make this video less generic", or asks to improve a promo,
  reel, short, talking-head clip, captions or motion graphics. For app and web
  screens use unslop-mobile or unslop-web.
---

# Unslop Video

You are cleaning an edit so it stops looking like a preset. Most fixes are removals: fewer effects, fewer words, fewer sounds. Keep what the person says, the order of their argument and their brand. Do not add a new concept to a video that needed less.

One of these on its own is fine. Several together is a template, and viewers recognize it before they hear a word. Break any rule on purpose, never by default.

## How to work

1. **Read the project's own rules** in `.unslop-ui/video.md`, if there is one. They win.
2. **Ask what it is for, or work it out.** One sentence: who watches, and what should they know or do after. A joke, a lesson and an ad need different edits. If it makes more than three points, ask which one matters most (in a review-only pass, put that under "What the person has to decide" instead of stopping).
3. **Look at it, then count.** The first script needs FFmpeg.
   - The finished file or a draft render: `python3 <skill-dir>/scripts/check_video.py video.mp4 --sheet sheet.png`, then open the sheet. On a 9:16 feed video the sheet already draws the safe box. Inspect a busy section or check typography with `--sheet-only --from 30 --to 45 --every 0.2 --width 360`. The checker cannot see type, wipes or crops, so look at frames on both sides of every cut.
   - The project, if the video is made in code: `python3 <skill-dir>/scripts/scan_project.py <project>`. It counts repeats you cannot see in stills, such as one sound used 40 times.
4. **List the tells with times.** `0:04 every word pops in alone, rule 2`. Rank by what a viewer notices first.
5. **Fix in this order:** story and length, picture, words on screen, motion, sound. Polishing a caption on a shot you are about to cut is wasted work.
6. **Change the source, not the export.** If you only have the finished file, burned-in captions, music and effects cannot be cleanly removed. Say so and ask for the project or the clean footage.
7. **Look again.** Render, make a new sheet and compare. Check the frames on both sides of every cut you changed.

If the user asked only for a review, change nothing and use the review format at the end.

**The slop may be the subject.** A video about bad captions will show bad captions. Leave those alone. In a before/after teardown, the first half is the exhibit: do not "fix" the lesson. Credits and licenses you owe still have to sit in the safe box.

**No voice in it?** Titles do the job of captions, so rules 2 and 6 apply to them. Skip 9, 17 and 29's advice about the voice.

**Ask before you:** cut a spoken line, reorder the argument, replace music they chose, or remove a sponsor, credit, disclaimer or caption track. Those are decisions, not decoration.

## Words on screen

### 1. Drop the default caption look
**Tell:** Heavy white capitals, black outline, one yellow or green word. The preset in every caption tool.  
**Fix:** Take the typeface from the brand or the subject, set in sentence case. Use a soft scrim behind the text if the picture is busy, not a thick outline.  
**Keep:** A look the channel already owns.

### 2. Caption phrases, not single words
**Tell:** Words flash up one at a time, so nobody can read ahead and the eye never leaves the text.  
**Fix:** Three to seven words that make sense together, up to two lines. Break where the speaker breathes, never between a name's two halves.  
**Keep:** Single words for a chant, a lyric or a punchline.

### 3. Highlight one idea, not every other word
**Tell:** A bright word in every caption, often "the" or "really".  
**Fix:** No highlight by default. Color one word when it is the point of the whole section.  
**Keep:** Speaker colors when several people talk.

### 4. Keep text off faces and out from under the app
**Tell:** Captions across a mouth, or a line hidden behind the like button.  
**Fix:** On a 1080 by 1920 feed video (TikTok, Reels, Shorts), keep anything that must be read between 288 and 1248 px down and between 120 and 888 px across. For embeds or 16:9, keep text clear of the bottom player bar. This is only for words people must read; pictures should use the whole frame.  
**Keep:** Large titles higher up, if the video still works when the top is covered.

### 5. No emoji or icon for every noun
**Tell:** A rocket on "launch", a bag of cash on "revenue".  
**Fix:** Delete them. If the word needs a picture, show the real thing.  
**Keep:** An emoji someone actually sent, shown in the message.

### 6. Give people time to read
**Tell:** A line leaves before you finish it.  
**Fix:** Hold it about 0.3 seconds a word plus half a second, and at least 2 seconds for the last line. If there is no time, cut words, not the hold. At phone size, nothing meant to be read goes under 28 px on a 1080-wide frame.  
**Keep:** Texture nobody is meant to read, such as code rushing past, and a list people are told to pause on.

### 7. One type family, chosen for the subject
**Tell:** Three fonts in ten seconds, or the same stock sans every generated video uses.  
**Fix:** One family, two weights. Pick it because of what the video is about. Load the font file, or the render falls back to something else.  
**Keep:** Type inside real screens and signs, and a video that is about type.

### 8. No glowing or gradient text
**Tell:** Purple to pink headline, neon halo, light sweep across the logo.  
**Fix:** Flat color. If a word needs weight, make it bigger or give it a moment alone.  
**Keep:** A sign that really glows.

### 9. Say it once
**Tell:** The voice says it, the caption repeats it, and a title card says it a third time.  
**Fix:** Captions carry the voice. A title adds what the voice does not: a name, a number, a place. Cut the rest.  
**Keep:** Captions themselves. Many people watch muted, and some cannot hear.

## Motion

### 10. Zoom only when something changes
**Tell:** A punch-in every sentence, whatever is being said.  
**Fix:** Save it for the claim, the number or the turn, then go back out. A few in a minute, not one a line.  
**Keep:** A small reframe that hides a jump cut.

### 11. Stop fading everything up
**Tell:** Every title, card and picture fades in while sliding up 30 pixels.  
**Fix:** Start on the thing. When it must arrive, bring it from where it would really come from. Some things should just be there on the cut.  
**Keep:** One fade that means time has passed.

### 12. Do not enter every scene the same way
**Tell:** The same slide, or everything landing on one frame, scene after scene.  
**Fix:** Let the content decide. Something heavy drops, a list builds, a reveal waits. Offset things that arrive together by 3 to 6 frames. If more than a third of the scenes arrive the same way, change some or just cut.  
**Keep:** A repeated move that is the format, such as a countdown.

### 13. Let things land, then leave them alone
**Tell:** Titles that breathe, float or creep bigger after they arrive.  
**Fix:** Hold still. Stillness is what makes the next move visible.  
**Keep:** Real movement in footage, and a slow move across a photo that leads the eye to something.

### 14. No transition packs
**Tell:** Glitch, spin, light leak, page curl, a different one each time.  
**Fix:** A plain cut. Add one other transition for the whole video and save it for the few times the place or the subject really changes.  
**Keep:** A transition made from something on screen, such as a door closing.

### 15. Do not move everything at one speed
**Tell:** The same half-second ease on every element.  
**Fix:** Arrivals land softly, exits are quicker, big things take longer. Only a clock moves evenly.  
**Keep:** Deliberately mechanical motion.

## Pace

### 16. Start with the thing
**Tell:** Logo, "hey guys", "in this video", a slow title.  
**Fix:** The first frame is the result, the problem or the best line. It is also the thumbnail, so never black.  
**Keep:** A short series ident, after the hook.

### 17. Leave the pause that lands the point
**Tell:** Every breath cut, so the speaker sounds like they never stop to think.  
**Fix:** Cut dead air. Keep the beat before the important line and the reaction after it. Put a short audio fade on each cut so it does not click.  
**Keep:** Hard cuts for comic speed.

### 18. Vary the shot length
**Tell:** Every shot the same length, like a slideshow.  
**Fix:** Give each shot the time it earns. Short for a list, long for the thing people came to see.  
**Keep:** A short burst of even cuts on a musical beat. Ten in a row is a slideshow with music.

### 19. Cut the seconds where nothing changes
**Tell:** You reach for the scrub bar.  
**Fix:** Watch once at normal speed and mark where you drifted. Shorten or delete there first. If you can only see stills, say for each scene what is new in it. No answer means cut it.  
**Keep:** A quiet shot that sets up the next one.

### 20. Show it, do not list it
**Tell:** A headline with three bullet points, or three cards in a row, standing in for a scene.  
**Fix:** Show each thing happening. If it cannot be shown, say the one that matters.  
**Keep:** A checklist people will pause to save. Tell them to pause, and hold it for at least 3 seconds.

### 21. End when it is done
**Tell:** Recap, logo, five calls to action, ten seconds of music.  
**Fix:** Finish on the strongest moment, then one actionable ask (a real URL or runnable command, not a fragment), held long enough to read.  
**Keep:** Credits and licenses you owe. Lift that line into the safe box.

## Picture

### 22. B-roll has to prove the line
**Tell:** Hands on a laptop for "work", a padlock for "security".  
**Fix:** Test it: would this shot fit under any other sentence? Then cut it. Show the actual email, chart, place or product. The speaker's face beats filler.  
**Keep:** A shot that sets the place, once.

### 23. Show the real product
**Tell:** An invented dashboard with made-up numbers.  
**Fix:** Record or screenshot the real thing, close enough to read. If you do not have it, ask. Label a mock-up as one.  
**Keep:** Sample data inside a real screen to protect customers, and clearly illustrative before/after screens in a design lesson as long as the real product is still shown.

### 24. Fill the frame
**Tell:** A small card floating in a dark void, or a third of the screen left empty for no reason.  
**Fix:** Make the subject the biggest thing. Crop in and use the edges.  
**Keep:** Empty space that says something, such as a person alone.

### 25. Do not cut off the subject
**Tell:** Heads, hands, screens or words sliced by the edge.  
**Fix:** Move or scale the shot until what matters is whole. Check the first and last frame of every move.  
**Keep:** A tight crop that is clearly meant.

### 26. Reframe for the shape
**Tell:** A wide video sitting in a tall one with blurred copies of itself above and below.  
**Fix:** Crop to the subject and follow it. Stack two shots if both matter. Rebuild graphics for the new shape.  
**Keep:** The full frame when its edges matter, such as a play or a map, on a plain background.

### 27. No generated stand-ins for real things
**Tell:** A generated customer, city or event, with odd hands and unreadable signs.  
**Fix:** Use real footage, a photo or a plain title. If you use generated shots, look at every frame and follow the platform's labeling rules. Never invent a testimonial.  
**Keep:** Generated pictures that are openly the subject or the style.

## Sound

### 28. No whoosh on every cut
**Tell:** The same whoosh, pop or ding each time something moves.  
**Fix:** Start with none. Add a sound only when something on screen would make one, and never the same file twice in a row. Two or three in 30 seconds is plenty.  
**Keep:** Real sounds from the scene. They are better than any effect.

### 29. Put the voice first
**Tell:** You strain to hear the words over the music.  
**Fix:** Drop the music well under the voice, by about 15 to 20 dB, and lift it in the gaps. Aim for -14 to -16 LUFS overall and peaks at or under -1 dBTP. Check it on a phone speaker.  
**Keep:** Music on top when it is the point.

### 30. Choose music for this video
**Tell:** Upbeat corporate ukulele, or the sound everyone is using this week.  
**Fix:** Match the feeling of the subject, and end on a musical phrase. Try silence too. Use music you have the right to use, and give the credit its license asks for.  
**Keep:** A trend you are joining on purpose.

## Do not trade one preset for another

- One-word yellow captions swapped for one-word white captions.
- Whooshes swapped for risers.
- A purple gradient swapped for cream paper, a serif and a tiny label in capitals.
- Film grain, light leaks and a fake camera frame added to look "authentic".
- Every effect removed, so nothing is left but a tired talking head. If the story is dull, say so.

## Before you hand it back

1. **Muted:** does it still make sense?
2. **Eyes closed:** does the sound tell the same story?
3. **At phone size:** can you read every line that matters?
4. **Another brand's name:** if it would fit any company, it is not finished.

## Report

**After a fix:** what changed, with times and rule numbers. What you left and why. What needs the person's decision. What you could not check.

**For a review:**

1. One sentence on what the video is for, and one on what is wrong overall.
2. The findings, worst first, each with its time, its rule and the fix. Stop at ten.
3. What to leave alone.
4. What the person has to decide.
5. What you could not check.

You probably measured the sound without hearing it, and saw stills instead of playback. Say so.

For planning a new video, read [references/build.md](references/build.md). For editor and code fixes, read [references/fixes.md](references/fixes.md). For where these rules come from, read [references/sources.md](references/sources.md).
