# Extra tells

Apply these after the 50 core rules. They come from the same family of critiques: Grant Evans's `deslop-ui` notes, and common leftover habits after a first cleanup.

## Copy

- AI writes like an ad campaign, like the reader already has context, or like it is being funny on purpose. Rewrite to literal product language.
- Buttons name the exact action. The toast uses the same verb ("Create booking" → "Booking created").
- One term per concept on every surface. Do not leak enum names, route paths, or internal jargon.
- Cut secondary explanation. If people need it to decide, show it. Never leave it only in a tooltip, because touch screens have no hover.
- Do not invent metrics, testimonials, logos, or urgency.
- Two-tone headlines, the same CTA repeated down the page, and a sparkle on every AI button are marketing tells. Cut the decoration on a new or unbranded page. On an established brand, keep the house headline treatment and house CTA, and list them.
- Tiny type, sparkles, and status dots inside a product mock or a customer screenshot are not page chrome.
- A promo bar can keep its offer. Separate the facts with layout, not a pipe or a middle dot.
- A skeleton mock or a preview that does not match the spec is unfinished, not a finished screen.

## Surfaces

- Glass cards with a white inner highlight.
- Nested cards (a card inside a card inside a card).
- Decorative icons above every heading.
- One-off spacing values that break a 4px rhythm.

## Layout and behavior

- One dominant element per view.
- Align sibling controls to the same size.
- Show a summary first and cap long lists with "Show more".
- Empty states appear only after loading finished and returned nothing. A filter with no matches needs its own message.
- Hide a section that does not apply. Show an empty-state CTA only when the user can add the missing data.

## After the cleanup

A screen with no tells can still look like every other unslopped screen. Keep the product's real brand, content, and one visual anchor. Do not replace one template with a quieter template.
