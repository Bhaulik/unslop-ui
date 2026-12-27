# Unslop UI

A personal skill for cleaning AI-generated interfaces. Most fixes are deletions.

The 20 rules come from Gokhan’s videos [How to unslop your UI, part 1](https://x.com/gkurttech/status/2136014514784989589) and [part 2](https://x.com/gkurttech/status/2136422260567314558). He later pointed people to Grant Evans’s [`deslop-ui` skill](https://github.com/gwevans/skills) and said the rules should not be followed blindly. This repo is a self-contained version you can install, extend, and reuse.

Open the [gallery](gallery/index.html) locally for the desktop and phone examples, or scroll the GIFs below. There is also a [55 second vertical video](video/unslop-ui-vertical.mp4) covering ten of the rules.

## Install

```bash
git clone https://github.com/Bhaulik/unslop-ui.git
cd unslop-ui
./install.sh
```

That links the skill into every agent it finds:

| Agent | Personal path |
| --- | --- |
| Claude Code | `~/.claude/skills/unslop-ui` |
| Codex | `~/.codex/skills/unslop-ui` |
| Cursor | `~/.cursor/skills/unslop-ui` |
| Shared agents folder | `~/.agents/skills/unslop-ui` |

```bash
./install.sh --claude
./install.sh --codex
./install.sh --cursor
./install.sh --project /path/to/app
./install.sh --copy          # copy instead of symlink
./install.sh --uninstall
```

Then say: “unslop this screen”, “this looks AI-generated”, or “clean up the UI”.

You can also paste `skills/unslop-ui/SKILL.md` into a project rule, or run:

```bash
npx skills add . --skill unslop-ui
```

## Part 1

### 1. No colored left borders
![No colored left borders](media/01-left-borders.gif)

### 2. Delete extra text
![Delete extra text](media/02-extra-text.gif)

### 3. Never nest modals
![Never nest modals](media/03-nested-modals.gif)

### 4. Write plain copy
![Write plain copy](media/04-plain-copy.gif)

### 5. Critique it, then delete more
![Critique it, then delete more](media/05-critique-delete.gif)

### 6. Badges are for exceptions
![Badges are for exceptions](media/06-badges.gif)

### 7. No layout shift
![No layout shift](media/07-layout-shift.gif)

### 8. Make the full row clickable
![Make the full row clickable](media/08-full-row.gif)

### 9. Study real apps
![Study real apps](media/09-study-apps.gif)

### 10. Use one skeleton
![Use one skeleton](media/10-one-skeleton.gif)

## Part 2

### 11. No glows or gradients
![No glows or gradients](media/11-glows-gradients.gif)

### 12. Emoji are not icons
![Emoji are not icons](media/12-emoji-icons.gif)

### 13. No fake live dots
![No fake live dots](media/13-live-dots.gif)

### 14. No eyebrow labels
![No eyebrow labels](media/14-eyebrows.gif)

### 15. Fix your scrollbar
![Fix your scrollbar](media/15-scrollbar.gif)

### 16. Buttons name the action
![Buttons name the action](media/16-button-labels.gif)

### 17. Use fewer font sizes
![Use fewer font sizes](media/17-font-sizes.gif)

### 18. Avoid unusual characters
![Avoid unusual characters](media/18-unusual-chars.gif)

### 19. Don't invent numbers
![Don't invent numbers](media/19-invented-numbers.gif)

### 20. Reuse components
![Reuse components](media/20-reuse-components.gif)

## Extend

Add a markdown file under `extensions/`. The skill reads that folder after the 20 core rules. A consuming project can also drop `.unslop-ui/rules.md` at its root. Project design-system rules win.

Copy `extensions/example.md` to start.

## Scan

```bash
python3 skills/unslop-ui/scripts/scan.py path/to/ui
```

The scanner flags code-level tells. It cannot judge layout, tone, or whether a badge is an exception.

## Credit

Rules from [@gkurttech](https://x.com/gkurttech). Related skill: [gwevans/skills](https://github.com/gwevans/skills). Use this as a filter, then look at the screen and iterate.

Video music: "Airport Lounge" by Kevin MacLeod ([incompetech.com](https://incompetech.com)), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Keep this credit if you share the video.
