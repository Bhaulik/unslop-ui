# unslop-ui

**Your UI looks AI-generated. Say “unslop this screen” and your coding agent fixes it.**

A skill for Claude Code, Codex and Cursor. It has 20 rules, and most of the fixes are deletions.

<p>
  <img src="media/hero-modals.gif" width="32%" alt="Three nested dialogs pull apart in 3D, then become one sheet">
  <img src="media/hero-badges.gif" width="32%" alt="Badges fall off a shipments list until only the delayed one stands out">
  <img src="media/hero-numbers.gif" width="32%" alt="Invented statistics are struck out and replaced with real stock counts">
</p>

<sub>Clips from a ten-rule video, so the numbers don't match the full list below.</sub>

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

## The 20 rules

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
| **11. No glows or gradients**<br>Purple to pink is not a personality. | **12. Emoji are not icons**<br>The rocket is not a savings goal. |
| ![No glows or gradients, before and after](media/11-glows-gradients.gif) | ![Emoji are not icons, before and after](media/12-emoji-icons.gif) |
| **13. No fake live dots**<br>That meeting is on Tuesday. It is not live. | **14. No eyebrow labels**<br>POTTERY, REIMAGINED. It's a pottery class. |
| ![No fake live dots, before and after](media/13-live-dots.gif) | ![No eyebrow labels, before and after](media/14-eyebrows.gif) |
| **15. Fix your scrollbar**<br>It shouldn't be the boldest thing on the card. | **16. Buttons name the action**<br>Submit what? To whom? |
| ![Fix your scrollbar, before and after](media/15-scrollbar.gif) | ![Buttons name the action, before and after](media/16-button-labels.gif) |
| **17. Use fewer font sizes**<br>A type scale, not a type collection. | **18. Avoid unusual characters**<br>§ This is not a legal document. |
| ![Use fewer font sizes, before and after](media/17-font-sizes.gif) | ![Avoid unusual characters, before and after](media/18-unusual-chars.gif) |
| **19. Don't invent numbers**<br>99.94% accurate, according to nobody. | **20. Reuse components**<br>Five settings, five different switches. |
| ![Don't invent numbers, before and after](media/19-invented-numbers.gif) | ![Reuse components, before and after](media/20-reuse-components.gif) |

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

The rules come from [@gkurttech](https://x.com/gkurttech)'s “How to unslop your UI” videos, [part 1](https://x.com/gkurttech/status/2136014514784989589) and [part 2](https://x.com/gkurttech/status/2136422260567314558). Some extra habits come from Grant Evans's [`deslop-ui`](https://github.com/gwevans/skills). Gokhan's own advice is not to follow the rules blindly, and that applies here too.

There is also an [earlier video](video/unslop-ui-vertical.mp4) of ten rules. Its music is “Airport Lounge” by Kevin MacLeod ([incompetech.com](https://incompetech.com)), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Keep that credit if you share it.

[MIT license](LICENSE)
