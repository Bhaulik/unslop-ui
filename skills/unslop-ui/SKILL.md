---
name: unslop-ui
description: >
  Audit and fix AI-generated or generic UI so it stops looking AI-slopped.
  Applies 20 unslop rules from Gokhan's parts 1 and 2: no colored left borders,
  delete extra text, never nest modals, plain copy, critique-and-delete, badges
  only for exceptions, no layout shift, full-row clickable, study real apps,
  single skeleton, no glows or gradients, emoji are not icons, no fake live dots,
  no eyebrow labels, fix scrollbars, buttons name the action, fewer font sizes,
  avoid unusual characters, don't invent numbers, reuse components. Use when the
  user says "unslop", "this looks AI-generated", "clean up the UI", "make this
  look designed", "remove slop", or asks to improve a screen, list, form, modal,
  or loading state.
---

# Unslop UI

You are cleaning an interface so it stops reading as AI-generated. Most fixes are deletions and restraint. Keep the product's real purpose, brand, and necessary actions. Do not invent new features or redesign the whole system.

Rules are guidelines for when AI is on autopilot. The final UI should carry clear intention. There are legitimate exceptions. Study real apps and iterate. Do not follow any rule blindly.

Sources: [@gkurttech part 1](https://x.com/gkurttech/status/2136014514784989589) and [part 2](https://x.com/gkurttech/status/2136422260567314558). Extra habits from Grant Evans's `deslop-ui` skill are in the references.

## How to work

1. **Identify the target.** Work on the screen(s) or files the user named. If none are named, work on the UI files changed in this conversation or the main screens of the project.
2. **Read the code** (and render/preview if possible). Layout shift, loading, scrollbars, and click targets often only appear when the page is live.
3. **Apply the rules below in order.** Note which ones are violated and where. Skip a rule if it is not broken.
4. **Do the critique pass (rule 5) last.** After the other fixes, delete more.
5. **Use the project's own components, tokens, and conventions.** This is a cleanup, not a redesign. Rule 20 is the same idea: reuse what the product already has.
6. **Preserve function.** After changes, verify every needed action and fact is still reachable. Report (do not silently remove) anything that looks like a real product decision rather than decoration.
7. **Study real apps (rule 9).** If the user has referenced real products or you can see existing good screens in the codebase, prefer those patterns over generic ones.
8. **Read extensions if present.** If the project or this skill has extra rules in `extensions/` or `references/`, apply them after the 20 core rules. See [references/extend.md](references/extend.md).

If the user asked only for a review, report findings and change nothing.

Before deleting: decoration and repeated words can go. If something does a job (a filter, a metric, a field, an action), removing it is a product decision. "This looks AI-generated, unslop it" does not cover removing filters, metrics, or content images. "Strip this down to the essentials" does.

## Part 1 — 10 rules

### 1. No colored left borders
**Tell:** Cards or list rows with a thick colored strip on the left edge (often different colors with no meaning).  
**Fix:** Delete the strip. Use spacing, a quiet background, or a simple divider. Do not move the color to a top border, dot, or tinted icon.  
**Look for:** `border-l-*`, `border-left`, `::before` strips, narrow absolute bars.  
**Keep:** Strips that carry real meaning (calendar categories, diff gutters, selected nav, blockquotes). If the strip was the only status indicator, put the status in plain text.

### 2. Delete extra text
**Tell:** Sentences under titles that restate the page, helper text that repeats the label, notes under buttons that say what the button does.  
**Fix:** Delete it. A label + control is usually enough.  
**Test:** If a person who only reads the label and control would make the same choice, the extra sentence goes.  
**Keep:** Information people cannot guess (limits, costs, irreversible consequences, format requirements, legal text, real errors). Keep every real field label. Do not replace labels with placeholders.

### 3. Never nest modals
**Tell:** A dialog that opens another dialog.  
**Fix:** At most one modal at a time. Bring the sub-task into the open modal (inline fields, expanding section, step that replaces content) or move the whole task to a page.  
**Confirmations:** Prefer undo or a draft. If a confirmation is truly needed, swap it into the current dialog's content.  
**Keep:** Menus, comboboxes, date pickers, and tooltips inside a modal (these are popovers, not nested modals).

### 4. Write plain copy
**Tell:** Headings that sound like ads, slogans, "X, not Y" phrasing, cute labels, or jargon leaked from the codebase.  
**Fix:** Name the thing literally. Use words customers understand and one term per concept.  
**Keep:** A deliberately chosen brand voice on marketing pages (still prefer specific over clever).

### 5. Critique it, then delete more
Do this as a separate final pass after the other fixes.  
Say in one sentence what the person came to this screen to do. Then examine every element and ask what they would lose without it.  
Typical leftovers: greetings ("Welcome back…"), stat cards nobody acts on, unnecessary filter pills, extra metadata lines, low-value timestamps or counts.  
A clean list screen often needs only a title, a primary action, and rows with the essential facts.

### 6. Badges are for exceptions
**Tell:** A colored badge/pill on every row so nothing stands out.  
**Fix:** Badge only the rows that need attention. Put the normal state in ordinary secondary text ("Delivered Dec 18").  
**Keep the information:** Before removing a badge, make sure the state still appears in the row. If people need to compare many normal statuses, use a plain text column instead of badges.

### 7. No layout shift
**Tell:** Content loads and pushes the page (buttons move under the cursor, images pop in and reflow).  
**Fix:** Reserve the final space from the first paint.  
- Images/embeds: width/height or aspect-ratio + quiet placeholder.  
- Buttons that go into a loading state: hold the width.  
- Changing numbers: `tabular-nums`.  
- Hover/selected states: no change in border width or font weight that shifts layout.  
- Late banners: reserved slot or overlay that does not push content.

### 8. Make the full row clickable
**Tell:** A list where only a tiny "View" link is the target.  
**Fix:** Make the whole row the interactive target, with a clear hover and visible focus state. Replace repeated "View" links with a chevron or nothing.  
**Build it properly:** Use a real `<a>` or `<button>`, not `onClick` on a `div`. If the row contains other controls, stretch the main link over the row and raise the other controls above it so they remain clickable. Ensure keyboard and screen-reader support.

### 9. Study real apps
Prefer patterns that already exist in well-regarded products or in the rest of this codebase. Do not invent a new visual language for every screen. When in doubt, look at how real apps handle the same pattern (lists, forms, modals, loading, empty states). Copy structure, not branding. Never claim you studied an app you did not open.

### 10. Use one skeleton
**Tell:** Multiple different skeleton styles, chained skeletons, or a skeleton that does not match the final layout (causes shift when content arrives).  
**Fix:** Use a single skeleton shape that matches the real content's layout. Never flash an empty state while loading if you already know the shape. Prefer one consistent loading treatment. On refetch, keep the current content visible.

## Part 2 — 10 more rules

### 11. No glows or gradients
**Tell:** Purple-to-pink gradient cards, gradient text, glowing buttons, colored shadows.  
**Fix:** Solid surfaces, solid text, one quiet accent if needed. Depth comes from spacing and a hairline, not a glow.  
**Keep:** A brand that already owns a restrained gradient, or a chart series that needs more than one hue.

### 12. Emoji are not icons
**Tell:** 💰 🚀 🔥 📈 used as nav or row icons.  
**Fix:** Use the project's icon set, or one line-icon set at one size and stroke. Or no icon.  
**Keep:** Emoji that is the content (a reaction, a user-typed message).

### 13. No fake live dots
**Tell:** A green or pulsing dot on every row, including things that are not live. A "Live" pill on a static list.  
**Fix:** Show a live mark only on the item that is actually live. Everything else is plain text ("Tomorrow at 9:00 AM").  
**Keep:** A real in-progress call, recording, or connection.

### 14. No eyebrow labels
**Tell:** A small pill or tracked-out label above the heading ("THE RULE", "POTTERY, REIMAGINED").  
**Fix:** Delete it. The heading is enough.  
**Keep:** A real category the user needs in order to scan, set as ordinary text rather than a decorative chip.

### 15. Fix your scrollbar
**Tell:** A thick default OS scrollbar cutting through a card or inner list.  
**Fix:** Style inner scrollbars to be thin and quiet, or overlay them so they do not steal layout. Do not hide the fact that a list scrolls.  
**Keep:** The page-level browser scrollbar.

### 16. Buttons name the action
**Tell:** Submit, OK, Confirm, Get started.  
**Fix:** The button says the exact action: "Send invite", "Create term", "Archive class".  
**Keep:** A dialog whose action is already named in the title and the button is a standard system control the platform owns.

### 17. Use fewer font sizes
**Tell:** A stack of 22, 26, 30, 34, 36, 40, 45, 55, 56px on one card.  
**Fix:** A small type scale. Title, body, secondary. Same role, same size.  
**Keep:** A display size on a marketing hero, used once.

### 18. Avoid unusual characters
**Tell:** ¶ § decorative numbering, curly quotes used as ornament, em dashes as decoration, ellipsis characters in UI chrome.  
**Fix:** Ordinary punctuation and plain headings. "How to send it back", not "§ 1 How to send it back".  
**Keep:** Characters that are the content (code, a quoted passage, a legal citation).

### 19. Don't invent numbers
**Tell:** "6,545+ happy customers", "65.4% uptime", "7x faster" with no source.  
**Fix:** Show real product data, or remove the stats. A shop tool can show "Oat milk, 6 left".  
**Keep:** Real metrics from the product, clearly labeled.

### 20. Reuse components
**Tell:** The same setting rendered as a toggle, then a Yes/No dropdown, then an On/Off segment.  
**Fix:** One control for one kind of choice. Reuse the project's existing switch, button, and field.  
**Keep:** A different control when the choice is actually different (a date is not a boolean).

## Additional habits

- Show each fact once per page.
- Inputs need one label; avoid sublabels except for real errors.
- No zero-padded numbering ("01", "02") unless the content is a real sequence.
- Avoid joining words with separators (`word · word`, `a | b`) when a layout can do the job.
- Use the fewest borders possible and never nest them unnecessarily.
- One filled primary button per view when possible.
- Keep tabs/filters in the URL when they represent shareable state.
- No sparkle icons for "AI".

For keep/cut judgment, read [references/exceptions.md](references/exceptions.md). For before/after teaching screens, read [references/examples.md](references/examples.md). For more tells, read [references/extras.md](references/extras.md).

## Modes

- **Fix** (default when asked to unslop, clean up, or make it look designed): apply the rules, then report.
- **Review** (when asked to audit, critique, or "what's wrong"): list findings with location, problem, and fix. Change nothing.
- **Build** (when generating a new screen): follow the rules while writing, then run rule 5 before showing it.

## Output

After applying the skill, briefly list what you changed and which rules you applied. If you left something that might still look AI-generated, note it and why. Name suggested cuts that need a product decision. Say what you did not check (for example, loading behavior you never saw run).
