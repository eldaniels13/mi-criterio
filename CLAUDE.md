# CLAUDE.md

Canonical global rules: `AGENTS.global.md` (loaded by `~/.claude/CLAUDE.md`).
Canonical repository rules: `AGENTS.md`. This file is the Claude Code mirror plus Claude
Code-specific notes. Edit `AGENTS.md` or `AGENTS.global.md`, not this file.

@AGENTS.md

## Claude Code specifics

- Usa el skill `/commit` antes de proponer un commit, si está disponible.
- Slash commands del proyecto: `/p1-cad`, `/p2-code`, `/p3-energy`, `/p6-future`,
  `/process-inbox`, `/handoff`, `/pre-push-check`.
- `~/.claude/CLAUDE.md` contiene el perfil privado, `AGENTS.global.md` y el trigger global de
  `graphify`; este archivo importa `AGENTS.md`.
- La configuración local de Claude Code (`~/.claude/settings.json`,
  `.claude/settings.local.json`) no se versiona.
