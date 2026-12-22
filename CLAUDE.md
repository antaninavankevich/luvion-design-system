# Luvion design system

Follow @AGENTS.md. It holds the rules for designing and building with Luvion.

For new app screens use the skill in `.claude/skills/luvion-design/SKILL.md`.
After changing tokens in Figma, re-export to `tokens/figma-export.json` and run `python scripts/build_tokens.py`.
After changing components in Figma, run `node scripts/export_components.mjs` (needs the Figma Bridge plugin) and `python scripts/build_ai.py`.
