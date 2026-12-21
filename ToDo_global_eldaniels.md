━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  TODO GLOBAL UNIFICADO — eldaniels · 2026-03-27
  Fuentes: perfil_maestro · session_diff 2026-03-20 ·
           cierre_sesion_fibonacci · memorias de sesiones P2
  Actualizado: 2026-12-19 — Batch 2 replanteado con mediciones: 637 parseables = ~687k tok
            (2.75 MB); carril A = 81 convs densas (62 % del contenido) = 26 episodios
            independientes (gap>7d). Umbral v1 aprobado (episodio como unidad; Wilson 95 %;
            PATRÓN k≥3, ROBUSTO k≥5; k se recalcula al crecer N). Metodología:
            proyectos/P2/metodologia_corpus_ia.md. Herramienta: amoxtli (solo unificación de
            lo construido, nada nuevo hasta que el uso lo pida). ChatGPT: export nuevo
            localizado = 409 convs, 55 incrementales verificadas por ID. Correcciones medidas:
            ia-files ya commiteado (a8acbe9), vault 700, 66 .wav de ChatGPT (no 16 de Gemini),
            whisper-cli ya instalado, google_modo_ia 29. PUSH CERRADO: origin/main = 006bd88
            y PDF del CV da 404 → sección §PUSH y nota DIVERGENCIA de AGENTS.md retiradas.
            (previo 2026-12-14 — cierre de privacidad: CVs purgados del historial (186→184
            commits, tercera reescritura), gate blindado (fail-closed con corpus vacío;
            escanea json/yaml/.gitignore; tolera claves entrecomilladas), decisión
            PII-terceros: validar contra ia-files/mapa.md, sin lista propia en el gate)
            (previo 2026-12-13 — refresh canónico: mantenimiento físico cerrado M12, YazSaraí
            recategorizado, TME ingreso estable/crédito #1, Claude Code desinstalación revertida,
            Handy verificado MIT offline, Capa B imagen restaurable abierta, sesión de voz P6
            pendiente, protocolo F1–F4 corregido en §8.5, _index reconciliado, perfil V1 TME)
            (previo 2026-12-12 — consolidación tenochtitlan: backup fibonacci verificado
            26 905 archivos, PII de tercero purgada del historial 190→180)
           (previo 2026-12-06 — cierre de sesión fibonacci: cuelgue duro #6
           documentado, gate de push despejado (falsos positivos), señuelo
           del perímetro borrado)
           (previo 2026-11-25 — cuelgue duro 25-11-26 diagnosticado; plan mínimo
           a evaluar (ver "CUELGUE DURO DE PLATAFORMA — fibonacci")
           (previo 2026-11-22 — Batch 2: gate por conversación (fail-closed) +
           637 parseables · 11 cuarentena · 130 excluidas dominio, ver sección abajo)
           (previo 2026-10-11 — cola #2 cerrada; #3 replanteado: swapfile descartado
           por contigüidad medida, blocker logind, hallazgo S3 deep, plan mínimo)
           (previo 2026-10-10 — backup-FAM-32: intento final ejecutado, en espera de FAM-32)
           (previo 2026-10-04 — cola multi-sesión + limpieza sesiones vacías Claude Code)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


  PUSH A GITHUB — CERRADO (19-12-26)
  ─────────────────────────────────────────────────────────────────
  `git push --force-with-lease origin main` ejecutado 14-12-26 19:20 (b92fced → 006bd88).
  Verificado: `git ls-remote origin main` = `git rev-parse main` = 006bd88.
  PDF del CV en raw.githubusercontent.com → 404 (re-verificado 19-12-26).
  Nota DIVERGENCIA de AGENTS.md borrada. Objetos sueltos de GitHub pueden seguir accesibles
  por SHA hasta el GC; sin forks, riesgo bajo. Si se quiere borrado garantizado → soporte.


  COLA MULTI-SESIÓN (04-10-26) — orden sugerido
  ─────────────────────────────────────────────────────────────────
  [~]  1. Recuperación backup-FAM-32 — cerrada en lo local (12-dic); espera verificación externa de FAM-32 (detalle abajo)
  [x]  2. Liberar espacio en fibonacci — HECHO 10/11-10-26: /home 85 → 38 %; cachés,
        ISO y restos Copilot fuera; uv 10 G se conserva (lock de claude-mem). Su fin
        original (habilitar swapfile) quedó sin objeto — swapfile descartado (ver #3)
  [ ]  3. Cerrar endurecimiento de energía de fibonacci (otra sesión · ver
        "ENERGÍA / ENCENDIDO — fibonacci": tapa suspend→hibernate, BIOS, etc.)
        → REPLANTEADO 11-10-26 · handoff inbox/11-10-26_handoff_energia-fibonacci.md
          (swapfile MUERTO por contigüidad medida en ambos FS; blocker logind
          ProtectHome; hallazgo S3 deep; plan mínimo: test S3 + hibernate al
          lv_swap 4 G ANTES de decidir shrink)
  [~]  4. Limpieza de sesiones vacías en Claude Code
        → script+doc listos; falta correr --ejecutar (ver sección "LIMPIEZA
          SESIONES VACÍAS — CLAUDE CODE")
  [ ]  5. Retomar modelos locales soberanos (otra sesión · ver "SOBERANÍA
        IA LOCAL — SEGUIMIENTO": OLLAMA_MODELS, granite4.1:8b, etc.)


  RECUPERACIÓN backup-FAM-32 — INTENTO FINAL EJECUTADO (10-10-26)
  ─────────────────────────────────────────────────────────────────
  Escaneos completados:
  · /home (vg0-lv_home): reanudado desde offset 191,119,288 y corrido hasta el
    final de la pasada (log llegó al sector 886,398,975; Elapsed 4h34m).
    Salida: tenochtitlan …/backup-FAM-32_trabajo/home-final (441,060 archivos; un
    "podador" deja solo docs + zip + txt≤1MB y borra el resto).
  · Kingston DataTraveler (/dev/sdb): 20,827 archivos → ningún documento de
    FAM-32 (corpus de tercero). DESCATALOGADA.
  · Cruce estricto (dedupe por sha256/md5 + fragmento de nombre + contenido):
    6 documentos de FAM-32 CONFIRMADOS + 1 posible (van en el ZIP).

  ENTREGABLE
  · tenochtitlan/backupFRIDA/backupFRIDA_recup.zip (movido 12-dic)
    (la copia aux de /var/tmp/recup-meta/ ya no existe: tmp purgado; el ZIP
    verificado vive en tenochtitlan/backupFRIDA/)
  · 47 entradas · 8.19 MB · sha256
    91c857da79c9721467fb0d8bb4655962fa4980fc5136ebf658ecb1827c5592bb
  · Nombres byte-exactos (acentos NFC) del listado de FAM-32.
  · Nuevos confirmados: Hoja membretada Oficio…Formal Azul (Author FAM-32),
    LAS ÁREAS FUNCIONALES DE LAS EMPRESAS, PASEADORA DE PERROS,
    English proyecto .pdf, LOS SOFISTAS.pdf, PRESENTACIÓN DE LA MATERIA DE
    HISTORIA DE ESPAÑA..pdf; posible: Proyecto final.pdf (_POR_CONFIRMAR).

  HERRAMIENTAS AUXILIARES → tenochtitlan/backupFRIDA/scripts/ y .../checkpoint/
    scripts: offload_usb.sh · pausar.sh · reanudar.sh · script_frida*.sh
    checkpoint: photorec.log · photorec.ses · README_pausa.txt
    (los .py/.tsv/log de /var/tmp/recup-meta/ se perdieron al purgar tmp)

  PENDIENTES DE LA RECUPERACIÓN:
  [ ] Verificación de FAM-32: cuando envíe su listado v4, confirmar los 6 fills
      por md5/sha256 y re-cruzar lo que siga faltando (residuo de 7 630 docs
      conservado en backupFRIDA/residual/ como red de seguridad).
  [x] 12-dic: raw PhotoRec (21 GB) borrado; tenochtitlan limpio (solo
      backupFRIDA/, backupGABY/, scripts_rojita/ y backup_critico.vc).
  [x] 12-dic: espacio liberado (68 GB GABY local + 21 GB raw + 9.1 MB FRIDA).


  CARRERA / TRACK ENERGÍA NACIONAL (May 2026 — voz ChatGPT · actualizado 13-12-26)
  ─────────────────────────────────────────────────────────────────
  Contexto 13-12-26: relación laboral actual con TME = ingreso relativamente estable
  que cubre prioridad #1 (crédito educativo). Empleo en energía sigue siendo objetivo
  de mediano plazo. Ejecución gated por sesión de voz P6 (clarificación de rumbo):
  batería de preguntas críticas → captura → destilación. Formato: ChatGPT modo voz
  con fallback chat para precisar (patrón 25-11).
  [ ] Activar alertas: CFE vacantes, SENER SPC, CENACE, LinkedIn "energía MX"
  [ ] Investigar Fundación Carolina (deadlines, requisitos UPM)
  [ ] Investigar Beca Iberdrola y Santander (energía/sostenibilidad)
  [ ] Curso corto BESS / smart grids (Coursera o equivalente)
  [ ] Mejorar inglés técnico energético (vocabulario redes, BESS, FERC)
  [ ] Mapear hiring managers Siemens Energy MX / Enel MX en LinkedIn
  [ ] Investigar UNAM IER (Temixco) — convocatoria, requisitos
  [ ] Networking ANES (Asociación Nacional de Energía Solar)


  RANDOM / por organizar
  ─────────────────────────────────────────────────────────────────
  [ ] hacer diagrama de red de conexion de PD (FWs, APs, ISP, etc)
  [~] expandir roles desempeñados — EncoreTools v1.0 ✅, 4 skeletons creados, pendiente voice extraction (TDI > MoldTech > PEP > Automotive)
       (nota 13-12-26: TME ahora es empleo actual — actualizar PerfilCVs_Descripciones)
  [ ] enriquecer experiencias y roles con recursos visuales
  [x] crear arquitectura de /proyectos/P6/cv
  [ ] Investigar Handy (cjpais/Handy, MIT, 42.4k stars, activo) — STT 100 % offline
      (Whisper small/medium/turbo/large + Parakeet V3 CPU), VAD Silero, push-to-talk/
      toggle, pegado directo en cualquier campo. Candidato para el "modo voz propio".
      Caveats fibonacci: Parakeet V3 es EN -> dictado ES requiere Whisper multilingue;
      en CPU-only medir small/medium (turbo/large lentos). Arch/COSMIC/Wayland: deps
      gtk-layer-shell, wtype/dotool, atajos via compositor, overlay off por defecto,
      releases minisign (no gpg), AppImage fuerza X11 (HANDY_GDK_BACKEND=wayland).
      Sinergia con whisper-cpp (Batch 2 E); NO cubre TTS (componente aparte).
      Verificado 13-12-26 contra fuente primaria (README + release notes).
  [ ] Encontrar herramienta browser automation compatible con Firefox
      (browser-use es CDP-only → no conecta con Firefox; ya instalado y
      con skill registrada, inutilizable sin Chromium. Evaluar
      Playwright/BiDi, Selenium, o aceptar Chromium solo para
      automatización. Ver hallazgos: proyectos/P2/browser_use_firefox_findings.md)
  [ ] REFERENCE — "Jev": gatekeeper de modelo barato para acciones riesgosas
      (10-10-26, visto en video/guía de redes; Jev NO existe en el setup:
      0 hits en ~/.claude, settings, agents, skills, plugins)
      · Idea: modelo barato y rápido (Haiku 5.5 Flash V4.1 y más por
        investigar) NO escribe código ni decide diseño; solo clasifica
        riesgo/complejidad y decide seguir/frenar/reintentar.
        [22-11-26: "Haiku 5.5 Flash V4.1" no existe — son dos modelos
        mezclados. Catálogo real y precios: recursos/opencode_setup_reference.md
        §7.2. Candidato natural: el mismo modelo que use `/aux` → un solo
        Flash, dos usos.]
      · Filtro previo: todo comando que borre, sobrescriba o modifique fuera del
        proyecto pasa por el gatekeeper; riesgo > 0.5 → parar y pedir
        confirmación humana; bajo riesgo → continuar sin preguntar.
      · Pendiente decidir: (a) solo referencia, (b) hook PreToolUse que llame al
        modelo barato (enforcement real del harness, preferido), (c) subagente
        en .claude/agents/. NO pegar el snippet en CLAUDE.md tal cual (apunta a
        una herramienta inexistente). Solapa con memorias de confirmación
        (git, sensitive info, AUR).


  BATCH 2 Y CONSOLIDACIÓN DE CONOCIMIENTO IA (10-10-26 → 22-11-26)  [P2 × P6 × P8]
  ─────────────────────────────────────────────────────────────────
  OBJETIVO: actualizar mi-criterio (perfil, proyectos, patrones) con la evidencia de los
  exports de IA web, sincronizar las herramientas multi-agente y documentar la
  infraestructura para la futura IA local agéntica de fibonacci.
  Pipeline FUERA del repo: ~/Codes/ia-files/ (git local sin remoto). No publicar.
  Alcance: exports web (Claude, DeepSeek, Gemini/Google, ChatGPT) + history.jsonl de
  Claude Code. Crudos y llave de reidentificación nunca salen de ia-files.
  DECISIONES (no reabrir): gate por conversación fail-closed (no pendientes==0 global);
  IA externa preparar_lote.md = solo texto (nunca exports crudos); V1 privada primero,
  V2 pública al final tras síntesis.

  ── A · PIPELINE DE SANITIZACIÓN Y EXTRACCIÓN ──
  [x] cleanupPeriodDays = 36500 en ~/.claude/settings.json
  [x] v1 (normalizar.py) descartada: perdía thinking/herramientas/adjuntos/ramas/tiempos
      y sobre-redactaba (timestamps epoch-ms como "tarjetas")
  [x] sanitizar.py v2: 778 convs + 16 documentos; auditoría no-pérdida exit 0 en 6 fuentes;
      probar.py TODO OK; determinista
  [x] Re-piloto v2: 3 convs, 39/39 ítems YAML válidos (msg + ts)
  [x] dominio(): forzado laboral por ruta acotado a Documents/Chamba/TME_GA (+ alias TME
      Glass Americas), no a todo Documents/Chamba/ → mi-rumbo no se clasifica laboral
  [x] FASE A · mapa.md curado (variantes nombre, danyb/eldaniels13, TME/Glass, vocabulario
      laboral) → 778 convs, sin_ts=0, desconocidos=0, faltantes {}, nombre/CP 0 en salida
  [x] sanitizar.py v3.4 (22-11-26): --offset/--limit → ventanas deterministas b2/ventanas/
      NNNN-NNNN/; candidatos_por_conv; salidas conversaciones.jsonl + para_parse.jsonl +
      manifiesto.json (+ cuarentena.jsonl)
  [x] ver.py --parse: fail-closed, solo abre IDs en para_parse.jsonl
  [x] probar.py: test_gate_por_conversacion (canario sintético)
  [x] Gate por conversación: parseable = dominio personal + sin candidatos pendientes +
      estructura válida
  [x] Corrida completa: 778 convs → 633 parseables + 15 cuarentena + 130 excluidas
  [x] Extracción de prueba claude_e3522550 (INCOMPLETA ~15/183 msgs; solo valida flujo)
  [ ] FASE B · umbral dominio mixto/laboral (actual 648 personal · 65 mixto · 65 laboral;
      provisional laboral≥10 · mixto≥3)
  [ ] DECIDIR: `Daniel` suelto como PROPIO (79 sustituciones) redacta homónimos; quitar
      si se prefiere conservar. `eldaniels` queda CONSERVAR (seudónimo público)
  [ ] Hueco de datos: 3 convs vacías de claude.ai perdidas + 19 con cuerpo vacío + model
      vacío (opcional: solicitud ARCO a Anthropic)

  ── B · ESTADO Y CURACIÓN ──
  · 637 parseables: claude_code_history 295 · deepseek 145 · claude 86 · gemini 82 ·
    google_modo_ia 29 (promedio ~5.7 msgs/conv)
  · 11 cuarentena: 5 SECRETO (enmascarados) + 6 PER (nombres)
  · 130 excluidas por dominio: 65 mixto + 65 laboral
  · 72 candidatos únicos pendientes (tabla: `python3 sanitizar.py b2`)
  [x] 22-11-26: exclusiones.md += 4 RUIDO (falsos positivos PER) → re-corrido:
      633→637 parseables, 15→11 cuarentena, 76→72 pendientes; manifiesto consistente
      (términos concretos solo en ia-files/exclusiones.md, no en este repo)
  [ ] Curar resto de 72 candidatos — requiere contexto de fragmento (mejora abajo).
      SECRETOS enmascarados (liberables sin tocar mapa); nombres por confirmar
      (detalle en ia-files, local; no replicar aquí)
  [ ] Mejora sanitizar.py: fragmento ~60-80 chars por candidato en tabla_pendientes()
      → DIFERIDA a la sesión de unificación de CLI (G)

  ── C · BATCH 2b — CHATGPT (incremental) ──
  [ ] Export ChatGPT NUEVO localizado 19-12-26 en:
      ~/Codes/ia-files/ChatGPT/OpenAI-export/User Online Activity/Conversations__…-chatgpt-0001/
      (nombre completo del directorio en ia-files; contiene hash de cuenta, no se replica aquí)
      · 409 convs · 55 incrementales verificadas por ID sobre el paquete previo
        (354 ids + 2 entradas sin id) · 0 convs solo-en-previo
      · 5 shards (100×4 + 9) · medición estructural, sin leer contenido
      · RAÍZ del lector = ese directorio: el glob del lector `chatgpt` NO es recursivo;
        apuntar a `OpenAI-export/` da cero candidatos
      · Usar el export nuevo como fuente única; NO fusionar con el paquete previo
      · NO registrado todavía. Se procesa DESPUÉS del carril A de b2, no en paralelo
  [ ] Flujo b2b: ia-web (preparar_lote.md, planificador estructural solo texto) para
      preparar el export crudo → registrar b2b/entradas.txt → probar.py → sanitizar.py
      por ventanas → curar mapa.md/exclusiones.md → sesión de integración a mi-criterio
  [ ] Deduplicar contra paquete previo (solo extraer incrementales)

  ── D · SEPARACIÓN mi-rumbo / mi-criterio ──
  [ ] Separación mi-rumbo (repo privado ~/Documents/Chamba/mi-rumbo/, sin remoto) vs
      mi-criterio público; purga historial P6 (filter-repo); categoría RUMBO en
      auditar_pre_push.sh. Primero analizar batch nuevo, luego separar. Archivos "revisar"
      (P6_ayuda_futuro, PerfilCVs_Descripciones, inbox/02-05 cv-siemens, 27-04 k2,
      23-04 session-compact, 10-10 handoff claude-ai-web, recursos/claude-commands/
      apply+calibrate) → revisión pendiente
  [ ] DECIDIR: convs con contenido laboral (TME/comisiones/clientes) → excluir del análisis
  [ ] Corregir en inbox/10-10-26_handoff_claude-ai-web.md la regla "[confirmado] público
      no expone búsqueda de empleo" (BRIDGE_SYNC.md no existe: fantasma)

  ── E · INFRAESTRUCTURA Y SEGURIDAD DEL PIPELINE ──
  [x] Vault recuperado ia-files/claude-code-vault/ (280 .jsonl, sha256 OK; 44 sesiones
      reales de mi-criterio, resto observer de claude-mem)
  [x] 22-11-26: .gitignore de ia-files cubre b2/ventanas/; ventana de prueba 0000-0004
      eliminada
  [ ] Transcribir 66 .wav de ChatGPT (ChatGPT/<2 convs>/audio/) a transcripciones/ con
      `whisper-cli` (whisper-cpp 1.9.5-2 YA INSTALADO) + modelo multilingüe ES/EN.
      (corregido 19-12-26: antes "whisper-cpp → 16 .wav de Gemini" — doble error:
      son 66 y están en ChatGPT; el binario ya existe)
  [x] git init de ia-files — ya era repo git local (≥10 commits, verificado 19-12-26).
      Pendiente solo: copia de mapa.md y crudos al vault
  [x] chmod 700 ia-files/claude-code-vault — verificado 700 el 19-12-26
  [x] ⚠ COMMIT en ia-files — YA COMMITEADO (a8acbe9; `git status` limpio 19-12-26):
      sanitizar.py v3.4, ver.py --parse, probar.py, mapa.md, exclusiones.md, .gitignore,
      b2/manifiesto.json, extracción de prueba
  [x]  CERRADO 14-12-26 sin categoría nueva: los términos PII viven en
      ia-files/mapa.md (convención de este repo: no replicar aquí). Medido contra
      mapa.md: 0 nombres completos de familia en el árbol; rutas /home/: solo
      eldaniels (36), swapfile (11), opencode (2) — ningún usuario de tercero.
      El gate se endureció por otro lado (ver commit ada4382): fail-closed con
      corpus vacío (antes "PASS vacio" con exit 0), escanea json/yaml/.gitignore
      y tolera claves entrecomilladas; probado con 5 casos señuelo en /tmp.
      La validación PII-terceros pre-push queda como comando manual contra
      mapa.md, no como feature permanente del gate.
  [x] 22-11-26: sanitizado nombre de tercero -> FAM-32 en ToDo global y en
      inbox/backup-FAM-32_lista_estrella-roja.md (renombrado); mapa.md ya tiene la fila
  [x] 12-dic: PII de tercero purgada del repo y del historial —
      `git filter-repo --invert-paths` sobre las dos listas (backup-FAM-32 y
      backupFRIDA); 190→180 commits; sin rastro de la ruta home ni del usuario del
      tercero en el historial (`git log -S`, vacío). El próximo push requiere
      `git push --force-with-lease origin main` (tras `git fetch`).

  ── F · SINCRONIZACIÓN DE HERRAMIENTAS MULTI-AGENTE ──
  Contexto: Claude Code, OpenCode, Hermes y claude-mem comparten contexto curado desde
  mi-criterio (adaptadores generados: ~/.claude/CLAUDE.md, ~/.config/opencode/AGENTS.md,
  Hermes nativo). Sin duplicar fuentes de verdad ni filtrar información sensible.
  [x] Adaptadores generados desde AGENTS.md + AGENTS.global.md + perfil V1 privado
      (.claude/scripts/generar_contexto.py; --check verifica presupuesto y sincronía)
  [x] 22-11-26: AGENTS.md actualizado (gate por conversación) + adaptadores regenerados
  [ ] Decidir integración Hermes con AGENTS.global.md (SOUL.md + memories/USER.md +
      memories/MEMORY.md nativos; no sobrescribir para no romper su ciclo de aprendizaje)
  [~] Hermes: guía de estudio creada (recursos/guia_hermes.md, 13-12-26). Pendiente:
      - `hermes model` → LLM real (modelo activo ya es opencode-go/claude-haiku-5-5;
        falta corregir `default_model` del provider Ollama = nomic-embed-text, embeddings).
      - `hermes doctor` + ruta de estudio de 3 sesiones.
      - Decisión: git = verdad, Hermes = caché regenerable.
  [ ] Documentar el flujo de sincronización cuando cambie la fuente o el presupuesto

  ── G · INFRAESTRUCTURA PARA IA LOCAL AGÉNTICA (fibonacci) ──
  [ ] amoxtli — unificar CLI de Python (ia-files). Nombre aprobado 19-12-26 (náhuatl: códice).
      ALCANCE v0 = SOLO unificar lo ya construido: sanitizar.py, ver.py, probar.py,
      preparar_lote.md, extraer.md. Un solo punto de entrada con -h/--help en tres partes
      (uso por comando con sintaxis+opciones+ejemplos, descripción general, banner ASCII);
      decidir menú interactivo vs programa de terminal. Objetivo: soberanía de sanitización
      de archivos privados, conversaciones y exports crudos.
      NADA NUEVO (índice FTS5, lotear, extraer, promover) hasta que el feedback de uso diga
      qué falta. Dirección confirmada para búsqueda local: SQLite FTS5, cero dependencias,
      cero telemetría — se implementa solo si el uso la requiere.
      INCLUIR: mejora de contexto de candidatos (fragmento) diferida en B.
  [ ] Evaluar modelos locales con tool-calling real (qwen2.5-coder:1.5b falló: declara
      capability pero no emite tool_calls; ver HANDOFF_LLM_agentico_local.md §11)
  [ ] Detalle y fuentes: proyectos/P2/HANDOFF_LLM_agentico_local.md §12 y sección
      "SOBERANÍA IA LOCAL — SEGUIMIENTO" abajo

  ── H · PLAN DE PARSEO — CARRIL A (replanteado 19-12-26 con mediciones) ──
  [x] REFUTADO por medición: "subagentes de 5 convs, uno por proveedor" → ~128 subagentes,
      ~71 de ellos procesando <100 tok de contenido. Sustituido por carriles por densidad.
  [x] Medición del corpus (19-12-26): A = 81 convs ≥2k tok y ≥4 msgs (427k tok, 62 %) ·
      B = 199 convs ≥400 tok (233k, 34 %) · C = 357 convs <400 tok (25k, 3.6 %) ·
      D = claude_code_history reclasificado como corpus de prompts (295; 147 tok/conv;
      273/295 mínimas; sin turnos de modelo → análisis agregado, no extracción semántica)
  [x] Umbral v1 APROBADO: unidad de independencia = episodio (gap>7d; A tiene 26, no 81);
      PATRÓN = k≥3 episodios (LB Wilson 95 % >4 %) · ROBUSTO = k≥5 (>8 %) · ≥2 meses ·
      ≥2 proveedores ENTRE episodios (solo 7/26 episodios son multi-proveedor) ·
      contraevidencia obligatoria · IC siempre reportado · k se recalcula al crecer N ·
      puntos ciegos = confirmatorios DIRECCIONALES (tasa por episodio, no confirmación)
  [x] Piloto comparativo EJECUTADO 19-12-26 (episodio E25, 7 convs, 34 937 tok):
      haiku 167/167 citas exactas (100 %), 76/91 secciones, 245 s, $0.0578 ·
      luna 84/84 (100 %), 58/91, 66 s, $0.0166. 0 timestamps inventados en ambos.
      DECISIÓN aprobada: carril A = opencode-go/claude-haiku-5-5 (recall 167 vs 84 ítems;
      ítems/$ ganaba luna pero con la mitad de evidencia). Proyección ~$0.70 todo A.
      Línea base previa medida: 2 YAML válidos, 1 inválido, 1 fuera del gate
  [x] Extracción carril A COMPLETA 19-12-26: 15 lotes, 81/81 convs, 1 459 ítems con
      1 459/1 459 citas válidas (100 %), 0 errores de esquema, 0 ts inventados, 0 sanitizados.
      $0.576 y ~45 min reales. Métricas: ia-files/b2/metricas_carril_A.json.
      Limitaciones declaradas en metodología §5.4 (truncado --max 1500, msgs no visibles,
      claude_code solo prompts, cabecera sin modelo). lote_13 = extracciones/piloto_haiku
  [x] Síntesis R3 COMPLETA 19-12-26: Qwen en dos pases sobre 1 459 ítems/26 episodios;
      21 candidatos, codificación direccional 4×26, 100 % citas R3→R2 y 6 elegibles mecánicos
      para P4. $0.17275 y 944.2 s. Estadística en sintesis.py + auditoría humana; una sola
      pasada autónoma descartada. Ningún hallazgo personal integrado al repo público.
      Evidencia y recomendación P3: ia-files/b2/sintesis/sintesis_R3.md y handoff_P4.md
  [x] P3 APROBADA 20-12-26 y P4 carril A integrado: conclusiones sanitizadas en metodología §5.6;
      reglas operativas globales actualizadas; continuidad/reuso con cobertura documental existente.
      La eficacia del mecanismo entre IAs web queda como pendiente independiente en MEMORIA E
      INTEGRACIÓN IA. C10 diferido a B. Evidencia: ia-files/b2/sintesis/p4_propuesta.md
  [x] Jerarquía P1–P8 revisada en P4: sin crear perfil/ ni rediseñar carpetas; los cuatro bloques
      tienen hogar o cobertura canónica existente. V2 pública sigue al final del batch
  [ ] Carril B se diseña con los datos de A. NO crear versión recortada de extraer.md
      (duplicación prematura, decidido 19-12-26)
  Reglas completas y dimensionado: proyectos/P2/metodologia_corpus_ia.md


  SPOTIFY → SOBERANÍA DE DATOS MUSICALES  (P2 × P4 · multi-sesión)
  ─────────────────────────────────────────────────────────────────
  Contexto: Spotify es propietario y contradice el principio open source /
  copyleft. Se mantiene por una razón válida: TODOS los datos históricos de
  escucha viven ahí. Migrar no es instalar otra app, es un proyecto.
  Decisión (2026-08-06): no migrar a ciegas — primero extraer y poseer los datos.

  [ ] Solicitar descarga completa vía Spotify for Developers / Privacy
      (extended streaming history — tarda ~30 días en llegar)
  [ ] Registrar app en developer.spotify.com → client_id / secret (Web API)
  [ ] Extraer con API: top artists/tracks, audio features, playlists propias
  [ ] App Python de estadísticas — mejor que el Wrapped anual:
      · stack: pandas + matplotlib (o Streamlit, ya en el perfil)
      · métricas que Wrapped NO da: evolución multi-año, horarios de escucha,
        diversidad de géneros, tasa de descubrimiento vs. repetición
  [ ] Sólo entonces evaluar alternativa (Navidrome / Jellyfin / Funkwhale)
  [ ] Dar de baja Spotify cuando los datos estén fuera y la app funcione


  LINUX / ARCH — VM fibonacci
  ─────────────────────────────────────────────────────────────────
  [x]  Arch Linux instalado y arrancando en VirtualBox
  [x]  GRUB UEFI funcionando
  [x]  Red automática (systemd-networkd + systemd-resolved)
  [x]  IPv6 deshabilitado (ISP no soporta)
  [x]  Usuario eldaniels + sudo + wheel
  [x]  i3wm + autotiling fibonacci
  [x]  Firefox, git configurado, neovim base
  [x]  yay (AUR helper) instalado
  [x]  startx automático al login
  [ ]  LazyVim (falló por timeout de conexión — requiere mejor red)
  [x]  Terminar de configurar i3 (colores, fonts, gaps, i3status)
  [x]  Configurar Git → GitHub (eldaniels13) en la VM
  [ ]  Configuración de Neovim más allá de base


  LINUX / ARCH — HARDWARE REAL (Dell Latitude 5400)
  ─────────────────────────────────────────────────────────────────
  [x]  Guardar P8_Backup_Wiki
  [x]  Safe delete AppData\Roaming — carpetas identificadas
  [x]  Backup completo de Windows (FASE 0) ⚠ CRÍTICO
  [~]  Dual boot — particionar sin borrar Windows
  [x]  Instalar Arch en Dell Latitude 5400
  [x]  Instalar COSMIC (decisión tomada: el futuro es hoy — Wayland, auto tiling fibonacci)
  [ ]  LazyVim con buena conexión para desarrollo y trabajo
  [x]  sudo pacman -S veracrypt para xochimilco.vc
  [x]  Configurar multi-monitor (horizontal + vertical)
  [~]  IPv6 reactivar cuando cambies de ISP (borrar /etc/sysctl.d/99-disable-ipv6.conf)
  [x] Configurar ~/.zshrc completo (starship + plugins + nvm) ~/.config/starship.toml
  [x] Instalar Nerd Font (ttf-jetbrains-mono-nerd)
  [ ] Configurar starship.toml personalizado


  HERRAMIENTAS DE DESARROLLO
  ─────────────────────────────────────────────────────────────────
  [x]  git + GitHub (eldaniels13)
  [x]  neovim base
  [x]  VeraCrypt
  [x]  LazyVim
  [x]  lazygit
  [x]  .NET 8 SDK (dotnet 10.0.104)                       → hardware real
  [x]  Python + pip + venv (Python 3.14.4)                → hardware real
  [x]  Docker                                             → hardware real
  [x]  VS Code 1.114.0                                    → hardware real
  [x]  Node.js + npm (requerido para Claude Code)
  [x]  Claude Code CLI (npm install -g @anthropic-ai/claude-code)
  [x]  Ollama con deepseek-coder:6.7b y qwen2.5-coder:7b
  [x]  Krokiet (czkawka GUI) — ~/tools/krokiet, instalado Jun 29 2026 (bin directo GitHub, no AUR)
  [x]  Instalar https://github.com/thedotmack/claude-mem
  [x]  Instalar https://github.com/affaan-m/everything-claude-code
  [~]  project-nomad (Crosstalk-Solutions)
  [ ] Verificar compatibilidad Python 3.14 con pandas/matplotlib cuando se instale Jupyter
  
  
  EMAIL
  ─────────────────────────────────────────────────────────────────
  [x] Thunderbird instalado
  [ ] Crear cuenta Proton Mail
  [x] Configurar Thunderbird con todas las cuentas (Gmail personal, Gmail profesional, Outlook educativo)
  [ ] Migrar historial Gmail → Proton con Import Assistant.


  UTILIDADES DEL SISTEMA
  ─────────────────────────────────────────────────────────────────
  [x]  htop                                               pacman -S htop
  [x]  ripgrep (rg)                                       pacman -S ripgrep
  [x]  fzf                                                pacman -S fzf
  [x]  zsh + starship                                     → hardware real
  [x]  Thunar                                             pacman -S thunar
  [x]  Timeshift                                          yay -S timeshift
  [ ]  xdg-dbus-proxy                                      pacman -S xdg-dbus-proxy
       · firejail lo necesita para el filtrado D-Bus; hoy degrada a "allow" en Firefox
         (visto 29-11 al abrir la gráfica). Aviso: "To enable DBus filtering, install..."


  CAD Y DISEÑO
  ─────────────────────────────────────────────────────────────────
  [x]  LibreCAD                                           pacman -S librecad
  [x]  FreeCAD                                            pacman -S freecad
  [x]  OpenSCAD                                           pacman -S openscad
  [x]  Inkscape 1.4.3                                     pacman -S inkscape


  EXCEL / HOJAS DE CÁLCULO
  ─────────────────────────────────────────────────────────────────
  [x]  LibreOffice                                        pacman -S libreoffice-fresh
  [x]  Gnumeric 1.12.60                                   pacman -S gnumeric


  ENERGÍA / PERFIL PROFESIONAL
  ─────────────────────────────────────────────────────────────────
  [ ]  Jupyter Lab                                        pip install jupyterlab
  [ ]  Python pandas                                      pip install pandas  ← pendiente
  [x]  matplotlib 3.10.8                                  pip install matplotlib
  [ ]  QGIS                                               pacman -S qgis


  REPO MI-CRITERIO
  ─────────────────────────────────────────────────────────────────
  [x]  Inicializar repo git mi-criterio/ y primer commit
  [x]  Crear repo privado en GitHub
  [x]  Añadir .gitignore (*.key, *_privado.txt, *_sensible.*, git-crypt)
  [x]  Subir arquitectura a repo mi-criterio/ en GitHub
  [x]  CLAUDE.md en root del repo (perfil_maestro integrado como CLAUDE.md)
  [x]  Crear archivos P1-P8 individuales en proyectos/
  [ ]  Crear cronograma_intereses.md como archivo permanente
  [~]  Criterio vivo de P3, P4, P2 — expandir en sesiones futuras
  [~]  Terminar de aprender a usar Git
  [ ]  Inicializar git en proyectos de Programas PerformanceDesigns
     (CutWindow_2, DeepNestSharp, NestingTesting, O2BToDxf...)
  [ ]  Subir proyectos PerformanceDesigns a GitHub (eldaniels13)
  [x] Crear ~/.claude/CLAUDE.md global (copia perfil_maestro v2)
  [x] Crear ~/.claude/settings.json global (permisos base)
  [x] Crear mi-criterio/.claude/CLAUDE.md (resumen P1-P8)
  [x] Crear mi-criterio/.claude/settings.json (permisos repo)
  [x] Crear mi-criterio/.claude/commands/p1-cad.md
  [x] Crear mi-criterio/.claude/commands/p2-code.md
  [x] Crear mi-criterio/.claude/commands/p3-energy.md
  [x] Crear mi-criterio/.claude/commands/p6-future.md
  [ ] Prueba: `claude /status` en mi-criterio y verificar CLAUDE.md's
  [x] Prueba: `/p1-cad` carga contexto P1 correctamente
  [ ] Registrar P1-P8 proyectos bajo git (git init en cada uno)
  [ ] Subir arquitectura completa a GitHub privado (mi-criterio)


  PROYECTOS ACTIVOS
  ─────────────────────────────────────────────────────────────────
  [~]  Terminar CutWindow_2 (nesting engine)
  [~]  Desarrollar Excel plantilla de finanzas personales (en repo privado local)
  [x]  Migrar de Win11Home a Linux Arch
  [~]  YAZSARAÍ LANDING PAGE — recategorizado (aprendizaje; clienta no continuó):
       por inputs del cliente (zip + acceso dominio). Tracker:
       recursos/yazsarai_landing_page.md · guía: proyectos/P2/deployment_landing_pages.md
       · Triggers de retoma: "retomar", "hagamos pendientes", "qué urge?",
         "qué hacemos hoy?", "qué procede?", "what should we tackle next"
         → sugerir esta sesión. Si crece → repo propio en ~/Codes/
  [ ]  Sesión P5: destilar inbox/conversacion_caveman.pdf y
       inbox/conversacion_mexico_economia_caveman.pdf (local-only, gitignored)

DOCUMENTACIÓN PENDIENTE
──────────────────────────────────────────────────────────────
[~] Descripción detallada P4 (Finanzas) — estructura SOFIPOS/ETFs
[~] Descripción detallada P5 (Geopolítica) — marcos Prebisch, Bukele
[~] Descripción detallada P6 (Ayuda Futuro) — carrera, postgrad España

  GRAPHIFY — mi-criterio knowledge graph (iniciado Jun 14, 2026)
  ──────────────────────────────────────────────────────────────
  [!] PRIVACIDAD (2026-08-01): graphify-out/ SACADO del repo + gitignored.
      El grafo replica TODO el contenido del repo → arrastra PII (nombre legal
      completo, colegios, empleadores) y, antes del scrub, SSIDs de casa. graph.json
      y graph.html son un dossier de identidad geolocalizable.
  [ ] SESIÓN PROPIA: hacer graphify PUBLICABLE antes de volver a trackearlo.
      · Decidir qué es publicable vs privado (¿nombre legal? ¿colegios? ¿empleadores?)
      · Pipeline de scrub/anonimizado en la generación, no a mano post-hoc
      · Solo entonces quitar de .gitignore lo que sea seguro
  [ ] RESTMO-MONITOR REPO CLEANUP (para futura publicación en GitHub):
      · Crear .gitignore en ~/Codes/restmo-monitor/ ANTES de `git init`
      · Excluir: devices.json, tinytuya.json, *.key, .env, *.db (water_flow.db)
      · Proyecto luce listo para ser público (device ya sin pairing, claves rotadas)
  [ ] CRÍTICO: Resolver 113 nodos débilmente conectados
     · ¿Qué edges faltan para conectar Identidad, Puntos ciegos, Stack técnico al grafo?
     · ¿Hay nodos que sobren y deban eliminarse?
  [ ] CRÍTICO: Cohesión baja en comunidades grandes — ¿split o dejar?
     · "CV English & Career History" (cohesion 0.05) — muy suelta, ¿dividir?
     · "Repo Governance & Backup" (cohesion 0.09) — misma pregunta
  [ ] VERIFICAR: 2 edges INFERRED en "Plan Stack IA Local CPU-only"
     · ¿Son correctos los links a Stack IA Veredicto y P2 Programacion?
  [ ] VERIFICAR: el nodo de identidad (nombre legal) como único puente CV↔roles
     · ¿Las comunidades CV-documento y role-narratives deben enlazarse directamente?
  [ ] VERIFICAR: ¿Hay temas/proyectos enteros ausentes del grafo?
     · Nesting engine (C# AutoCAD plugin), trabajo específico sector energía, otros
  [ ] REVISAR: 5 conexiones sorprendentes — confirmar que son correctas
  [ ] EVALUAR: ¿Fusionar o renombrar alguna de las 22 comunidades?
  [ ] Leer sección "Knowledge Gaps" en graphify-out/GRAPH_REPORT.md
  → Grafo vive en: graphify-out/graph.html + GRAPH_REPORT.md + graph.json
  → Para actualizar: /graphify --update

  MEMORIA E INTEGRACIÓN IA
  ──────────────────────────────────────────────────────────────
  [x] Crear guía cross-AI para inbox integration (@inbox/chatgpt-memory.md)
     · Explica cómo ChatGPT, DeepSeek, Ollama pueden contribuir a mi-criterio
     · Template de formato para sesiones (DD-MM-YY_topic.md)
     · Integración con /process-inbox workflow
     · Ejemplos prácticos de P1-P6 conversaciones
  [ ] Docstring en perfil_maestro.txt para mencionar cross-AI capability
  [ ] Crear shortcut/alias para copiar guide cuando se abre nueva sesión ChatGPT
  [ ] Mejorar mecanismo enlazador entre IAs web (sesión aparte, 20-12-26):
      existen guía cross-AI, plantilla de handoff e inbox, pero falta revisar su eficacia y
      sincronización real entre IAs web. Auditar el flujo actual y proponer una mejora mínima
      sin duplicar el mecanismo canónico; el alias de copia anterior es un componente posible,
      no la solución completa. Origen: P4 carril A, fusión C08+C15
  [ ] Documentar las 356 convs ChatGPT + 121 DeepSeek como fuentes de esta arquitectura
  [ ] Proyecto modo voz propio: push-to-talk con botón, transcripción de calidad y TTS que
      lea la respuesta completa (referencia: app DeepSeek). Motivo: la transcripción de la
      sesión de voz del 25-11 fue deficiente y truncó respuestas.

  P6 VIDA PERSONAL / ADMIN / POSGRADO Y EMPLEO
  ─────────────────────────────────────────────────────────────────
  [ ]  Acomodar CVs en Canva
  [ ]  Migrar docs de OneDrive a Keeper
  [ ]  Actualizar perfil Indeed, LinkedIn, OCC y CompuTrabajo
  [x]  Generar contraseña VeraCrypt y almacenar en keeper
  [ ]  PENDIENTE BACKUP: Montar backup_critico.vc → correr Krokiet → eliminar PAP.zip (duplicado de PAP/) → desmontar
       · PAP/ (114MB, 53 archivos) = copia primaria. PAP.zip en raíz = redundante, borrar.
       · Comando mount: veracrypt backup_critico.vc /mnt/backup && ~/tools/krokiet
  [ ] Inventario de programas de posgrado en energía (México, Europa, Australia, etc.)
  [ ] Inventario de becas con fechas de cierre (CONAHCyT, Fulbright, DAAD, CONACYT-SENER)
  [~] CV actualizado con enfoque en energías renovables
     · Arquitectura /P6/cv creada ✓
     · roles/role_encoretools_cnc_programmer.md — completo v1.0 ✅
     · roles/role_tdi_biomedical.md — completo v1.0 ✅
     · roles/role_moldtech_thermoforming.md — skeleton v0.3 (voice session needed)
     · roles/role_pap_iteso_entreamigos.md — completo v1.0 ✅
     · roles/role_automotive_mechanic_2021.md — minimal v0.1 (short voice session)
     · roles/INDEX.md — tracker creado ✓
     · Todos los skeletons estandarizados al formato EncoreTools v1.0 ✓
     · Templates IT y Software tracks creados ✓
     · roles/role_performance_designs_mexico.md — completo ✓
     · skills_master.md, education_master.md — completos ✓
     · PerfilCVs_Descripciones.md — 4 perfiles bilingüe ✓
     · Contenido pendiente de integrar en Canva:
       — Programador C# · American Industries / Performance Designs
           Mayo 2025 a Marzo 2026
           Desarrollo de software en C# para corte laser de telas para paracaídas.
           Mantenimiento especializado de servidores de datos industriales.
       — Operador CNC / Técnico Mecánico · Moldtech S. de R.L.
           Mayo 2022 a Agosto 2022 / Agosto 2024 a Diciembre 2024
           Producción en serie plásticos por termoformado, manejo de CNC
           (cambio herramientas, fixtures, centros, set-up completo),
           metrología (Vernier, micrómetro, comparador óptico),
           proyectos de ensamble, soldadura, sujeciones.
  [ ] Statement of purpose — borrador inicial
  [ ] Actualizar LinkedIn e Indeed con perfil de ingeniería en energía.

  P6 BÚSQUEDA DE EMPLEO — EMPRESAS TARGET
  ─────────────────────────────────────────────────────────────────
  [x]  Crear directorio /P6/cv/companies/
  [x]  Continental — perfil + carta de presentación redactados (REF95136I, San Luis Potosí)
       · cover letter con lente solarpunk ✓
       · perfil profesional enhanced ✓
       · pendiente: subir a portal Continental y aplicar
  [~]  Siemens Energy — perfil general en redacción (sin vacante específica)
       · siemens_energy_profile.md en progreso
       · título confirmado: "Mechanical Engineer — Sustainable Energy Systems"
       · pendiente: completar secciones valores, skills, adjunto
       · pendiente: investigar portal jobs.siemens-energy.com
  [ ]  Ørsted — pendiente (objetivo explícito en SECTOR_OBJETIVO)
  [ ]  Iberdrola — pendiente
  [ ]  Empresas energía MX — pendiente (listado por definir)


  FINANZAS
  ─────────────────────────────────────────────────────────────────
  [ ]  Investigar y decidir estrategia ETFs
     · LuismiNegocios — candidatos a revisar:
         ITOT  (mercado total USA)
         S&P500 (500 más grandes USA)
         IYW / SOXX (semiconductores — alta volatilidad)
         EEM   (diversificación mercado global emergente)
         VIG   (altos dividendos)
         ETFs bonos / renta fija (pendiente identificar ticker)
         XBI   (tendencias: IA, energía renovable, etc.)
     · DeepSeek — ETFs renovables a analizar:
         INRG  (solar, eólica, hidrógeno, almacenamiento)
         RENG  (similar iShares, menor gasto)
         RNRG  (productores energía renovable)
         WREN  (menor sesgo USA, diversificación global)
         RNWZ  (parques eólicos, flujos estables contratos LP)
         RAYS  (específico solar)


  P2 / P8 — DE CONSOLIDACIÓN INBOX (30-08-26)
  ─────────────────────────────────────────────────────────────────
  [x]  Instalar OpenCode (`sudo pacman -S opencode`) — hecho: 1.18.25-1
       instalado y en uso activo (verificado 2026-09-05, ver
       proyectos/P2/HANDOFF_LLM_agentico_local.md §10)
  [x]  Probar tool-use con qwen2.5-coder:1.5b ANTES de invertir en
       personalización — PRUEBA CRÍTICA EJECUTADA 2026-09-06 → 🔴 FALLA:
       qwen2.5-coder:1.5b declara capability tools pero NO emite tool_calls
       (JSON como content, no llamadas estructuradas); run opencode colgado
       >180s. DETENERSE en personalización sin modelo con tool-calling real o GPU.
       Veredicto completo: HANDOFF_LLM_agentico_local.md §11
  [x]  Corregir OLLAMA_MODEL=qwen2.5-coder:7b (env var inconsistente) →
       apuntada a deepseek-coder:6.7b (instalado), ~/.zshrc 2026-09-06
  [x]  12-dic: backup fibonacci refrescado y verificado (26 905 archivos,
       8.9 GB; `respaldar-fibonacci --verificar` limpio)
  [ ]  Prueba real de restauración del backup (`respaldar-fibonacci`) en
       hardware distinto o VM — P8_Backup_Wiki/P8_Backup_Seguridad_Digital_Maestro.md
  [ ]  Capa B — imagen de SO restaurable (P8 dedicada, sesión nueva): requisitos
       deldaniels 12-12: "recuperar una imagen de fibonacci con unos simples
       comandos desde el backup", soberana, open source, cross-OS (Linux + Windows),
       automatizada. Layout actual: LUKS + LVM (vg0: lv_root 50 G + lv_swap 4 G +
       lv_home 422 G), 100 % asignado (sin hueco para snapshot). Opciones:
       fsarchiver (imagen por LV desbloqueado) vs clonezilla/rescuezilla (cross-OS)
       + restore.sh propio. Decisiones pendientes: fsarchiver vs clonezilla, captura
       de LUKS/EFI/boot, restore.sh. Capa A (archivos) ya cubierta por
       respaldar-fibonacci.
  [ ]  Decidir VeraCrypt vs LUKS para HDD_A/HDD_B futuros (FASE 2/3)
  [ ]  Resolver respaldo de ~/.ssh y credenciales — "manejo aparte" nunca
       ejecutado, bloquea el objetivo de restauración completa
  [~]  Refrescar bundle `~/arch-setup-backup/` — 2026-09-06: zshrc.d + usr-bin +
       root-bin + sudoers.d añadidos a restore.sh/README, pkglists refrescadas.
       Pendiente: copiar archivos root al bundle (comando sudo) + sincronizar a Kingston.
  [ ]  Verificar dock UGREEN Revodok Pro 210 conectado a su fuente PD 100W
       (causa probable de los 189 eventos de USB over-current, 29-ago)
  [ ]  Dar seguimiento a prospecto TME Crown México/SIVESA — detalle en
       ~/Documents/Chamba/TME Glass Americas/ (fuera del repo, sensible)
  [ ]  Documentar criterio explícito de inclusión/exclusión por país-bloque
       de los 9 grupos del OPML de `arquitectura_noticias_sin_sesgo.md`
       antes de tratar el sistema como "sin sesgo" — deuda P5 identificada


  SOBERANÍA IA LOCAL — SEGUIMIENTO (04-10-26, primera sesión Hermes)
  ─────────────────────────────────────────────────────────────────
  Detalle y fuentes: proyectos/P2/HANDOFF_LLM_agentico_local.md §12
  [x]  Re-medir velocidad Ollama en frío (el 8.6 tok/s del 06-09 estaba contaminado)
       y probar prefix cache (196 s → 0.5 s con el mismo prefijo)
  [x]  Medir tamaño del prompt de Hermes (~18–23k), OpenCode (~30k), Pi (~16.7k con skills)
  [x]  Investigación delegada: modelos con tool-calling, harnesses, arquitectura híbrida
  [ ]  Liberar disco (`/` 7.6 GB libres) → mover `OLLAMA_MODELS` a /home (drop-in
       systemd, sudo) → `ollama pull granite4.1:8b` → test de `tool_calls`
  [ ]  Medir prompt propio de Pi con `--no-skills --no-extensions`; prefix cache en
       un harness real (2º turno)
  [ ]  Recortar las 52 skills de marketing del descubrimiento (Pi/OpenCode/Hermes)
  [x]  Perfiles Hermes creados 04-10-26 (sin alias): `soberano-gratis` (--no-skills,
       model granite4.1:3b @ ollama-launch, context_length 65536 = piso de Hermes,
       toolsets solo terminal/file/todo/memory/session_search/clarify, sin .env remoto)
       y `remoto-andamio` (--clone del default). Uso: `hermes -p soberano-gratis`.
  [ ]  `remoto-andamio` aún hereda `model.default: nomic-embed-text` (embeddings, no
       chatea) → fijar el modelo remoto con `hermes -p remoto-andamio setup`/`/model`
       (nota 13-12-26: el `model.default` de nivel superior YA es
       opencode-go/claude-haiku-5-5; solo el provider `ollama-launch` sigue con
       nomic-embed-text. La guía hermes.md debe precisar esto).
  [ ]  Para estrenar `soberano-gratis` (en este orden, tras liberar disco):
       1) `ollama rm deepseek-coder:6.7b` (3.8 GB; sin tools, 7 tok/s prefill, 1.5 gen)
          y retirar su referencia en ~/.zshrc:116 (OLLAMA_MODEL) y opencode.jsonc
       2) `ollama pull granite4.1:3b` (2.1 GB) — no medido ni probado todavía
       3) Modelfile derivado con `PARAMETER num_ctx 65536` (si no, Ollama trunca a 4096
          en silencio) + verificar con `ollama ps` (columna CONTEXT)
       4) test de `tool_calls` (HANDOFF §12) ANTES de abrir el perfil en Hermes
  [ ]  Prototipo Nivel 1: etiquetado de archivos del inventario de backup con
       `format` JSON-schema (cola asíncrona), medir exactitud
  [ ]  Verificar con fuentes primarias lo citado por los subagentes (BFCL oficial,
       issues de Ollama, licencias de Claude Code/Codex)
  [ ]  Documentar en principios: ninguna herramienta de agente evaluada es copyleft
       (todas MIT/Apache/FSL); criterio vigente = open source + local + sin telemetría

  LIMPIEZA SESIONES VACÍAS — CLAUDE CODE (04-10-26)   [P2]
  ─────────────────────────────────────────────────────────────────
  Doc canónico: recursos/limpieza_sesiones_claude_code.md
  Script: .claude/scripts/limpiar_sesiones_vacias.py (dry-run por defecto)

  QUÉ ES: Claude Code crea ~/.claude/projects/<slug>/<id>.jsonl al arrancar y
  no lo borra si sales sin escribir. Medido: 18 en proyectos propios (15
  mi-criterio + 3 TME, 617 KB) = 14% de las entradas de /resume. El disco es
  ruido (1.1% de bytes); el coste real es la UX de /resume.

  HECHOS VERIFICADOS:
  · Vacía = 0 líneas type=user/assistant sin isMeta. Su contenido es solo
    metadato + attachments de hooks (regenerables); "last-prompt" sin texto.
  · "Usuario escribió pero no hubo respuesta" NO es vacía (el criterio estricto
    la preserva).
  · claude-mem NO indexa por .jsonl (indexa por hooks UserPromptSubmit): una
    vacía no entra a su índice vectorial (Chroma); solo deja fila vacía en su
    tabla sdk_sessions. Borrar .jsonl NO limpia esas filas — tarea aparte si
    algún día molesta en su viewer.
  · El proyecto del observer (-home-eldaniels--claude-mem-observer-sessions =
    cwd ~/.claude-mem/observer-sessions) es de claude-mem y él lo gestiona
    (visto bajar de ~120 a 91 .jsonl). EXCLUIDO del barrido.
  · Sesión activa = ~/.claude/sessions/*.json (sessionId + cwd). Fuente
    autoritativa para no borrar la sesión en curso.
  · Hooks SessionEnd/SessionStart existen en Claude Code 2.1.285
    (sources: startup|resume|clear|compact). Descartado auto-borrado por
    SessionEnd: carrera al cerrar + no arregla claude-mem igual.

  DECISIÓN: Opción A — manual. Sin disparador automático; se corre a mano
  cuando /resume se ensucie (con este volumen, cada 2-4 semanas basta).

  CÓMO CERRAR (pendiente):
  [ ] 1. Dry-run — revisar que TODO candidato diga "0 mensajes" (solo metadato):
           python3 ~/Codes/mi-criterio/.claude/scripts/limpiar_sesiones_vacias.py
  [ ] 2. Borrado reversible (respalda y luego borra; si copia falla, no borra):
           python3 ~/Codes/mi-criterio/.claude/scripts/limpiar_sesiones_vacias.py \
             --ejecutar --backup ~/.local/share/claude-sessions-backup
  [ ] 3. Confirmar /resume limpio. Al estar seguro, tirar el respaldo (0.6 MB):
           rm -rf ~/.local/share/claude-sessions-backup/<sello>
         Restaurar si hiciera falta:
           cp -r ~/.local/share/claude-sessions-backup/<sello>/* ~/.claude/projects/
  [ ] 4. Commit (eldaniels):
           git add .claude/scripts/limpiar_sesiones_vacias.py \
             recursos/limpieza_sesiones_claude_code.md _index.md \
             ToDo_global_eldaniels.md
           git commit -m "feat(P2): limpieza manual de sesiones vacías de Claude Code"

  PREVENCIÓN (generar menos): `claude -p "consulta"` para consultas rápidas y
  `/resume` para retomar, en vez de abrir y salir.

  FUTURO OPCIONAL (si el manual molesta): el script ya es trigger-agnóstico
  (--silencioso, exit 0, --min-age-dias). Disparadores evaluados: systemd user
  timer (estable, desacoplado) o SessionStart hook (inmediato, en ruta caliente
  — exigiría age-gate --min-age-dias 7).


  OPENCODE — PERSONALIZACIÓN Y CONSOLIDACIÓN (10-09-26)
  ─────────────────────────────────────────────────────────────────
  [x]  Keybinds personalizados (`tui.json`): `ctrl+x s/m/v/a/p`, `ctrl+t`
       cicla variante, `status_view` off. Doc versionada:
       recursos/opencode_setup_reference.md
  [x]  Colores + descripciones de agentes en `opencode.jsonc`
  [x]  Consolidar data/config de OpenCode dentro del repo
       (~/Codes/mi-criterio/.agents/opencode/{data,config}) con symlinks
       desde ~/.local/share/opencode y ~/.config/opencode
  [x]  Re-anclar 3 sesiones sueltas al proyecto mi-criterio
       (project_id bc06ae38332b652c49fe8e434703020fea16c380)
  [ ]  INVESTIGAR/CREAR agentes (subagentes) propios alineados a P1–P8
       · Prompt de búsqueda GitHub (seguros/estables/opensource) en
         inbox/10-09-26_handoff_opencode-keybinds.md §8
       · Evaluar built-ins (build/plan/general/explore/scout) y crear
         subagentes para las lentes del repo
  [ ]  Verificar que `cosmic-term` no intercepte `ctrl+x` ni `ctrl+t`

  MODELO AUXILIAR PERMANENTE — /aux (22-11-26)   [P2 × P8]
  ─────────────────────────────────────────────────────────────────
  Criterio y catálogo verificado: recursos/opencode_setup_reference.md §7.
  Regla: el modelo principal no gasta contexto en lo que un Flash resuelve.
  [x]  Catálogo verificado contra `opencode models` (26 modelos OpenCode Go,
       precios; el texto de origen traía los dólares corruptos por zsh)
  [x]  `/ask` corregido → el comando nativo de V2 es `/btw`
  [x]  Comando `/aux` creado (model: opencode-go/mimo-v2.6-flash, agent: plan,
       subagent: true) en ~/.config/opencode/commands/aux.md — gitignored
  [ ]  Confirmar en la TUI que `/aux` aparece y responde (no verificado aún)
  [ ]  BENCHMARK 10 preguntas reales: mimo / qwen3.8-flash / glm-5.3-flash /
       haiku-5-5 / muse-spark → latencia, tokens in/out, repreguntas, calidad
  [ ]  Con datos: fijar el modelo de `/aux` y su variante de esfuerzo (#low/#none)
  [ ]  Evaluar variantes gratis (hy4-flash-free, beam-free, iceman-free) antes
       de pagar — y no usarlas como única dependencia (sin SLA)
  [!]  Hallazgo: el servidor no puede vigilar ~/.config/opencode
       ("inotify_add_watch ... Not a directory", symlink a directorio) →
       los cambios de comandos/config pueden no recargarse en caliente;
       verificar con `/reload` o reinicio del servicio

  SELECTOR DE MODELOS OPENCODE (Ctrl+X M) — reformateado 22-11-26
  [ ] Por modelo: descripción corta + para qué sirve, empresa/país, restricciones,
      capacidades (código/generales, estrellas), privacidad (estrellas: entrenamiento,
      retención, acceso humano), costo, popularidad (req/h/día), marca/agrupación
      (OpenCode Go vs no). Datos de fuentes externas con caché local, no a mano.
  [ ] Vista panorama: estado del mercado actualizado por intervalos; distinguir
      cerrados (ChatGPT/Claude) vs abiertos (DeepSeek/Qwen)
  [!] Factibilidad antes de diseñar: popularidad/capacidad tienen fuentes públicas;
      privacidad en estrellas NO estandarizada → derivar de políticas con regla propia;
      revisar ToS y estabilidad de APIs de terceros
  [ ] Inventario de fuentes (capacidad, popularidad, privacidad, costo) + viabilidad
  [ ] Revisar cómo está construido el selector en OpenCode local (código/config/plugin)
  [ ] Ver si se extiende por config/plugin o requiere fork
  [ ] Definir esquema de metadatos por modelo + frecuencia de actualización
  [ ] Solo después, diseñar la UI


  PERSONALIZACIÓN DE ENTORNO Y FLUJO DE SESIÓN EN TERMINAL (22-11-26)   [P2]
  ─────────────────────────────────────────────────────────────────
  Contexto: estados de sesión + handoff como comando del entorno + cierre
  limpio desde terminal, transversal a OpenCode y otros modelos. Base ya
  existente: .claude/commands/handoff.md + inbox/_PLANTILLAS/handoff.md.
  Solapa con el alias de copia de guía ChatGPT (MEMORIA E INTEGRACIÓN IA).

  ── A · INVESTIGACIÓN DE VIABILIDAD Y ESTÁNDARES ──
  [ ] Revisar repositorios públicos (ej. agent-session-manager) para validar
      la implementación de estados.
  [ ] Investigar uso y compatibilidad de multiplexores de terminal (tmux)
      para la gestión de sesiones.

  ── B · HANDOFF COMO COMANDO DEL ENTORNO LOCAL ──
  Base ya existente (no reinventar): .claude/commands/handoff.md +
  inbox/_PLANTILLAS/handoff.md. Lo que falta es exponerlo como comando
  invocable desde la estación de trabajo, no solo dentro del repo.
  [ ] Integrar `/handoff` como comando del entorno local (OpenCode y demás
      estaciones de trabajo), reutilizando la plantilla y el workflow ya
      documentados.
  [ ] Decidir dónde vive el comando (comando de agente vs. script en
      ~/.local/bin vs. alias de shell) para no duplicar tres implementaciones.
  [ ] Diseñar una rutina que automatice el guardado de contexto y variables
      de entorno.

  ── C · INTEGRACIÓN EN FLUJO DE TRABAJO ──
  [ ] Crear alias o función de terminal `bye` (sin `/`: zsh lo interpreta como
      ruta absoluta) que ejecute la rutina de handoff y cierre la sesión
      limpiamente.


  SKILLS CROSS-AI (13-09-26)
  ─────────────────────────────────────────────────────────────────
  [x]  Instalar 37 skills de mattpocock/skills vía `npx skills add`
       (scope proyecto, symlink) + .gitignore `.hermes/` y `skills/`.
       Doc versionada: recursos/skills_setup_reference.md
  [ ]  Probar skills gradualmente y podar las que no aporten
       (minimalismo funcional). Candidatas TS/dev: setup-ts-deep-modules,
       migrate-to-shoehorn, scaffold-exercises, setup-pre-commit
  [ ]  Revisar SKILL.md de skills marcadas High/Med-risk antes de usarlas:
       code-review, writing-shape (Snyk High); claude-handoff (Gen Med);
       resolving-merge-conflicts, setup-matt-pocock-skills, to-tickets,
       triage, wayfinder (Snyk Med); implement-spec (Socket 1 alert)
  [ ]  Definir estrategia de update (`npx skills update`) + re-sync lockfile


  SECAUDIT — AUDITORÍA LOCAL SIN ROOT (13-09-26)
  ─────────────────────────────────────────────────────────────────
  [x]  Canonicalizar el alias `secaudit` → script `~/.local/bin/secaudit`
       (dos tiers: rápido ~6s / `--full` ~26s; sin root, sin red, sin deps).
       Doc: proyectos/P2/secaudit_auditoria_local.md · respaldo en
       ~/arch-setup-backup/configs/usr-bin/secaudit
  [x]  Eliminar el alias de ~/.zshrc (tapaba al binario) + resync del respaldo
  [ ]  FASE 2: helper privilegiado `/usr/local/bin/secaudit-privileged`
       (sin argumentos, root:root 0755, autocontenido, read-only) +
       drop-in NOPASSWD vía `visudo` SOLO sobre esa ruta exacta.
       Cubrir: `lastb`, journal del sistema (`-p 3`), `pacman -Qkk`,
       mapas eBPF `/sys/fs/bpf/hidden_*`, listeners de todos los usuarios.
       Regla de oro: NUNCA NOPASSWD sobre ~/.local/bin/secaudit ni `sudo secaudit`.
  [ ]  FASE 3 (opcional): AIDE con baseline confiable, YARA+ClamAV en `--deep`,
       revisar la lista de checks de `archcanary` (Bash, MIT)
  [x]  Limpieza de /tmp: obsoleta — /tmp es tmpfs (se borra en reboot); los archivos vigilados
       (`aur-malware-check`, `opencode-backup`) ya no existían (ver MEMORIA-SISTEMA-IA.md §2.7)


  OPEN — APERTURA DE ARCHIVOS DESDE TERMINAL (27-09-26)
  ─────────────────────────────────────────────────────────────────
  [x]  Script canónico `~/.local/bin/open` (xdg-open; rutas relativas al cwd;
       sin args abre el cwd; multi-archivo; error claro si no existe).
       Doc: COSMIC_setup_custom.md §13.5 · respaldo en
       ~/arch-setup-backup/configs/usr-bin/open
  [x]  Prueba real 27-09-26: `open README.md` → codium (exit 0), `open` sin args →
       cosmic-files. Bug detectado y corregido: `xdg-open` 1.2.1 no soporta `--`
       (primera versión fallaba; stderr ya no se silencia)
  [ ]  Evaluar en uso: imágenes hoy abren en firefox (mimeapps.list);
       si molesta, cambiar asociación a visor dedicado


  ENERGÍA / ENCENDIDO — fibonacci (auditoría 16-09-26, ver COSMIC_setup_custom.md §10.7)
  ─────────────────────────────────────────────────────────────────
  [x]  UPower: PercentageCritical 5→15, PercentageAction 2→10 (auto-poweroff en uso activo)
  [x]  `sudo systemctl restart upower` ejecutado 16-09-26 21:27:53 (daemon recargó 20/15/10)
  [x]  tlp + tlp-rdw removidos (`pacman -Rns`; conflicto con power-profiles-daemon resuelto)
  [x]  BIOS (físico): Custom 50/80 + Storage=AHCI + fecha/hora — verificado 27-09 contra el sistema
       (sysfs start=50/end=80 y batería detenida en 80%; `lspci` SATA [AHCI Mode]; RTC/NTP OK)
  [x]  Bloque 4 (05-12): lectura BIOS en vivo → Custom/Disabled/50/80 (intacto).
       Descarta pérdida de setting (pila CMOS). La violación del 30-11 (67→100 % en
       91 s) fue override temporal del EC tras el colapso de gauge del 29-11
       (relearn). Hipótesis 1 confirmada.
  [x]  Drenaje s2idle medido 27-09: 38→35 % en 2 h 21 min = 0.60 W ≈ 1.3 %/h ≈ 10 % en 8 h
  [~]  Tapa: implementar suspend → hibernate (systemd 262) — plan REPLANTEADO 11-10-26:
       · Swapfile **descartado con datos**: `e2freefrag` 11-10-26 → lv_home `Max. free extent`
         1.97 GiB (63 % libre, pero 81 % en extents de 1–2 G); lv_root 578 MiB. La limpieza de
         172 G no movió el máximo → `dd/fallocate/e4defrag` sin objeto.
       · Blocker: logind `ProtectHome=yes` veta hibernate con swapfile bajo /home
         ("No such file or directory"; upstream #15354 sin fix; fallback de tapa silencioso).
       · Hallazgo: **S3 `deep` disponible** (`mem_sleep=[s2idle] deep`); `CanHibernate=na`
         hoy (image_size 12.42 G > swap 4 G).
       · Plan mínimo: (1) probar S3 deep y medir drenaje; (2) test hibernate al `lv_swap`
         4 G (bajar image_size + `resume=UUID=edab6744-…`); (3) solo si no alcanza → shrink
         /home offline → `lv_swap2` 16 G con `resume=UUID`. Detalle:
         inbox/11-10-26_handoff_energia-fibonacci.md
       · 22-11-26/23-11: test overnight ✅ 6 h 50 min, 69→63 %, **0.88 %/h** (~0.41 W);
         vs s2idle 1.3 %/h ≈ 31 % menos. Decisión parcial: deep para tapa + apagar
         multi-día; hibernate 4 G descartado (AnonPages 9.6 GiB). Umbral de alarma y
         persistencia **diferidos** a la campaña. Detalle:
         inbox/22-11-26_handoff_energia-fibonacci.md
  [ ]  Hardware: limpieza + pasta térmica (06-12: 98–100 °C con carga 0.5 en
       `performance`; 60–68 °C en `power-saver`; meta post-mantenimiento 45–55 °C)
  [ ]  Hardware: revisar/reemplazar pila de moneda CMOS **CR-2032** (causa raíz del reset del 15-sep)


  CUELGUE DURO DE PLATAFORMA — fibonacci (diagnóstico 25-11-26, MITIGADO 05-12-26)
  ─────────────────────────────────────────────────────────────────
  Contexto medido: cuelgue total 25-11. Último journal 07:22:14 (poll ollama),
  sesión OpenCode ociosa (CPU 900 MHz, RAM 6.4/31 G, PSI memoria 0). Corte con
  botón; arranque 08:25:37 con `recovering journal` (apagado sucio confirmado).
  UPower: 07:19:29 42 % → 08:25:55 20 % (~9-10 W) ⇒ el equipo estuvo ENCENDIDO y
  colgado esa hora, no apagado; el instante del apagón forzado no se registra.
  Alt+SysRq+REISUB no respondió con `kernel.sysrq=1` (activo desde 12-ago) ⇒
  kernel sin atender IRQ: cuelgue de plataforma, no del compositor.
  Descartado con evidencia (boot -1): OOM, GPU hang i915, errores NVMe/ATA,
  eventos térmicos, MCE/EDAC, pressure de memoria. No es la aplicación.
  Recurrente, no único — 6 terminaciones sucias en ~2.5 meses:
    · -17  19-sep 13:13  tras suspend fallido (usb3/usb4 error -16)
    · -10  18-oct 01:04  arranque de greeter tras resume
    ·  -5  13-nov 02:08  dentro de s2idle (cubierto por la mitigación deep)
    ·  -1  25-nov 07:22  runtime ocioso
    ·  +   05-dic 13:02  runtime (watchdog auto-reboot en ~30 s; fsck limpió
          inodo huérfano uid=0). Cuelgue duro #5 — watchdog VALIDADO.
    ·  +   06-dic 22:10  runtime con dock, segundos tras transición de perfil
          EN CALIENTE (98–100 °C). Watchdog auto-reboot. Cuelgue duro #6.
  → 3 de 6 en suspend/resume o transición gráfica; 3 en reposo (25-nov,
    01-dic, 06-dic). Cerrados con evidencia 06-12: RAM (memtest 5 pasadas),
    SSD (SMART), PSR (panel sin soporte). Vigentes: EC/firmware (transición
    en caliente), dock/DP MST (correlación, no causalidad), C-states/DC.
  [x]  `intel-ucode` 20261110-1 instalado 05-12-26: `microcode: Updated early from 0xfc
       to 0x100`; `Running old microcode` = 0 avisos (verificado boot 0 12:36:42).
       · NO previno el cuelgue del 05-12 13:02 (kernel muerto, sin log) —
         la causa sigue sin identificar. Prevención instalada, no validada.
       · Verificación post-reboot: `grep microcode /proc/cpuinfo` → 0x100. OK.
  [x]  Watchdog de runtime 30 s activo 05-12-26: `RuntimeWatchdogSec=30s` en
       `/etc/systemd/system.conf.d/runtime-watchdog.conf`; hardware `intel_oc_wdt`
       (`/dev/watchdog0`); `busctl … RuntimeWatchdogUSec` = t 30000000.
       · VALIDADO en incidente real 05-12 13:02:23: kernel muerto → watchdog
         disparó ~30 s después → reboot automático 13:03:30 (67 s total).
         Antes: colgado indefinidamente. Ahora: acotado y con patrón preservado.
       · Contrapartida aceptada: reinicio inesperado (sigue siendo corte sucio).
       · Caveat: si el lockup es total de PCH/EC, el watchdog puede no disparar.
  [x]  Persistencia deep (05-12-26): `echo deep | sudo tee /sys/power/mem_sleep`
       + `/etc/tmpfiles.d/mem-sleep-deep.conf` (`w /sys/power/mem_sleep - - - - deep`).
       Verificado post-reboot: `mem_sleep` = `s2idle [deep]` (persistencia probada).
       Cierra la regresión del 01-12 (reboot revirtió a `[s2idle]`).
  [x]  PSR DESCARTADO 06-12-26: `i915_edp_psr_status` → `No such device` pese
       a `has_psr=1` (skl_display): no hay encoder eDP con PSR ⇒ el panel no
       lo soporta. `i915.enable_psr=0` ya no aplica. DC states siguen vivos
       (enable_dc=-1, DMC kbl v1.4 cargado, contadores DC3→5/5→6 en 0):
       candidato `i915.enable_dc=0` → luego `intel_idle.max_cstate=1`.
  [x]  RAM DESCARTADA 06-12-26: memtest86+ v9.10 oficial (sha256 verificado),
       USB verificado byte a byte: 5 pasadas, 0 errores, 8 h 33 min a
       98–100 °C (peor condición térmica). Detalle: handoff inbox/06-12-26.
  [x]  SSD DESCARTADO 06-12-26: smartctl PASSED, Percentage Used 8 %,
       Available Spare 100 %, Media Errors 0, 0 entradas de error.
       `Unsafe Shutdowns: 686` es marcador histórico, no defecto activo.
  [x]  BIOS 1.43.1 flasheada 06-12-26 vía F12 (ID 75VMN, 14-ene-2026; sin
       downgrade): DSA-2026-010 + energía/Modern Standby/térmica acumulada;
       el EC solo se actualiza por este paquete. Post-flash verificados:
       Secure Boot OFF, límite de carga 80 %, microcode 0x100. Detalle:
       P8_Backup_Wiki/freeze_i915_fsck_incidente.md §8.

  INCIDENTE 05-12-26 13:02:23 (watchdog auto-reboot — primer incidente post-mitigación)
  ─────────────────────────────────────────────────────────────────
  · Boot -1: journal termina 13:02:23 (poll ollama), sin shutdown target, sin
    SIGTERM, sin "Journal stopped" → cuelgue duro de plataforma (kernel muerto).
  · Sin errores previos: no xHCI/TBT, no typec, no i915 hang, no MCE, no OOM,
    no térmicos. Mismo patrón que 25-nov y 01-dic.
  · Watchdog intel_oc_wdt disparó ~30 s después → reboot 13:03:30 (67 s total).
    fsck recuperó journal + limpió inodo huérfano (uid=0, mode=0100644, 225951 B).
  · NO fue SysRq-B: no hay sysrq en el journal; el usuario no presionó B.
  · Medidas vigentes: microcódigo 0x100, deep persistido, watchdog 30 s,
    límite carga 80 % ([Custom], BIOS intacto verificado 05-12 bloque 4).
    Ninguna previno el cuelgue; el watchdog lo contuvo.
  · Próximo paso ejecutado 06-12: PSR descartado (panel sin soporte) +
    memtest 0 errores — ver bloque INCIDENTE 06-12-26 abajo.
  [ ]  Registrar la hora al encontrar el equipo colgado, antes de cortar.


  INCIDENTE 06-12-26 22:10:18 (watchdog auto-reboot — cuelgue duro #6)
  ─────────────────────────────────────────────────────────────────
  · Primer boot con BIOS 1.43.1 + kernel 7.3.7 (upgrade 21:13). Dock UGREEN
    conectado 22:08:11 (AX88179B + billboard Fresco + card reader), DP-3/DP-4
    activos, sin desconexión posterior. `smartmontools`, `stress-ng` y
    `dosfstools` instalados como parte del diagnóstico.
  · `performance` medido a 98–100 °C con carga 0.5 (fan ~5000 RPM); el
    `power-saver` actual: 60–68 °C (fan 3 500–4 100 RPM), estable.
  · 22:10:18.579 ppd guarda `state.ini` con Profile=power-saver ⇒ la
    transición CPU→platform_profile→EC (`dell_pc` → SMM) terminó; el cuelgue
    fue DESPUÉS, no dentro de la escritura. Journal persistido termina
    22:10:04 (ollama), sin shutdown, sin error de kernel/EC/i915/MCE.
  · Watchdog intel_oc_wdt 30 s → reboot automático 22:11:13 (el usuario no
    tocó el botón). `bootstatus=0` (bit CARDRESET no visto; el BIOS puede
    limpiarlo en POST). fsck limpió inodos huérfanos en / y /home; journal y
    `~/.histfile` corrompidos (víctimas del corte; historial movido a
    `~/.histfile.corrupto`, borrado 06-12-26 23:49 al confirmar que no hacía
    falta recuperarlo).
  · `dmidecode -t 15/23`: este BIOS no expone event log ni system reset ⇒
    no hay registro del motivo. El journal no distingue causa; solo acota.
  · Patrón en journals archivados (`system@*.journal~`): 25-nov, 01-dic,
    05-dic ×2 y 06-dic terminan mid-heartbeat con dock enumerado; 19-sep fue
    en resume SIN dock ⇒ el dock no es necesario. Correlación, no causalidad.
  · Hipótesis principal: transición de perfil EN CALIENTE (performance→quiet
    a 98–100 °C; efecto diferido EC/firmware post-BIOS 1.43.1). `quiet` en
    frío es estable. Kernel 7.3.7 = confusor (cuelgues previos en 7.3.6).
  [x]  Blindaje de transiciones 06-12-26: `~/.local/bin/powerprofilesctl`
       (wrapper): solo transiciona con `x86_pkg_temp` ≤ 85 °C (espera hasta
       60 s a que enfríe), escalona performance↔power-saver vía balanced
       (5 s entre pasos), avisa si hay dock/monitores externos, logea todo en
       `~/.local/state/powerprofile-transition.log`. `--force` salta guardas.
       · Cobertura: solo invocaciones por CLI; el applet de COSMIC usa D-Bus
         directo y no pasa por el wrapper.
  [x]  Mantenimiento físico (12-08-26): pasta Mj-tech M12 aplicada, ventiladores limpiados, CMOS verificada (voltaje OK)
       Protocolo F1-F4 corregido en freeze_i915_fsck_incidente.md (NO ejecutado): <85–90 °C.
  [ ]  Prueba controlada POST-mantenimiento (watchdog como red): sin dock
       alternar performance↔power-saver 3–5× → si cuelga, EC/firmware; con
       dock repetir → si solo cuelga con dock, dock/DP MST.
  [ ]  Observación 2–4 semanas con BIOS 1.43.1 + kernel 7.3.7 (reloj desde
       06-12-26 22:11). Si reaparece sin transiciones: `i915.enable_dc=0`,
       luego `intel_idle.max_cstate=1` (una variable a la vez).
  [x]  Política de perfiles por evidencia (06-12-26): `power-saver`/`quiet`
       por defecto hasta el mantenimiento (60–68 °C, estable); `balanced`
       solo en frío; `performance` bloqueado >85 °C por el wrapper
       (observado: 98–100 °C con pasta seca y carga 0.5).


  CAMPAÑA DE MEDICIÓN ENERGÍA — fibonacci (abierta 23-11-26)
  ─────────────────────────────────────────────────────────────────
  [x] Sesión de voz + captura de patrones de uso (25-11) →
      inbox/25-11-26_captura_patrones-uso-energia.md
      · Q7–Q10 respondidas en voz; Q1–Q6 sin transcripción, completadas por chat 29-11.
  [x] Medidor automático: se mantiene. n=8 muestras deep, mediana 0.92 %/h; es la única
      fuente de sueño exacta y su coste es una línea de CSV por suspensión.
  [x] battery-patterns.py: patrones de uso sobre UPower + CSV (22–29-11: 14.8 h/día
      dormida, 3.7 h/día despierta, 5.2 h/día en AC; 3 eventos ≤10 %).
  [x] Decisión: sin hibernate. Q9 → apagado limpio > conservar sesión. Plan C
      (shrink /home + lv_swap2 16 G + resume=) RETIRADO. Recuperación: tmux + resurrect.
  [x] Fix aviso del 20 % perdido al arrancar (reintento notify-send; autostart 5 % se queda).
  [x] Prueba A (29-11): `BAT0/alarm` **NO despierta de S3** — cruzó 58→55 % dormida sin
      despertar y el atributo no se limpió. El actuador dormida es el RTC, no la alarma ACPI.
  [x] Guardia despierta v2: gracia de 3 min tras arranque + tendencia a ≤7 % (cargador débil).
      Probada con árbol falso (`DRY_RUN`): baja→apaga, plana→espera, sube→no apaga.
  [x] Instalar hook v3 "correa corta" (RTC +1 h bajo el piso 20 %) — instalado y probado 29-11.
  [x] T1: el RTC despierta de S3 (latencia 3–16 s tras la hora armada).
  [x] T2: correa vencida con tapa cerrada → apagado limpio. Tres pasadas: 58, 55 y 52 %.
  [x] T3: volver antes de la correa → no apaga y limpia el RTC (`lid=open expired=no`).
  [x] Bug corregido: `/proc/acpi/button/lid` reporta `open` al reanudar → el `post` no apagaba
      y logind re-suspendía a los 27 s. Ahora la tapa se lee de logind (`busctl … LidClosed`)
      y el apagado se encola con `systemd-run` fuera de `systemd-suspend.service`.
  [x] Restaurar hook canónico en `/usr/lib` (sha 8f9338bb…, GUARD_PCT=20, LEASH_S=3600).
  [x] UPower: `CriticalPowerAction=PowerOff` explícito (20/15/10 vigente).
  [x] T4: enchufar con la tapa cerrada mientras duerme → re-suspende. Evidencia 29-11:
      `post` 22:04:45 (ac=1, tapa cerrada) → `pre` 22:04:48 (3 s) → sigue dormida.
  [x] Inhibir el apagado automático con monitor externo conectado (gauge no confiable bajo
      carga: 42→7 % en 90 s a 39 W al conectar el dock UGREEN, 29-11 21:34). Implementado en
      hook (`docked()` no arma correa) y watcher (avisa, no apaga); rama probada con árbol falso.
  [x] Probar resume con dock: suspender con DP-3/DP-4 conectados y despertar → sin errores de
      `cosmic-comp` en el journal y conectores siguen `connected`. **Confirmado visualmente
      29-11 21:59: la imagen vuelve sin `Super+Shift+R`**; la tecla queda como respaldo, no
      como rutina.
  [ ] Mejora del analizador `battery-patterns.py`: anotar cada evento ≤10 % con la potencia
      media del momento, para separar descarga real de colapso de gauge (caso 29-11 21:34:
      42→7 % a 39 W al conectar el dock). Hoy el reporte de `risk` los cuenta igual.
  [x] Relearn de medidores 06-12-26: `refresh-system` (Super+Shift+R) ahora
      relee la batería (udev power_supply en el helper privilegiado — el
      método Refresh de UPower NO existe en esta versión, verificado),
      muestrea potencia 3 s (mediana; sin power_now: W = current×voltage /
      1e12) y reporta %/Wh/W/AC; drift de gauge ≥2 % queda en el log para la
      campaña. Nota: sysfs (41.7 Wh) vs upower (37.6 Wh) difieren por el
      modelo de voltaje — se registran ambos, no se "corrigen" solos.
  [ ] Restaurar hook canónico en `/usr/lib` tras T4 (GUARD_PCT=20, LEASH_S=3600).
  [ ] Evaluar `brightness` en el guard (solo si el panel SÍ enciende con tapa cerrada).
  [ ] Investigar caída 76→59 % en 18 min (29-11 ~20:00) — mismo patrón de gauge bajo carga.
  [ ] Revisar ~23-12-26 con `python3 proyectos/P2/battery-patterns.py --plot`.



  USB / ALMACENAMIENTO EXTERNO — DataTraveler (28-09-26)
  ─────────────────────────────────────────────────────────────────
  [x]  Limpiar 2 montajes stale en /mnt/usb (sda1/sdb1 muertos) — `sudo umount -l /mnt/usb` ×2
  [x]  Formateo NTFS label `RESPALDO-USB` con gnome-disks (MBR; GPL-2.0-or-later)
  [x]  Prueba escritura/lectura 2 GB: sha256 OK tras remount, sin errores de kernel (~10 MB/s)
  [x]  06-12-26: reutilizado para el flash de BIOS (FAT32 con
       `Latitude_5X00_Precision_3540_1.43.1.exe`); la ISO de Arch anterior se
       perdió (acordado). Etiqueta NTFS RESPALDO-USB reemplazada.
  [ ]  Decidir si se mantiene como staging de respaldos o se re-graba ISO booteable cuando haga falta


  TME GLASS AMERICAS — SYNC + PERÍMETRO DE DATOS (25-09-26)
  ─────────────────────────────────────────────────────────────────
  [ ]  Re-enlazar Syncthing laptop-tme (Windows) ↔ fibonacci, misma WiFi.
       · Falta emparejar dispositivos: obtener el Device ID completo en la GUI
         de laptop-tme; el de fibonacci se saca de su propia GUI (no se guarda aquí).
       · Endurecer ambos a LAN-only: discovery global off, relays off, NAT/UPnP off,
         crash reporting off; discovery local ON.
       · Confirmar en Windows: ¿carpeta en unidad mapeada (Z:\) o local? ¿Syncthing
         como servicio o app de usuario? (un servicio no ve unidades mapeadas).
       · Carpeta `tme-ventas`: Send & Receive + versionado Simple (5 copias).
       · .stignore canónico vía `#include .stignore.shared` (ver CONTEXTO_TME §14).
  [x]  Perímetro OpenCode cerrado 05-12-26: bloque `permission` en
       `~/.config/opencode/opencode.jsonc` (read/edit/glob/grep/list/external
       deny en `**/privado/**`; bash deny en `*privado*`); servicio reiniciado
       y probado: los 4 canales bloquean. Es barrera por strings, no seguridad
       fuerte; el refuerzo real es el volumen VeraCrypt (siguiente ítem).
  [x]  Señuelo `_señuelo_perimetro.txt` borrado por eldaniels 06-12-26 23:40
       (`test -e` → BORRADO). Cierra la prueba del perímetro por strings.
  [x]  Gate de push despejado 06-12-26: `auditar_pre_push.sh --tree` salía 2
       por tres falsos positivos. Se corrigió la LÍNEA que dispara, no el
       script (sigue sin allowlist, sin imprimir contenido, fail-closed):
       · `.gitignore`: agregado `*.xlsx` (el gate lo exige; 0 xlsx trackeados).
       · `recursos/SSH_Y_CLAUDE_PROJECTS_EXPLICADO.md`: la cabecera del ejemplo
         pasa a `BEGIN ... PRIVATE KEY` (esquemática). Ya estaba publicada en
         `origin/main` como placeholder truncado → no hay llave real que rotar.
       · `proyectos/P2/secaudit_auditoria_local.md`: la regla sudoers se parte
         con `\` (continuación válida) → deja de coincidir con PASSWD.
       `--tree` seguirá saliendo 1 por los DECIDE (emails, dinero, IPLAN):
       eso es criterio humano, no credencial. El push real usa modo diff, así
       que solo importan las líneas nuevas.
  [ ]  Capturas sin commitear en `inbox/` (03-12, 10-10 ×2, 15-11, 29-11 ×2):
       se dejan intactas para su `/process-inbox` dedicado. No se commitean
       sueltas: fusionar/descartar se decide al destilar, y así el `git status`
       sigue mostrando qué falta trabajar.
  [ ]  Mover privado/ a volumen VeraCrypt montado on-demand (refuerzo real del
       perímetro). Mientras no esté montado, ni OpenCode ni nada puede leerlo.
       Comando mount: veracrypt <volumen> /mnt/privado && mv ... && veracrypt -d.
  [ ]  Reconciliar códigos CTE-01–CTE-04 (CONTEXTO_TME §5) contra el mapeo real —
       SOLO eldaniels, nunca la IA usando datos vistos por la fuga.
  → Arranque completo: ~/Documents/Chamba/TME Glass Americas/CONTEXTO_TME.md §14


  DECISIONES TOMADAS — NO REABRIR
  ─────────────────────────────────────────────────────────────────
  [x]  DE para hardware real: COSMIC (Wayland, tiling nativo, out-of-box)
  [x]  GPU futura: AMD (mejor soporte Linux)
  [x]  Boot: dual boot Windows + Arch (no triple)
  [x]  VPN: NO usar (agosto 2026, no reabrir — ver COSMIC_setup_custom.md §11.5)
  [x]  Openclaw ≠ OpenCode — no instalar el paquete npm "openclaw", nombre
       correcto de la herramienta decidida es OpenCode


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  NOTAS DE FUSIÓN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  · Los ítems de VM fibonacci ya completados se marcan [x] según
    el cierre_sesion_fibonacci.html
  · "Instalar Ollama", "claude-mem", "everything-claude-code" vienen
    del perfil_maestro pero no aparecían en session_diff — añadidos
  · "Terminar de configurar i3" viene del perfil_maestro
  · Picom deferido a hardware real (incompatible con VirtualBox GPU)
    — no se lista porque COSMIC reemplaza esa necesidad
  · LazyVim aparece en 3 fuentes — unificado en una sola entrada
  · "Configurar Git en VM" y "Neovim config" vienen de memorias
    de sesiones anteriores donde quedaron pendientes

