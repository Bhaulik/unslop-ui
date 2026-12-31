---
name: unslop-ui
description: >
  The original all-in-one UI cleanup skill: 50 rules for screens that look
  AI-generated. Kept for people who installed it before it was split. Prefer
  unslop-web for websites, unslop-mobile for phone apps and unslop-video for
  videos when they are installed. Otherwise use this when the user says "unslop",
  "this looks AI-generated" or "clean up the UI".
---

# Unslop UI

You are cleaning an interface so it stops reading as AI-generated. Most fixes are deletions and restraint. Keep the product's real purpose, brand, and necessary actions. Do not invent new features or redesign the whole system.

Rules are guidelines for when AI is on autopilot. The final UI should carry clear intention. There are legitimate exceptions. Study real apps and iterate. Do not follow any rule blindly.

Sources: @gkurttech [part 1](https://x.com/gkurttech/status/2136014514784989589), [part 2](https://x.com/gkurttech/status/2136422260567314558), [part 3](https://x.com/gkurttech/status/2137095387035128179), [part 4](https://x.com/gkurttech/status/2137453999968153607) and [part 5](https://x.com/gkurttech/status/2137800281685471526). Extra habits from Grant Evans's `deslop-ui` skill are in the references.

## How to work

1. **Identify the target.** Work on the screen(s) or files the user named. If none are named, work on the UI files changed in this conversation or the main screens of the project.
2. **Read the code and the live page.** A saved snapshot can be an empty loading shell, a bot-check page, or HTML without its CSS. Layout shift, loading, scrollbars, and click targets often only appear when the page is live. If the snapshot is a shell, open the live page.
3. **Apply the rules below in order.** Note which ones are violated and where. Skip a rule if it is not broken.
4. **Do the critique pass (rule 5) last.** After the other fixes, delete more.
5. **Use the project's own components, tokens, and conventions.** This is a cleanup, not a redesign. Rule 20 is the same idea: reuse what the product already has.
6. **Preserve function.** After changes, verify every needed action and fact is still reachable. Report (do not silently remove) anything that looks like a real product decision rather than decoration.
7. **Study real apps (rule 9).** If the user has referenced real products or you can see existing good screens in the codebase, prefer those patterns over generic ones.
8. **Do not rebrand.** Rules 41, 42 and 49 change a product's imagery, palette or typeface. On an existing brand, suggest those and let the user decide. On a new or unbranded screen, apply them. A live marketing site, a public design system, or a house style is a brand: leave house CTAs, slogans, chosen type, two-tone headlines, and ambient brand motion, and say so. Mock product UI, customer screenshots, and community gallery cards are not the page chrome.
9. **Read extensions if present.** If the project or this skill has extra rules in `extensions/` or `references/`, apply them after the 50 core rules. See [references/extend.md](references/extend.md).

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
**Keep:** Information people cannot guess (limits, costs, irreversible consequences, format requirements, legal text, real errors). Keep every real field label. Do not replace labels with placeholders (search boxes can use an icon and placeholder with a screen-reader label). On a marketing homepage, a short line under a section title can stay if it adds a fact the heading does not.

### 3. Never nest modals
**Tell:** A dialog that opens another dialog.  
**Fix:** At most one modal at a time. Bring the sub-task into the open modal (inline fields, expanding section, step that replaces content) or move the whole task to a page.  
**Confirmations:** Prefer undo or a draft. If a confirmation is truly needed, swap it into the current dialog's content.  
**Keep:** Menus, comboboxes, date pickers, and tooltips inside a modal (these are popovers, not nested modals).

### 4. Write plain copy
**Tell:** Headings that sound like ads, slogans, "X, not Y" phrasing, cute labels, or jargon leaked from the codebase.  
**Fix:** Name the thing literally. Use words customers understand and one term per concept.  
**Keep:** A deliberately chosen brand voice on marketing pages.

### 5. Critique it, then delete more
Do this as a separate final pass after the other fixes.  
Say in one sentence what the person came to this screen to do. Then examine every element and ask what they would lose without it.  
Typical leftovers: greetings ("Welcome back…"), repeated facts, extra metadata lines, timestamps and counts nobody uses. Delete those. Stat cards and filters nobody seems to use are the user's call, so suggest cutting them.  
A clean list screen often needs only a title, a primary action, and rows with the essential facts. On a marketing homepage, do not strip the page down to a product-UI skeleton.

### 6. Badges are for exceptions
**Tell:** A colored badge/pill on every row so nothing stands out.  
**Fix:** Badge only the rows that need attention. Put the normal state in ordinary secondary text ("Delivered Dec 18").  
**Keep the information:** Before removing a badge, make sure the state still appears in the row. If people need to compare many normal statuses, use a plain text column instead of badges. If every row has the same normal state, say it once above the list.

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
**Keep:** A brand that already owns its gradient or house palette, including a loud one, or a chart series that needs more than one hue.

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
**Keep:** A real category the user needs in order to scan, set as ordinary text rather than a decorative chip. A campaign chip, a NEW pill, or a product label that names a real offer stays.

### 15. Fix your scrollbar
**Tell:** A thick default OS scrollbar cutting through a card or inner list.  
**Fix:** Style inner scrollbars to be thin and quiet, or overlay them so they do not steal layout. Do not hide the fact that a list scrolls.  
**Keep:** The page-level browser scrollbar.

### 16. Buttons name the action
**Tell:** Submit, OK, Confirm, Get started.  
**Fix:** The button says the exact action: "Send invite", "Create term", "Archive class".  
**Keep:** A dialog whose action is already named in the title and the button is a standard system control the platform owns. On an established brand, house CTAs such as "Learn more", "Get started", or "Buy" stay, and you list them.

### 17. Use fewer font sizes
**Tell:** A stack of 22, 26, 30, 34, 36, 40, 45, 55, 56px on one card.  
**Fix:** A small type scale. Title, body, secondary. Same role, same size.  
**Keep:** A display size on a marketing hero, used once.

### 18. Avoid unusual characters
**Tell:** ¶ § decorative numbering, curly quotes used as ornament, em dashes as decoration, ellipsis characters in UI chrome.  
**Fix:** Ordinary punctuation and plain headings. "How to send it back", not "§ 1 How to send it back".  
**Keep:** Characters that are the content (code, a quoted passage, a legal citation).

### 19. Don't invent numbers
**Tell:** "6,545+ happy customers", "65.4% uptime", "7x faster", "10x", "2 billion+", "1,000 times" with no source.  
**Fix:** Show real product data, or remove the stats. A shop tool can show "Oat milk, 6 left".  
**Keep:** Real metrics from the product, clearly labeled. Catalog counts, footnoted company figures, named customer claims, and a figure inside a customer quote stay. List an unsourced brand claim; do not strip it as if it were product UI. Invented testimonials, logos, and urgency go here too.

### 20. Reuse components
**Tell:** The same setting rendered as a toggle, then a Yes/No dropdown, then an On/Off segment.  
**Fix:** One control for one kind of choice. Reuse the project's existing switch, button, and field.  
**Keep:** A different control when the choice is actually different (a date is not a boolean).

## Part 3 — 10 more rules

### 21. Don't draw your photos
**Tell:** A gradient sunset, SVG scene or CSS shape standing where a photo of a real place, person or product belongs.  
**Fix:** Use the real photo from the project or the user. If there isn't one, leave a plain neutral placeholder, say which image is missing, and never pass a stock or generated picture off as the real thing.  
**Keep:** Illustration that is the brand's own style, initials for avatars, charts and maps.

### 22. Never use the sparkles icon
**Tell:** ✨ or a four-point star on anything that uses AI, or on anything that wants to look clever. Icon IDs such as `wand-magic-sparkles` count.  
**Fix:** Delete the icon and name the action: "Summarize", "Shorten". People care what the button does, not what runs it.  
**Keep:** Nothing on a new screen. On an established brand, list a house AI mark and leave it. If people must know content was generated, say so in words.

### 23. Write dates and numbers one way
**Tell:** "Jan 4, 2027", "01/05/27" and "7th of January" in one column. "$1.4k" next to "980 USD".  
**Fix:** One date format, one currency format and one precision per product. Use one shared formatter (`Intl.DateTimeFormat`, `Intl.NumberFormat`), not hand-built strings.  
**Keep:** Relative time where recency is the point, and a compact form on chart axes.

### 24. Use color only for meaning
**Tell:** Every icon, tag and avatar gets its own hue and none of them mean anything.  
**Fix:** Make the default neutral. Spend color on state that needs attention, such as overdue or failed, and pair it with words so it is not the only signal.  
**Keep:** Chart series, calendar categories, one brand accent on the primary action, and category colors a brand already uses on marketing cards.

### 25. Highlight rows on hover
**Tell:** Rows that open something but do not react to the pointer.  
**Fix:** Give clickable rows a quiet background on hover, the same on `:focus-visible`, and a pressed state for touch.  
**Keep:** Rows that do nothing stay still. A highlight on a static row is a false promise.

### 26. One primary button
**Tell:** Edit, Download, Duplicate and Send all filled in the same strong color.  
**Fix:** Fill the one action the person came for. Make the rest quiet, outlined or plain text.  
**Keep:** Separate cards that each hold their own decision, such as a list of plans.

### 27. Delete AI words
**Tell:** Seamlessly, effortless, supercharge, superpowers, stunning, elevate, unlock, empower, leverage, cutting-edge, game-changing.  
**Fix:** Delete the word and read the sentence again. It usually still works: "Seamlessly plan the week" becomes "Plan the week". If nothing is left, the sentence said nothing.  
**Keep:** The rare case where the word is literal, such as "Unlock door". On an established marketing brand, list house AI words and leave the voice. Still flag them on a new or unbranded page.

### 28. Use fewer borders
**Tell:** A box in a box in a box: page, section, row and value each outlined.  
**Fix:** Remove borders from the inside out. Group with space first, then a single hairline, then one surface color.  
**Keep:** Inputs, table rules in dense data, and edges people must see to drag or drop.

### 29. Keep every page the same width
**Tell:** The content column jumps wider or narrower as you move between tabs or pages.  
**Fix:** One shared container with one max width and one set of side margins, used by every page in the section. Reserve the scrollbar's space with `scrollbar-gutter: stable`.  
**Keep:** A deliberate change of mode, such as a full-bleed canvas, map or reading view.

### 30. Align everything exactly
**Tell:** Titles, labels, inputs and buttons start a few pixels apart.  
**Fix:** Pick one left edge and put everything on it. Look for stray margins, mixed padding and icons with built-in space. Check the rendered positions, not just the code.  
**Keep:** Optical nudges for round or pointed shapes, and real indentation that shows nesting.

## Part 4 — 10 more rules

### 31. Make it feel like one app
**Tell:** Sibling screens disagree: one title is centered, one is bold, and three primary buttons have three shapes and three capitalizations.  
**Fix:** Open the screens side by side. Match title position and size, row height, button shape, padding and wording. Fix the shared component rather than each page.  
**Keep:** A screen with a different job, such as checkout or onboarding.

### 32. No toast for the obvious
**Tell:** "Success! Setting updated successfully" after a switch that already moved.  
**Fix:** Let the control show the result. Use a toast only when the result is somewhere the person cannot see, or when it carries an undo.  
**Keep:** Background work finishing, undo after a delete, and every failure. If the save fails, put the control back and say why.

### 33. Say what went wrong
**Tell:** "Oops! Something went wrong. Please try again later."  
**Fix:** Say what happened, what to do next, and mark the field at fault: "Your card expired in November. Pay with another card." The button offers the fix ("Change card"), not a retry that cannot work.  
**Keep:** A general message when the cause is truly unknown. Say what was saved and give a reference to quote. Never expose security details, such as which half of a login was wrong.

### 34. Line up your numbers
**Tell:** Amounts in a column start at the same place, so the digits do not line up.  
**Fix:** Right-align numeric columns and their headers, use `font-variant-numeric: tabular-nums`, and show the same number of decimals in every row.  
**Keep:** Phone numbers, years, IDs and other numbers nobody compares by size.

### 35. No arrows on buttons
**Tell:** "Book now →", "Get a quote →", "Learn more →".  
**Fix:** Delete the arrow. The label is enough.  
**Keep:** A chevron on a row that opens a page, back and next in a pager, and ↗ on a link that leaves the site. On an established brand, list house CTA chevrons and leave them.

### 36. Use words customers know
**Tell:** Internal names on the customer's screen: "Unit-01", "DISCONNECTED", "Initiate retrieval". Also "utilize".  
**Fix:** Use the words a customer would say on the phone: "Living room vacuum", "Unplugged", "Send home". Turn raw values into meaning, so 04:58 becomes "5 minutes left".  
**Keep:** Expert terms in an expert's tool. A pilot, a nurse and a developer each have real vocabulary. Leaked translation keys such as `sections.analytics.title` are internal names: replace them with the words on the screen. Screen-reader text that leaks a suffix such as "a11y text suffix" is the same kind of leak.

### 37. No grid backgrounds
**Tell:** Faint graph paper, dots or blueprint lines behind a hero.  
**Fix:** Delete it and use a plain background. If the page then feels empty, it needs real content or a visual anchor (rule 41), not texture.  
**Keep:** Canvases where the grid does a job, such as design tools, floor plans and charts. A grid inside a product illustration or card stays. A page-wide dot field behind a graph product is still decoration.

### 38. Stop fading everything in
**Tell:** Sections start invisible and drift up as you scroll, so fast scrollers see a blank page.  
**Fix:** Render content visible. Delete scroll reveals and staggered entrances.  
**Keep:** Motion that explains a change the person just caused, kept short and turned off for `prefers-reduced-motion`. Ambient motion a brand already owns, such as a live ticker or a signature film, stays.

### 39. Number only real steps
**Tell:** 01, 02, 03 on a list of benefits that has no order.  
**Fix:** Number things only when order matters. Drop the numbers from the rest, and never zero-pad.  
**Keep:** Real sequences, rankings, and items people refer to by number.

### 40. Match nested corners
**Tell:** A rounded button or image inside a rounded card with the same radius, so the gap pinches at the corners.  
**Fix:** Inner radius = outer radius minus the gap between them. A 20px card with 8px padding takes a 12px radius inside.  
**Keep:** Pills, circles, and inner items far enough from the corner that nobody compares the curves. Never go below 0.

## Part 5 — 10 more rules

### 41. One strong visual anchor
**Tell:** A page of evenly sized text blocks with nothing to look at first.  
**Fix:** Give the page one dominant thing that belongs to the subject: a real photo, a large number, a map, the product itself. Then cut the text it replaces.  
**Keep:** Settings, tables and forms, where the anchor is the title or the data. Do not decorate a work tool.

### 42. Beige is the new AI slop
**Tell:** Cream background, serif headline, terracotta button. It is what a model makes when told to avoid purple.  
**Fix:** Take color and type from the subject. A bike shop, a bank and a piano teacher should not share a palette. Test: swap in another product's name. If the page still fits, it is not designed yet. Do not trade beige for another default.  
**Keep:** A brand that already owns cream or a serif.

### 43. Keep filters in the URL
**Tell:** Filter, search, sort or tab state disappears on refresh, and a shared link opens the unfiltered page.  
**Fix:** Store that state in the query string (`?dogs=yes&max=10`), read it on load, and make Back work. Use readable names and leave out defaults.  
**Keep:** Unsaved drafts, open menus, and anything private. Never put personal data or tokens in a URL.

### 44. No separator characters
**Tell:** "2 beds • 64 m² • Floor 3 | $1,450 per month • Free from Feb 1".  
**Fix:** Let layout separate facts. Put comparable facts in columns, move the important one to the right edge, and use space between the rest. If it is really a sentence, write it with commas.  
**Keep:** Breadcrumbs, and characters that belong to the value itself, such as a date range or a phone number.

### 45. Don't squeeze text
**Tell:** A label wraps to four lines because the control beside it took the room.  
**Fix:** Give text the space first. Swap a wide segmented control for a compact select, or stack the control under the label. Check it with the longest real string and with larger text.  
**Keep:** Short labels that fit on one line, and truncation with the full value available.

### 46. Put controls next to what they change
**Tell:** A "Quick actions" box at the top holding Change plan, Replace card and Edit address, far from the plan, card and address.  
**Fix:** Move each control onto the row it changes and shorten its label, since the row gives the context: "Change", "Replace", "Edit". Give it a full accessible name.  
**Keep:** Actions on the whole page or on a selection, which belong in the header or toolbar.

### 47. Skip the greeting
**Tell:** "Good morning, Dave! 👋 Here's what's happening today."  
**Fix:** Use that space for the answer: "5 repairs today", then the list.  
**Keep:** A real first-run welcome, once.

### 48. Group related things
**Tell:** The same gap everywhere, so a label sits as close to the field above it as to its own.  
**Fix:** Make space inside a group clearly smaller than space between groups. A label hugs its field, fields sit close, and sections sit far apart. About 1 : 2 : 4 works.  
**Keep:** Dense tables, where hairlines do the grouping.

### 49. Change the default font and icons
**Tell:** The stock sans and stock line icons every generated app ships with, untouched.  
**Fix:** Choose a typeface that suits the subject and an icon set whose weight and corners match it. Change both together, and make sure the font has tabular figures and the languages you need.  
**Keep:** A product that chose its font on purpose, and system fonts in native apps or standalone utility pages.

### 50. Show logos, skip the names
**Tell:** A text list of well-known apps, each with its own "Connect" button.  
**Fix:** Show a grid of logos and make each tile the button. Keep the name for screen readers and tooltips (`aria-label="Connect GitHub"`), and use the official marks unaltered.  
**Keep:** Names for brands people may not recognize, logos that look alike, and long lists that need search.

## Additional habits

- Show each fact once per page.
- Inputs need one label; avoid sublabels except for real errors.

For keep/cut judgment, read [references/exceptions.md](references/exceptions.md). For before/after teaching screens, read [references/examples.md](references/examples.md). For more tells, read [references/extras.md](references/extras.md).

## Modes

- **Fix** (default when asked to unslop, clean up, or make it look designed): apply the rules, then report.
- **Review** (when asked to audit, critique, or "what's wrong"): list findings with location, problem, and fix. Change nothing.
- **Build** (when generating a new screen): follow the rules while writing, then run rule 5 before showing it.

## Output

After applying the skill, briefly list what you changed and which rules you applied. If you left something that might still look AI-generated, note it and why. Name suggested cuts that need a product decision. Say what you did not check (for example, loading behavior you never saw run).
