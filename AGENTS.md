# AGENTS.md

Instructions for AI coding agents (GitHub Copilot, Codex, Cursor, Gemini CLI and others) working with this repository or using its skills.

## Using the skills
- Skills live in `skills/<name>/SKILL.md`. Read `SKILL.md` first, then only the `references/*.md` file the current task needs.
- Before editing a vlog, the project must have a `vlog.config.yaml` (template: `skills/travel-vlog-editor/assets/vlog.config.example.yaml`). If it is missing or still has `<PLACEHOLDER>` values, ask the user for them; never guess paths or names.
- Follow the Hard rules in `SKILL.md`: never cut mid-sentence, get approval for the beat sheet and before every render, never delete user files without permission.

## Contributing to this repo
- One folder per skill under `skills/`; folder name = `name` in frontmatter (lowercase, hyphens).
- Keep `SKILL.md` under 500 lines; move detail to `references/`.
- No personal data: names, drive letters, home folders, voice names and channel details must be `<PLACEHOLDERS>`.
- Run `python3 scripts/validate_skills.py` before opening a PR.
