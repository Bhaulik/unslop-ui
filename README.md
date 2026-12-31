# unslop-ui

**Your UI looks AI-generated. Say “unslop this screen” and your coding agent fixes it.**

A skill for Claude Code, Codex and Cursor. It has 50 rules, and most of the fixes are deletions.

<p>
  <img src="media/hero-modals.gif" width="32%" alt="Three nested dialogs pull apart in 3D, then become one sheet">
  <img src="media/hero-beige.gif" width="32%" alt="A cream page with a serif headline turns into a bold yellow one">
  <img src="media/hero-toasts.gif" width="32%" alt="Success messages pile up over a settings screen, then slide away">
</p>

## Install

```bash
git clone https://github.com/Bhaulik/unslop-ui.git
cd unslop-ui
./install.sh
```

Then open a project and say any of these:

```text
unslop this screen
this looks AI-generated, clean it up
review this page for slop, don't change anything
```

It keeps your brand, your components and anything that does a job. If a cut looks like a product decision, it points it out and leaves it to you.

<details>
<summary>Install for one agent, one project, or uninstall</summary>

By default the installer links the skill into all four folders:

| Agent | Path |
| --- | --- |
| Claude Code | `~/.claude/skills/unslop-ui` |
| Codex | `~/.codex/skills/unslop-ui` |
| Cursor | `~/.cursor/skills/unslop-ui` |
| Shared | `~/.agents/skills/unslop-ui` |

```bash
./install.sh --claude
./install.sh --codex
./install.sh --cursor
./install.sh --project /path/to/app
./install.sh --copy          # copy instead of symlink
./install.sh --uninstall
```

You can also run `npx skills add . --skill unslop-ui` from this folder, or paste [`SKILL.md`](skills/unslop-ui/SKILL.md) into a project rule.

</details>

## The 50 rules

Open a part to see each rule before and after.

<details open>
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

Every rule has exceptions, and the skill knows [when to leave things alone](skills/unslop-ui/references/exceptions.md). To see the examples full size, including the phone versions, clone the repo and open `gallery/index.html`.

## Scan for slop

No agent needed. Point the scanner at a file or folder:

```console
$ python3 skills/unslop-ui/scripts/scan.py examples/mobile/02-glows-gradients.html

02-glows-gradients.html:5   glow           Glow or colored shadow
02-glows-gradients.html:18  gradient-text  Gradient text

2 finding(s). Scanner is a lead, not a verdict.
```

Output shortened. It only reads code, so it can't judge layout or tone. The first hit above is just the word “glows” in the page title, which is why it calls itself a lead.

## Add your own rules

Copy [`extensions/example.md`](extensions/example.md) and write down what your team is tired of seeing. For rules that belong to one project, put them in `.unslop-ui/rules.md` at its root. Your design system always wins.

## Credit

This skill started with [@gkurttech](https://x.com/gkurttech)'s “How to unslop your UI” videos. All 50 rules are his, from [part 1](https://x.com/gkurttech/status/2136014514784989589), [part 2](https://x.com/gkurttech/status/2136422260567314558), [part 3](https://x.com/gkurttech/status/2137095387035128179), [part 4](https://x.com/gkurttech/status/2137453999968153607) and [part 5](https://x.com/gkurttech/status/2137800281685471526). Grant Evans's [`deslop-ui`](https://github.com/gwevans/skills) skill added a few more habits.

Gokhan says not to follow the rules blindly. Same here: if breaking one makes your screen better, break it.

Music in the [first video](video/unslop-ui-vertical.mp4): “Airport Lounge” by Kevin MacLeod ([incompetech.com](https://incompetech.com)), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you share the video, keep this credit with it.

Photos in the examples are CC0, [listed here](examples/photos/CREDITS.md). Brand logos are from [Simple Icons](https://simpleicons.org) and belong to their owners.

[MIT license](LICENSE)
