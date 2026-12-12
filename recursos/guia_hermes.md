# Guía de estudio — Hermes Agent

> Breve, compacta, para empezar a usarlo. Estado verificado en fibonacci a 2026-12-12.

## 1 · Qué es

**Hermes Agent ☤** es un agente de IA de **Nous Research** (licencia MIT) con dos rasgos que lo
distinguen de un simple chat:

1. **Llama a herramientas** (lee/escribe archivos, corre comandos, navega, habla por gateway).
2. **Aprende en uso**: crea *skills* a partir de la experiencia, se auto-mejora y va armando un
   modelo cada vez más preciso de quién eres. Ese "loop" es su núcleo.

Corre local o en un VPS; no está atado a tu laptop.

## 2 · Tu instalación (fibonacci)

| Dato | Valor |
|---|---|
| Versión | v0.23.6+3462 (2026.9.24) |
| Instalado por | git, en `~/.hermes/` |
| Binario | `hermes` (en `~/.local/bin`) |
| Modelo por defecto | `opencode-go/claude-haiku-5-5` (proveedor `custom:opencode-console`) |
| Ollama | configurado en `127.0.0.1:11434` |
| Gateway | detenido · sin plataformas (Telegram quedó a medias) |
| Perfiles | `default`, `soberano-gratis` (`--no-skills`), `remoto-andamio` (`--clone`) |

**⚠️ Pendiente importante:** dentro de la sección de Ollama el `default_model` apunta a
`nomic-embed-text`, que es un modelo de *embeddings*, **no un LLM**. Hay que cambiarlo por un
modelo real (p. ej. un `granite`/`llama` local vía Ollama, o dejar el de OpenCode).

## 3 · Modelo mental (qué es cada pieza)

```
~/.hermes/
├── SOUL.md          ← personalidad / prompt de sistema del agente
├── memories/
│   ├── USER.md      ← quién eres (cómo adaptarse a ti)
│   └── MEMORY.md    ← qué recuerda (estado, decisiones)
├── config.yaml      ← configuración (modelo, proveedores, herramientas)
├── .env             ← secretos / API keys
├── skills/          ← habilidades creadas o importadas (el "aprendizaje")
├── .hermes_history  ← historial
├── hooks/ · cron/   ← ganchos de shell y tareas programadas
└── hermes-agent/ tools/ node/ bin/ cache/   ← código y cachés (regenerables)
```

**Regla de oro para respaldar:** solo lo de la primera mitad (SOUL, memories, config, `.env`,
history, hooks, cron) es **irreemplazable**. Lo de la última línea se reinstala solo.

## 4 · Comandos esenciales

| Comando | Para qué |
|---|---|
| `hermes` o `hermes chat` | chatear |
| `hermes model` | cambiar modelo/proveedor (interactivo) |
| `hermes status` / `hermes status --full` | estado de todo |
| `hermes doctor` | diagnóstico de config y dependencias |
| `hermes config` | ver/editar configuración |
| `hermes skills` | buscar, instalar, gestionar skills |
| `hermes journey` | línea de tiempo de skills + memorias aprendidas |
| `hermes memory` | configurar proveedor de memoria externa |
| `hermes gateway` | gateway de mensajería (Telegram, WhatsApp, Slack…) |
| `hermes backup` / `hermes import` | backup/restore del home de Hermes (¡ya tiene uno propio!) |
| `hermes pause` / `hermes resume` | freno de emergencia (pausa cron/gateway) |
| `hermes setup` | wizard interactivo |
| `hermes --help` | lista completa de subcomandos |

## 5 · Qué arreglar primero

1. `hermes model` → elegir un **LLM real** (local Ollama o el de OpenCode). No dejar
   `nomic-embed-text`.
2. `hermes doctor` para validar que todo arranca.
3. Terminar el `setup` si quieres una vía de entrada (Telegram/WhatsApp/Slack).

## 6 · Ruta de estudio (3 sesiones)

1. **Arrancar y explorar.** Corre `hermes`, luego `hermes status --full` y `hermes doctor`.
   Cambia el modelo con `hermes model`. Meta: una sesión de chat funcionando.
2. **Memorias y alma.** Lee `SOUL.md` y `memories/*.md` antes y después de chatear; observa
   cómo el agente los actualiza (ese es el loop de aprendizaje). Mira `hermes journey`.
3. **Skills y gateway.** `hermes skills --help` → instala o crea una skill; configura un
   gateway (`hermes gateway`). Meta: una automatización propia corriendo.

## 7 · Referencias

- Docs: https://hermes-agent.nousresearch.com/docs/
- Repo: https://github.com/NousResearch/hermes-agent
- Comunidad: https://discord.gg/NousResearch
