# Extending this skill

Add rules without rewriting the core 10.

## Where extra rules live

1. **This skill:** `skills/unslop-ui/references/extras.md` for shared extra tells.
2. **This repo:** `extensions/*.md` for personal or team rules. The agent reads every markdown file in that folder after the core rules.
3. **A consuming project:** `.unslop-ui/rules.md` or `unslop-ui.rules.md` at the project root. Project rules win when they conflict with extras. The project's own design system wins over both.

## How to write an extra rule

Use the same shape as the core rules:

```markdown
### Short name
**Tell:** What you see.
**Fix:** What to do.
**Keep:** When the pattern is legitimate.
```

Keep each rule testable. "Make it nicer" is not a rule. "No emoji in nav labels" is a rule.

## Suggested extra packs

- `extensions/part-2.md` — purple gradients, emoji icons, fake live dots, made-up numbers
- `extensions/copy.md` — stricter product-copy rules
- `extensions/density.md` — rules for pro tools that should stay dense

Copy `extensions/example.md` and edit it. Do not delete the core `SKILL.md` to add a preference.

## Scanner

`skills/unslop-ui/scripts/scan.py` flags code-level tells (left borders, emoji, gradient text, sparkle icons). It cannot judge layout, copy tone, or whether a badge is an exception. Use it as a lead, then look at the rendered screen.
