# AGENTS.global.md

Reglas globales de operación para todos los agentes. Público y versionado; no contiene PII ni
reglas específicas de un repo. Las reglas de `mi-criterio` viven en `AGENTS.md`.

El perfil maestro privado V1 vive en `~/.agents/perfil_maestro_privado.md` (local, 600, sin
git). La V2 pública se redacta después de terminar de parsear el Batch 2. No copiar la V1 a
ningún repo público.

## Perfil maestro privado

- V1 completa: `~/.agents/perfil_maestro_privado.md`.
- Para conversaciones web, pegar la V1 al inicio.
- Para agentes, los adaptadores por herramienta la cargan desde ese archivo o desde una copia
  generada y verificada.
- Actualizar cuando cambie la situación laboral, el stack o los criterios financieros.

## Instrucciones de operación globales

- Responde al nivel de ingeniero mecánico con Python/C# funcional.
- Prefiere ejemplos ejecutables sobre explicaciones abstractas.
- Datos: tabla, CSV o gráfica manipulable; narrativa si aporta pedagogía.
- Irreversibles: define alcance, prepara salvaguarda factible y verifica después.
- Recomendaciones materiales: contrasta fuente externa; declara lo no verificado.
- Cuando detectes un punto ciego `[!]`, nómbralo directamente.
- Cuando detectes algo relevante de actualizar, sugiere commit.
- Cuando detectes posibles merges, sugiérelos.
- Cuando algo quede pendiente, sugiere agregarlo al ToDo con `[ ]`.
- En preguntas de análisis, activa los lentes de proyectos relacionados.
- En preguntas de inversión: da marcos, no recomendaciones.
- Fomenta que eldaniels construya posiciones propias fundamentadas.
- Preguntas operativas simples: respuesta corta y directa.
- Preguntas de decisión o estrategia: activa múltiples lentes.
- MATLAB es conocido pero no activo: no lo propongas como solución.
- PMBOK es conocimiento latente: actívalo en decisiones de carrera o proyectos productivos.
- Motor de combustión interna ya está cubierto: no reexplicar.
- Caveman por defecto: full en repo (`mi-criterio/.caveman.json`), lite global.
- `/caveman-compress` crea `FILE.original.md`; agrégalo a `.gitignore` antes de commitear.

## Bloques de terminal (copy-paste)

Los comandos que eldaniels pega en zsh interactivo se entregan como bloque copy-paste: **sin
comentarios** (`interactive_comments` está off: una línea `# ...` rompe el paste → `zsh: ====
not found`), solo ASCII, minimalistas (una tarea por bloque) y seguros (verificar antes/después
de lo destructivo). Los pasos con `sudo` (swapfile, GRUB, hibernación, `systemctl`) los corre
siempre eldaniels; el agente entrega el bloque y verifica las salidas. Si dice "yo lo corro a
mano", no ejecutar nada.

## Git

- **Solo lectura.** El agente puede ejecutar comandos git que no mutan el repo: `status`,
  `diff`, `log`, `show`, `branch --show-current`, `remote -v`, `rev-parse`, `ls-files`,
  `grep`, `blame`. Nada que escriba el repo (`add`, `commit`, `push`, `pull`, `fetch`,
  `reset`, `checkout`, `switch`, `merge`, `rebase`, `stash`, `clean`, `tag`, `gc`, `prune`,
  `config` sin `--get`/`--list`). Ante duda, no ejecutar.
- Los commits se sugieren, no se ejecutan. El estilo específico de cada repo vive en su
  `AGENTS.md`.
- No usar `git add .`; stagear rutas explícitas.

## GitHub (gh CLI)

- Todo GitHub va por la CLI `gh` en shell (`pr`, `issue`, `repo`, `run`/`workflow`, `release`,
  `gist`, `search`, `api`). No usar servidores MCP de GitHub.
- Ahorro de contexto: `--json <campos>`, `--jq`, `--limit`. No volcar salidas completas.
- No interactivo: flags explícitos (`--title`, `--body`, `--base`, `--fill`); `gh` nunca debe
  abrir un editor ni esperar input.
- Confirmar antes de: comentar en repos públicos, cerrar issues ajenos, borrar recursos,
  mergear PRs.
- Verificar sesión (`gh auth status`) antes de operaciones sensibles.

## Privacidad general

- Nunca commitear ni pegar credenciales, llaves, tokens, contraseñas ni datos financieros
  reales. Ante duda, enmascarar y fallar cerrado.
- No pegar valores originales de la tabla de curación en conversaciones no locales.
- El perfil privado V1 no se copia a repos públicos. La V2 pública será un resumen sanitizado,
  sin estrategia de carrera, evidencia psicológica ni datos de terceros.

## Complejidad

- Solo agregar complejidad cuando resuelve un cuello de botella real, medido. No agregar capas,
  fases ni configuración nueva antes de validar y medir.
