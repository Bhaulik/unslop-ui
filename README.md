# unslop

**Your website, app or video looks AI-generated. Tell your coding agent to unslop it.**

Three skills for Claude Code, Codex and Cursor. Most of the fixes are deletions.

| Skill | Say this | What it does |
| --- | --- | --- |
| [`unslop-web`](skills/unslop-web/SKILL.md) | "unslop this page" | 50 rules for websites and web apps, plus 5 for the browser |
| [`unslop-mobile`](skills/unslop-mobile/SKILL.md) | "unslop this app" | 18 rules for phones, plus the 46 shared ones that fit |
| [`unslop-video`](skills/unslop-video/SKILL.md) | "unslop this video" | 30 rules for captions, motion, pace, picture and sound |

## See it

| **Web**<br>Everything this page doesn't need falls off. | **Mobile**<br>Meet the thumb you designed for. | **Video**<br>One raccoon, edited two ways. |
| --- | --- | --- |
| [![A web page drops its popups, badges and slogans into a pile](media/film-web.gif)](media/unslop-web.mp4) | [![A cartoon thumb stretches for a button it cannot reach](media/film-mobile.gif)](media/unslop-mobile.mp4) | [![A raccoon paw pulls effects off an editing timeline](media/film-video.gif)](media/unslop-video.mp4) |

Click one to watch it with sound. They're about 30 seconds each.

## Install

```bash
git clone https://github.com/Bhaulik/unslop-ui.git
cd unslop-ui
./install.sh
```

Open a new session in your project and say any of these:

```text
unslop this page
this app doesn't feel native, clean it up
review this video for slop, don't change anything
```

The skills keep your brand, your components and anything that does a job. If a cut looks like a product decision, they point it out and leave it to you.

<details>
<summary>Install one skill, one agent, one project, or uninstall</summary>

```bash
./install.sh --only video     # or web, or mobile
./install.sh --claude         # or --codex, --cursor, --agents
./install.sh --project /path/to/app
./install.sh --copy           # copy instead of link
./install.sh --uninstall
```

By default it links all three into `~/.claude/skills`, `~/.codex/skills`, `~/.cursor/skills` and `~/.agents/skills`. It never overwrites a folder it didn't create.

**Already using `unslop-ui`?** Nothing breaks. It still works on its own. Run `./install.sh` after you pull, and the new skills replace the old link.

</details>

## Web: 50 rules, plus 5 for the browser

<details>
<summary><b>Part 1: rules 1 to 10</b></summary>

| **1. No colored left borders**<br>Your list is not a stack of sticky tabs. | **2. Delete extra text**<br>The label said it. Then the sentence under it said it again. |
| --- | --- |
| ![No colored left borders, before and after](media/01-left-borders.gif) | ![Delete extra text, before and after](media/02-extra-text.gif) |
| **3. Never nest modals**<br>A dialog about a dialog about a dialog. | **4. Write plain copy**<br>Nobody has ever wanted to supercharge their invoices. |
| ![Never nest modals, before and after](media/03-nested-modals.gif) | ![Write plain copy, before and after](media/04-plain-copy.gif) |
| **5. Critique it, then delete more**<br>You missed some. You always miss some. | **6. Badges are for exceptions**<br>If every row is special, none of them are. |
| ![Critique it, then delete more, before and after](media/05-critique-delete.gif) | ![Badges are for exceptions, before and after](media/06-badges.gif) |
| **7. No layout shift**<br>The button moved. You clicked the ad. | **8. Make the full row clickable**<br>Stop making people aim for a tiny “View”. |
| ![No layout shift, before and after](media/07-layout-shift.gif) | ![Make the full row clickable, before and after](media/08-full-row.gif) |
| **9. Study real apps**<br>Someone already solved checkout. | **10. Use one skeleton**<br>Loading should look like the thing that's loading. |
| ![Study real apps, before and after](media/09-study-apps.gif) | ![Use one skeleton, before and after](media/10-one-skeleton.gif) |

</details>

<details>
<summary><b>Part 2: rules 11 to 20</b></summary>

| **11. No glows or gradients**<br>Purple to pink is not a personality. | **12. Emoji are not icons**<br>The rocket is not a savings goal. |
| --- | --- |
| ![No glows or gradients, before and after](media/11-glows-gradients.gif) | ![Emoji are not icons, before and after](media/12-emoji-icons.gif) |
| **13. No fake live dots**<br>That meeting is on Tuesday. It is not live. | **14. No eyebrow labels**<br>POTTERY, REIMAGINED. It's a pottery class. |
| ![No fake live dots, before and after](media/13-live-dots.gif) | ![No eyebrow labels, before and after](media/14-eyebrows.gif) |
| **15. Fix your scrollbar**<br>It shouldn't be the boldest thing on the card. | **16. Buttons name the action**<br>Submit what? To whom? |
| ![Fix your scrollbar, before and after](media/15-scrollbar.gif) | ![Buttons name the action, before and after](media/16-button-labels.gif) |
| **17. Use fewer font sizes**<br>A type scale, not a type collection. | **18. Avoid unusual characters**<br>§ This is not a legal document. |
| ![Use fewer font sizes, before and after](media/17-font-sizes.gif) | ![Avoid unusual characters, before and after](media/18-unusual-chars.gif) |
| **19. Don't invent numbers**<br>99.94% accurate, according to nobody. | **20. Reuse components**<br>Five settings, five different switches. |
| ![Don't invent numbers, before and after](media/19-invented-numbers.gif) | ![Reuse components, before and after](media/20-reuse-components.gif) |

</details>

<details>
<summary><b>Part 3: rules 21 to 30</b></summary>

| **21. Don't draw your photos**<br>That's not a cabin. That's four triangles. | **22. Never use the sparkles icon**<br>✨ Now with AI ✨ So is everything else. |
| --- | --- |
| ![Don't draw your photos, before and after](media/21-real-photos.gif) | ![Never use the sparkles icon, before and after](media/22-sparkles.gif) |
| **23. Write dates and numbers one way**<br>Jan 4, 01/05/27 and “7th of January” walk into a table. | **24. Use color only for meaning**<br>The drill is orange. Why is the drill orange? |
| ![Write dates and numbers one way, before and after](media/23-one-format.gif) | ![Use color only for meaning, before and after](media/24-color-meaning.gif) |
| **25. Highlight rows on hover**<br>Which row are you on? Exactly. | **26. One primary button**<br>Five buttons, all shouting “pick me”. |
| ![Highlight rows on hover, before and after](media/25-row-hover.gif) | ![One primary button, before and after](media/26-one-primary.gif) |
| **27. Delete AI words**<br>Seamlessly. Effortlessly. Meaninglessly. | **28. Use fewer borders**<br>A box in a box in a box. |
| ![Delete AI words, before and after](media/27-ai-words.gif) | ![Use fewer borders, before and after](media/28-fewer-borders.gif) |
| **29. Keep every page the same width**<br>Every tab, a new page width. Surprise. | **30. Align everything exactly**<br>Three pixels off. You can feel it. |
| ![Keep every page the same width, before and after](media/29-same-width.gif) | ![Align everything exactly, before and after](media/30-align.gif) |

</details>

<details>
<summary><b>Part 4: rules 31 to 40</b></summary>

| **31. Make it feel like one app**<br>Three screens, three designers, zero meetings. | **32. No toast for the obvious**<br>You flipped a switch. Congratulations. |
| --- | --- |
| ![Make it feel like one app, before and after](media/31-one-app.gif) | ![No toast for the obvious, before and after](media/32-obvious-toast.gif) |
| **33. Say what went wrong**<br>“Oops!” is not a diagnosis. | **34. Line up your numbers**<br>Decimals like to stand in line. |
| ![Say what went wrong, before and after](media/33-say-what-went-wrong.gif) | ![Line up your numbers, before and after](media/34-line-up-numbers.gif) |
| **35. No arrows on buttons**<br>The button knows where it's going → | **36. Use words customers know**<br>Nobody calls their vacuum “Unit-01”. |
| ![No arrows on buttons, before and after](media/35-button-arrows.gif) | ![Use words customers know, before and after](media/36-customer-words.gif) |
| **37. No grid backgrounds**<br>It's a tax app, not graph paper. | **38. Stop fading everything in**<br>By the time it fades in, they've left. |
| ![No grid backgrounds, before and after](media/37-grid-background.gif) | ![Stop fading everything in, before and after](media/38-fade-in.gif) |
| **39. Number only real steps**<br>01, 02, 03. In what order, exactly? | **40. Match nested corners**<br>Round outside, rounder inside. No. |
| ![Number only real steps, before and after](media/39-real-steps.gif) | ![Match nested corners, before and after](media/40-nested-corners.gif) |

</details>

<details>
<summary><b>Part 5: rules 41 to 50</b></summary>

| **41. One strong visual anchor**<br>Six small things are not one big thing. | **42. Beige is the new AI slop**<br>Cream, serif, terracotta. We've met. |
| --- | --- |
| ![One strong visual anchor, before and after](media/41-visual-anchor.gif) | ![Beige is the new AI slop, before and after](media/42-beige.gif) |
| **43. Keep filters in the URL**<br>Refresh the page. Start again. Enjoy. | **44. No separator characters**<br>2 beds • 64 m² • Floor 3 \| make it stop |
| ![Keep filters in the URL, before and after](media/43-filters-in-url.gif) | ![No separator characters, before and after](media/44-separators.gif) |
| **45. Don't squeeze text**<br>One word per line is a poem, not a setting. | **46. Put controls next to what they change**<br>The Edit button is upstairs. |
| ![Don't squeeze text, before and after](media/45-squeezed-text.gif) | ![Put controls next to what they change, before and after](media/46-controls-nearby.gif) |
| **47. Skip the greeting**<br>Good morning, Dave! Your sink is flooding. | **48. Group related things**<br>Is that label for this field or that one? |
| ![Skip the greeting, before and after](media/47-greeting.gif) | ![Group related things, before and after](media/48-group-related.gif) |
| **49. Change the default font and icons**<br>Inter and Lucide. Bold choice. | **50. Show logos, skip the names**<br>People know what the GitHub logo is. |
| ![Change the default font and icons, before and after](media/49-default-font.gif) | ![Show logos, skip the names, before and after](media/50-logos.gif) |

</details>

<details>
<summary><b>For the browser: rules W1 to W5</b></summary>

- **W1. Show where the keyboard is**
- **W2. Make links real links**
- **W3. Check the widths in between**
- **W4. Leave scrolling alone**
- **W5. Do not interrupt people who just arrived**

</details>

## Mobile: 18 rules for phones

The phone skill checks these first, then 46 of the 50 above. Scrollbars, hover, page width and URL filters stay on the web.

<details>
<summary><b>Rules M1 to M18</b></summary>

| **M1. Put the main action where a thumb reaches**<br>The button is in another time zone. | **M2. Make everything tappable big enough**<br>Four icons, one fingertip. Good luck. |
| --- | --- |
| ![Put the main action where a thumb reaches, before and after](media/m01-thumb-reach.gif) | ![Make everything tappable big enough, before and after](media/m02-tap-size.gif) |
| **M3. Show the main places in a tab bar**<br>The menu icon is where features go to retire. | **M4. Do not shrink the desktop**<br>A spreadsheet, but smaller. And worse. |
| ![Show the main places in a tab bar, before and after](media/m03-tab-bar.gif) | ![Do not shrink the desktop, before and after](media/m04-small-desktop.gif) |
| **M5. Keep the keyboard off the field**<br>You are typing. You think. | **M6. Open the right keyboard**<br>A full alphabet, for six digits. |
| ![Keep the keyboard off the field, before and after](media/m05-keyboard.gif) | ![Open the right keyboard, before and after](media/m06-right-keyboard.gif) |
| **M7. Respect the edges of the phone**<br>The camera ate your headline. | **M8. Use a sheet, not a floating box**<br>Tiny box, tiny X, big thumb. |
| ![Respect the edges of the phone, before and after](media/m07-safe-area.gif) | ![Use a sheet, not a floating box, before and after](media/m08-sheet.gif) |
| **M9. Never make a swipe the only way**<br>Secret handshakes are not a feature. | **M10. Ask for permission when it is needed**<br>We just met. |
| ![Never make a swipe the only way, before and after](media/m09-swipe.gif) | ![Ask for permission when it is needed, before and after](media/m10-permissions.gif) |
| **M11. Skip the welcome carousel**<br>Four slides about an app you already installed. | **M12. Do not stack bars on bars**<br>Header, tabs, search, chips. Oh, and one row. |
| ![Skip the welcome carousel, before and after](media/m11-welcome.gif) | ![Do not stack bars on bars, before and after](media/m12-stacked-bars.gif) |
| **M13. Do not cover the content**<br>The last row lives under a chat bubble. | **M14. Do not hide help behind hover**<br>Hover. On a phone. |
| ![Do not cover the content, before and after](media/m13-floating.gif) | ![Do not hide help behind hover, before and after](media/m14-hover.gif) |
| **M15. Let text grow**<br>Some people need bigger letters. Let them. | **M16. Bring people back to their place**<br>Go back. Start again. Scroll again. |
| ![Let text grow, before and after](media/m15-bigger-text.gif) | ![Bring people back to their place, before and after](media/m16-keep-place.gif) |
| **M17. Work on a bad connection**<br>Trains have tunnels. | **M18. Use the phone's own controls**<br>The phone came with a date picker. |
| ![Work on a bad connection, before and after](media/m17-offline.gif) | ![Use the phone's own controls, before and after](media/m18-system-controls.gif) |

</details>

## Video: 30 rules for edits

It works on finished files, on coded video like HyperFrames and Remotion, and it gives you exact steps for CapCut, Premiere and the rest.

<details>
<summary><b>Rules 1 to 30</b></summary>

**Words on screen**

1. Drop the default caption look
2. Caption phrases, not single words
3. Highlight one idea, not every other word
4. Keep text off faces and out from under the app
5. No emoji or icon for every noun
6. Give people time to read
7. One type family, chosen for the subject
8. No glowing or gradient text
9. Say it once

**Motion**

10. Zoom only when something changes
11. Stop fading everything up
12. Do not enter every scene the same way
13. Let things land, then leave them alone
14. No transition packs
15. Do not move everything at one speed

**Pace**

16. Start with the thing
17. Leave the pause that lands the point
18. Vary the shot length
19. Cut the seconds where nothing changes
20. Show it, do not list it
21. End when it is done

**Picture**

22. B-roll has to prove the line
23. Show the real product
24. Fill the frame
25. Do not cut off the subject
26. Reframe for the shape
27. No generated stand-ins for real things

**Sound**

28. No whoosh on every cut
29. Put the voice first
30. Choose music for this video

</details>

Every rule has exceptions, and the skills say [when to leave things alone](skills/unslop-web/references/exceptions.md). To see the screens full size, clone the repo and open `gallery/index.html`.

## Check without an agent

**Screens.** Point the scanner at a file or folder:

```console
$ python3 skills/unslop-web/scripts/scan.py src/
```

**Finished videos.** This one needs [FFmpeg](https://ffmpeg.org/download.html). It measures pace, dead time, dark bars and loudness, and makes a contact sheet:

```console
$ python3 skills/unslop-video/scripts/check_video.py promo.mp4 --sheet sheet.png
```

**Coded videos.** This counts habits across every scene:

```console
$ python3 skills/unslop-video/scripts/scan_project.py my-video/

rule 18   41 x scenes of the same length (1.805)   index.html:22, ...
rule 28   47 x uses of assets/audio/whoosh.mp3   index.html:78, ...
```

Those two results are real. They're from the first video we made for this repo.

All three give you leads, not verdicts. They can't judge taste.

## Add your own rules

Put rules for one project in `.unslop-ui/rules.md` at its root, or `.unslop-ui/video.md` for videos. For rules you want everywhere, copy [`extensions/example.md`](extensions/example.md). Your design system always wins.

To change the shared rules, edit `skills/unslop-ui/SKILL.md` or the files in `rules/`, then run `python3 scripts/build_skills.py`. It rewrites the web and mobile skills so they can't drift apart.

## Credit

The 50 web rules are [@gkurttech](https://x.com/gkurttech)'s, from his “How to unslop your UI” videos: [part 1](https://x.com/gkurttech/status/2136014514784989589), [part 2](https://x.com/gkurttech/status/2136422260567314558), [part 3](https://x.com/gkurttech/status/2137095387035128179), [part 4](https://x.com/gkurttech/status/2137453999968153607) and [part 5](https://x.com/gkurttech/status/2137800281685471526). Grant Evans's [`deslop-ui`](https://github.com/gwevans/skills) skill added a few more habits. The browser, phone and video rules are ours, with sources for [phones](skills/unslop-mobile/references/sources.md) and [video](skills/unslop-video/references/sources.md).

Gokhan says not to follow the rules blindly. Same here: if breaking one makes your work better, break it.

If you share a video, keep its credit with it:

- **Web:** music “Funky Chunk” by Kevin MacLeod ([incompetech.com](https://incompetech.com)), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Photo by Alex Blăjan, CC0.
- **Mobile:** music “Quirky Dog” by Kevin MacLeod ([incompetech.com](https://incompetech.com)), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Video:** [raccoon footage](https://commons.wikimedia.org/wiki/File:Raccoon_on_Seedskadee_National_Wildlife_Refuge.webm) by Tom Koerner/USFWS, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), edited. The U.S. Fish and Wildlife Service has nothing to do with this project.
- **[The first video](video/unslop-ui-vertical.mp4):** music “Airport Lounge” by Kevin MacLeod ([incompetech.com](https://incompetech.com)), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Photos in the examples are CC0, [listed here](examples/photos/CREDITS.md). Brand logos are from [Simple Icons](https://simpleicons.org) and belong to their owners.

[MIT license](LICENSE)
