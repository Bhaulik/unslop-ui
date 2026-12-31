# Claude

This repo ships three skills for cleaning up work that looks AI-generated. Read the one that fits and follow it:

- Websites and web apps: `skills/unslop-web/SKILL.md`
- Phone screens and apps: `skills/unslop-mobile/SKILL.md`
- Video edits and motion graphics: `skills/unslop-video/SKILL.md`

Install with `./install.sh --claude`.

## Working on this repo

- `skills/unslop-web` and `skills/unslop-mobile` are generated. Edit `skills/unslop-ui/SKILL.md`, `rules/` or `scripts/build_skills.py`, then run `python3 scripts/build_skills.py`.
- `skills/unslop-video` is written by hand.
- Phone example screens are in `examples/mobile`, web ones in `examples`. Each file shows both states with `?state=before` and `?state=after`.
