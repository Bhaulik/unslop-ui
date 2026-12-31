# Exceptions and judgment

Gokhan's note after the first video: none of these rules should be followed blindly. They exist for when an AI creates UI on autopilot and nobody checks whether it looks intentional.

## Keep a "violation" when it carries meaning

| Pattern | Keep when |
| --- | --- |
| Colored left border | Calendar categories, diff gutters, selected nav, blockquotes, a convention users already know |
| Badge | The row is an exception someone must notice (failed payment, overdue, blocked) |
| Extra sentence | Limits, costs, irreversible consequences, format requirements, legal text, real errors |
| Nested overlay | Menus, comboboxes, date pickers, tooltips inside a modal |
| Full-row click | The row leads nowhere; or the product needs text selection as the primary action |
| Skeleton | A refetch can keep current content; do not replace live data with bones |
| Toast | The result is out of sight, can be undone, or failed |
| Arrow or chevron | A row that opens a page, a pager, a link that leaves the site, or a house CTA chevron on an established brand |
| Grid background | A canvas, floor plan, chart, or product illustration where the grid is used |
| Motion on entry | It explains a change the person just caused |
| Beige, serif or default font | The brand chose it and uses it elsewhere |
| Numbered list | The order is real, or people refer to items by number |
| Cute or branded copy | Marketing pages with a chosen voice, including house AI words such as seamlessly or unlock. Product UI still prefers literal names |
| House gradient or palette | The brand already owns it, even when the palette is loud |
| Mock product UI or a customer screenshot | The chrome belongs to the pictured product, not the page you are reviewing |
| Catalog count or footnoted figure | "17,500 voices" or a named customer claim with a source |

## Do not "fix" these by moving the slop

- Removing a left border and adding a colored top border, status dot, or tinted icon.
- Removing badges and replacing them with a rainbow of text colors.
- Deleting helper text and stuffing the same sentence into a placeholder.
- Replacing purple with beige, or beige with whatever default comes next.
- Swapping `·` for `|`, or for an em dash.
- Removing a toast and saying nothing when the save fails.
- Dropping logo names without leaving an accessible name.
- Un-nesting a modal by opening a second full-screen overlay that behaves the same way.

## Product decisions vs decoration

Decoration can go without asking: extra restated sentences, unused glow, a badge on the default state, a "View" link on a row that should already be clickable.

Ask or list as a suggested cut: filters, metrics, images, columns, and actions. Those may be how someone does their job.

## Intention check

Before you finish, answer:

1. What did the person come here to do?
2. What is the one dominant element?
3. Which remaining color, badge, or sentence earns its place?
4. Would a shipped product in this category look like this?

If you cannot answer those, the screen is still on autopilot.
