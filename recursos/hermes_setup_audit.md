# Auditoría Hermes v0.21.0 Setup

**Fecha**: 2026-10-05 00:19 CST
**Host**: Linux 7.2.7-arch1-1, i7-8665U, 31 GB RAM
**Status**: Post-install, setup wizard 75% completo

---

## 1. Instalación

| Aspecto | Estado | Detalles |
|--------|--------|----------|
| **Script installer** | ✅ OK | `curl -fsSL https://hermes-agent.nousresearch.com/install.sh \| bash` |
| **Prerequisites** | ✅ OK | git, curl disponibles |
| **uv downloader** | ✅ OK | uv 0.12.3 (x86_64-unknown-linux-gnu) |
| **Python bootstrap** | ✅ OK | venv + uv.lock hash-verified |
| **Dependencies** | ✅ OK | Instaladas sin errores |
| **PATH integration** | ✅ OK | ~/.local/bin → ~/.zprofile |
| **Command ready** | ✅ OK | `hermes` disponible en terminal |

---

## 2. Migración OpenClaw

### Summary
- **Fuente**: `/home/eldaniels/.openclaw` (data de sesiones previas)
- **Destino**: `/home/eldaniels/.hermes` (nueva estructura)
- **Resultado**: 52 items importados, 53 skipped (duplicados), 33 no encontrados

### Detalle Importado

**Config**:
- `model-config` → `~/.hermes/config.yaml` (Ollama provider, nomic-embed-text model)

**Skills (Shared)**: 50 items
- ab-testing, ad-creative, ads, ai-seo, analytics, aso, attribution
- browser-use, churn-prevention, co-marketing, cold-email, community-marketing
- competitor-profiling, competitors, content-strategy, copy-editing, copywriting
- cro, customer-research, directory-submissions, emails, events
- find-skills, free-tools, image, influencer-marketing, launch
- lead-magnets, marketing-council, marketing-ideas, marketing-loops, marketing-plan
- marketing-psychology, offers, onboarding, paywalls, popups
- pricing, product-marketing, programmatic-seo, prospecting, public-relations
- referrals, revops, sales-enablement, schema, seo-audit
- signup, site-architecture, sms, social, video
- DESCRIPTION.md (category metadata)

**Skills (Personal)**: 50 items (mismo set de shared)

**Providers**:
- Ollama custom provider configuration
- OLLAMA_API_KEY env var → ~/.hermes/.env

### Skipped (53 items)
- Ya existen en Hermes: duplicate skill entries
- Para forzar sobrescribir: `hermes claw migrate --overwrite`

### Not Found / Unchanged (33 items)
- `soul` — no OpenClaw SOUL.md encontrado
- `workspace-agents` — archivo fuente no encontrado
- `memory` — archivo fuente no encontrado
- `user-profile` — archivo fuente no encontrado
- `messaging-settings` — no hay configuración compatible encontrada
- `secret-settings`, `provider-keys`, `tts-config`, `command-allowlist`
- `skills` (directorio OpenClaw), `daily-memory`, `tts-assets`, `raw-config`
- `mcp-servers`, `plugins-config`, `cron-jobs`, `hooks-config`
- `gateway-config`, `session-config`, `deep-channels`, `browser-config`
- `tools-config`, `approvals-config`, `memory-backend`, `skills-config`
- `ui-identity`, `logging-config`

**Reporte completo**: `/home/eldaniels/.hermes/migration/openclaw/20261005T001549`

---

## 3. Setup Wizard — Progreso

| Sección | Estado | Resultado |
|---------|--------|-----------|
| **OpenClaw detection** | ✅ Done | 109 items listados, preview completado |
| **Migration approval** | ✅ Done | 52 items importados sin objeción |
| **Config location** | ✅ Shown | ~/.hermes/config.yaml, ~/.hermes/.env, ~/.hermes/ |
| **Recommended defaults** | ✅ Applied | Max iterations: 150, compression: 0.50 |
| **Inference provider** | ✅ Confirmed | Ollama (actual model: nomic-embed-text) |
| **Terminal backend** | ✅ Confirmed | Local (commands run on this machine) |
| **Messaging platforms** | 🟡 Started | Email, Matrix, ntfy options shown; ninguno configurado interactivamente |
| **Telegram setup** | ❌ Aborted | (1) Automatic QR selected → "setup failed" |

**Punto de fallo**: Telegram automatic QR scan (opción [1], default)
- Usuario confirmó con Enter
- No hay salida de error explícita — puede ser timeout, conexión QR fallida, o interrupción

---

## 4. Configuración Actual

### Archivos
- **Config principal**: `/home/eldaniels/.hermes/config.yaml`
- **Secrets env**: `/home/eldaniels/.hermes/.env` (OLLAMA_API_KEY + env vars migrados)
- **Install directory**: `/home/eldaniels/.hermes/hermes-agent`
- **Skills directory**: `~/.hermes/skills/openclaw-imports/` (50 shared + 50 personal)

### Modelo de Inference
- **Proveedor**: Ollama
- **Modelo actual**: `nomic-embed-text`
- **⚠️ Nota crítica**: `nomic-embed-text` es un modelo de **embedding** (text-embedding-3-small equivalent), NO un modelo LLM. No es adecuado para agente principal. Probablemente heredado de OpenClaw config erróneamente.

### Defaults Aplicados
- Max iterations: 150
- Compression threshold: 0.50
- Terminal backend: local

### No Configurado
- Telegram / otros canales de mensajería
- OpenCode Zen API key (solicitada pero cancelada)
- Modelos secundarios, MCP servers, plugins, hooks

---

## 5. Advertencias y Problemas Conocidos

### ⚠️ Config Mapping
OpenClaw → Hermes no 1:1:
- OpenClaw `tool_call_execution: auto` ≠ Hermes yolo mode
- Archivos `.md` de instrucciones (AGENTS.md, CLAUDE.md) de OpenClaw pueden ser incompatibles con Hermes philosophy

### 🔴 Modelo Incorrecto
**`nomic-embed-text` no es un LLM chat**. El agente no funcionará correctamente.

**Acciones necesarias**:
1. `hermes setup agent` o `hermes setup provider` para cambiar modelo
2. Opciones locales: granite4.1:3b (sin medir aún), mistral:7b, phi3, etc.
3. Opciones remoto: OpenAI, Claude Anthropic, etc. (requiere API key)

### 🟡 Telegram Setup Incompleto
No está documentada la razón exacta del fallo en QR scan.

**Diagnóstico posible**:
- Terminal sin soporte para QR (algunos terminales no renderizan bien)
- Timeout en conexión a Telegram API
- User canceló implícitamente

**Recuperación**: `hermes setup messaging telegram` (volver a intentar) o usar opción [2] (manual token)

---

## 6. Checklist Post-Install

- [ ] Cambiar modelo de `nomic-embed-text` a un LLM (granite4.1:3b, mistral, etc.)
- [ ] Verificar `hermes config show` — confirmar que inference provider es correcto
- [ ] Retomar `hermes setup messaging telegram` si se desea integración
- [ ] Probar agente: `hermes` (iniciar sesión interactiva)
- [ ] Revisar ~/.hermes/config.yaml manualmente por inconsistencias
- [ ] Documentar resultados en mi-criterio/proyectos/P2/ (Hermes deployment track)

---

## 7. Referencias

- **Instalador**: https://hermes-agent.nousresearch.com/install.sh
- **Documentación oficial**: https://hermes-agent.nousresearch.com/docs
- **Integrations guide**: https://hermes-agent.nousresearch.com/docs/integrations/providers
- **Config reference**: https://hermes-agent.nousresearch.com/docs/user-guide/configuration
- **Migration report** (OpenClaw): `/home/eldaniels/.hermes/migration/openclaw/20261005T001549`

