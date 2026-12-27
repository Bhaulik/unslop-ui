# Extra tells

Apply these after the 10 core rules. They come from the same family of critiques: Grant Evans's `deslop-ui` notes, Gokhan's part 2 (purple gradients, emoji icons, fake live dots, made-up numbers), and common leftover habits after a first cleanup.

## Copy

- AI writes like an ad campaign, like the reader already has context, or like it is being funny on purpose. Rewrite to literal product language.
- Buttons name the exact action. The toast uses the same verb ("Create booking" → "Booking created").
- One term per concept on every surface. Do not leak enum names, route paths, or internal jargon.
- Put secondary explanation in a tooltip, not a sublabel.
- Do not invent metrics, testimonials, logos, or urgency.

## Surfaces

- Purple-to-blue gradients, gradient text, colored glows, glass cards with a white inner highlight.
- Emoji as nav or status icons.
- Sparkle icons for anything "AI".
- Pulsing dots that do not mean a live connection.
- Nested cards (a card inside a card inside a card).
- Decorative icons above every heading.
- One-off spacing values that break a 4px rhythm.

## Layout and behavior

- Proximity: related items sit close; larger gaps separate groups.
- Put each control next to the thing it changes.
- One dominant element per view.
- Align sibling controls to the same size.
- Show a summary first and cap long lists with "Show more".
- Empty states appear only after loading finished and returned nothing. A filter with no matches needs its own message.
- Hide a section that does not apply. Show an empty-state CTA only when the user can add the missing data.

## After the cleanup

A screen with no tells can still look like every other unslopped screen. Keep the product's real brand, content, and one visual anchor. Do not replace one template with a quieter template.
