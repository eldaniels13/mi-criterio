# 11-10-26 — Energía / hibernación de fibonacci: replanteo (swapfile muerto, logind, S3)

**Fecha de corte:** 2026-10-11 · **Herramienta:** OpenCode (deepseek-flash)
**Lente(s):** P2 principal × P8 (Linux/hardware) · P3 de fondo
**Estado global:** ❄️ pausado — reanudable; plan mínimo aprobado (sin cirugía primero)

---

## 1 · Objetivo y motivación

**Objetivo:** cerrar el endurecimiento de energía de `fibonacci` (Dell Latitude 5400, Arch + COSMIC) y resolver el riesgo de descarga profunda con tapa cerrada (incidente 15-sep: s2idle por días → batería 0 → reset CMOS). Continuación del handoff `inbox/04-10-26_handoff_energia-fibonacci.md` (aquella sesión cerró sobre la vía swapfile).

**Qué pasó en esta sesión:** 1) limpieza de disco completada y medida; 2) la vía swapfile murió **con datos** (contigüidad); 3) blocker nuevo de `systemd-logind` (swapfile bajo `/home`); 4) hallazgo: **S3 `deep` disponible** (nunca probado); 5) plan mínimo aprobado: S3 + test de hibernación al swap de 4 G antes de decidir cualquier shrink; 6) regla global nueva persistida.

| Driver | Detalle |
|---|---|
| Resiliencia | Evitar reproducir el reset CMOS del 15-sep |
| Minimalismo | Regla nueva: "We only add complexity when it resolves a real bottleneck" |

---

## 2 · Estado real verificado al cerrar

Diseñado ≠ medido: nada se reporta como funcionando si no se ejecutó.

| Componente | Estado | Verificado cómo |
|---|---|---|
| Limpieza de `/home` | ✅ 149 G usados / 415 G (38 %) | `df -h` (era 85 % el 04-10-26) |
| Restos Copilot | ✅ borrados (~342 M) | `rm` (eldaniels) + `du -sh ~/.cache` → 12 G |
| `uv` cache (10 G) | 🟡 conservado a propósito | lock de claude-mem (PID 10395 vivo); no usar `--force` |
| Swapfile contiguo en `/home` | 🔴 **muerto con datos** | `e2freefrag`: max free extent 1.97 GiB (idéntico al 04-10, tras liberar 172 G) |
| Swapfile en `/` | 🔴 imposible | `e2freefrag` lv_root: max free extent 578 MiB |
| Blocker `logind` | 🔴 verificado vs systemd v262 | fuente systemd + issue #15354; error textual abajo (§8) |
| S3 `deep` | 🟡 disponible, **no probado** | `cat /sys/power/mem_sleep` → `[s2idle] deep` |
| Hibernación | 🔴 no funciona aún | `CanHibernate` → `"na"` (image_size 12.42 G > swap 4 G) |
| Test S3 / test 4 G | 🔴 no ejecutados | — |
| Regla global "bottleneck" | ✅ persistida | `diff` sin diferencias entre perfil §10 (repo) y `~/.claude/CLAUDE.md` §10 |

**Lo que NO quedó resuelto:** hibernación funcional; decisión 4 G vs 16 G; probar S3; política de tapa (drop-ins).

---

## 3 · Archivos tocados — con ruta verificada

| Ruta | Acción | Qué cambió |
|---|---|---|
| `perfil_maestro_eldaniels_v2.txt` | modificado | §10: regla "We only add complexity…" + sync (Caveman, /caveman-compress, Bloques de comandos) |
| `AGENTS.md` | modificado | sección "Bloques de terminal (copy-paste)" |
| `ToDo_global_eldaniels.md` | modificado | #2 cerrada; #3 replanteada; sección ENERGÍA actualizada |
| `proyectos/P2/COSMIC_setup_custom.md` | modificado | §10.7: pointer en f) + subsección j) (replanteo) |
| `inbox/11-10-26_handoff_energia-fibonacci.md` | creado | este documento |
| `_index.md` | modificado | fila del handoff nuevo en Capa 1 |
| `~/.claude/CLAUDE.md` | modificado (fuera del repo) | espejo §10 idéntico a la fuente |

**Cambios fuera del repo** (servicios, `~/.config`, paquetes): borrado `~/.cache/{copilot,copilot-desktop-gh-2.98.0,github-copilot-git-2.53.0-4}` (lo corrió eldaniels). Sin cambios de servicios ni configs del sistema. Lista de repo sujeta al `git status` de eldaniels (el agente no corre git — AGENTS.md).

---

## 4 · Evaluado y descartado

| Opción / intento | Veredicto | Razón |
|---|---|---|
| Swapfile ≥13 G en `/home` | ❌ | max free extent 1.97 GiB medido 2× (04-10 y 11-10, ya con 172 G liberados) |
| Swapfile en `/` (lv_root) | ❌ | max free extent 578 MiB |
| `dd`/`fallocate`/`e4defrag` | ❌ | sin hueco contiguo donde consolidar |
| Swapfile bajo `/home` + workaround logind | ❌ | innecesario: el swapfile ya estaba muerto por contigüidad |
| `BindReadOnlyPaths=/home/swapfile` con `ProtectHome=yes` | ❌ | inválido por diseño (systemd.exec); la variante `ProtectHome=tmpfs` + bind sí funciona, pero quedó irrelevante |
| Shrink inmediato de `/home` (Plan C) | ⏸️ | pospuesto — primero Fase 1/2 sin cirugía (regla de complejidad mínima) |
| S3 `deep` | 🔶 | disponible y nunca probado; candidato #1 mínimo |

**Suposiciones que resultaron falsas:**
1. "Liberar 172 G crearía un hueco grande" — falso: 81 % del espacio libre quedó en 113 extents de 1–2 G; borrar archivos fragmentados no fusiona huecos en ext4.
2. "Un swapfile contiguo bajo `/home` es una solución estándar" — `logind` (`ProtectHome=yes`) lo veta en systemd; fallback de tapa **silencioso**.
3. "s2idle es la única suspensión disponible" — `deep` (S3) está en `mem_sleep`; nunca se miró.

---

## 5 · Decisiones tomadas

- [x] Swapfile **descartado en este layout** — *porque* contigüidad estructuralmente imposible (medida) y `logind` lo bloquea.
- [x] Orden mínimo: (1) S3 deep, (2) hibernate al `lv_swap` 4 G, (3) shrink solo si la medición lo exige — *porque* regla nueva.
- [x] Regla global "We only add complexity when it resolves a real bottleneck" persistida en fuente + espejo.
- [ ] 4 G vs 16 G (si Fase 2 pasa) — falta que eldaniels entienda el tradeoff a fondo.
- [ ] Delay de tapa (1 h vs 3 h) — pendiente; propuesto 3 h.
- **Punto ciego `[!]`:** reincidencia de "diseñar antes de validar": el plan original (drop-ins, UPower, timer) se construyó alrededor de un swapfile sin validar; esta vez los gates lo atraparon antes de gastar el `dd`.

---

## 6 · Siguientes pasos

1. [ ] **Fase 1 — S3:** `echo deep | sudo tee /sys/power/mem_sleep`; suspender en batería; medir drenaje (vs 0.60 W de s2idle). Si va bien → persistir en `sleep.conf.d` (`MemorySleepMode=deep`).
2. [ ] **Fase 2 — hibernate al `lv_swap` 4 G:** bajar `image_size` (~3 G vía `tmpfiles.d`) + `resume=UUID=edab6744-6fd1-4420-b7dc-946030e22226` en GRUB + `grub-mkconfig` + reboot + `systemctl hibernate` (enchufado, trabajo guardado) → el journal da el tamaño real de la imagen.
3. [ ] **Según Fase 2:** si pasa → drop-ins (logind tapa + `HibernateDelaySec` + UPower `CriticalPowerAction=Hibernate`) + test de tapa con delay corto. Si no → Fase 3: shrink offline `/home`→390 G + `lv_swap2` 16 G + `resume=UUID` (precedido de mover backupGABY).
4. [ ] Explicar/entender el tradeoff 4 G vs 16 G (quedó pedido).

**Bloqueadores:** los tests requieren reboots; `sudo` lo corre eldaniels.
**Riesgo mayor:** que S3 tenga quirks de resume en este hardware — probarlo ANTES de invertir en la política de tapa.

---

## 7 · Regla de oro para quien retome esto

1. El swapfile contiguo está **muerto y medido** — no reintentar `dd`/`fallocate`/`e4defrag` en este layout.
2. Nunca hibernar con swapfile bajo `/home` en systemd: `logind` lo veta (o peor: fallback silencioso a solo-suspend).
3. Orden: S3 deep → hibernate al `lv_swap` 4 G → solo entonces evaluar shrink.
4. En Fase 2, bajar `image_size` o `logind` rechaza ("Not enough swap").

---

## 8 · Datos duros a preservar

```
e2freefrag 11-10-26: lv_home Max. free extent 2064256 KB (1.97 GiB) — 63 % libre, 47791 extents;
  113 extents de 1–2 G concentran el 81 % del espacio libre · lv_root Max. 592352 KB (578 MiB)
df: /home 149G/415G (38 %) · / 23G/49G · ~/.cache 12 G (uv 10 G) · ~/.npm 109 M
mem_sleep: [s2idle] deep · image_size 13336948736 · CanHibernate: na
lv_swap: /dev/dm-2 4G · UUID edab6744-6fd1-4420-b7dc-946030e22226 · swapfree ~3.0 G
LVs vg0: lv_root 50G UUID 9c12f9af-87ae-430c-90c9-02631b5ec7ce · lv_home 422.7G UUID
  abf19510-83dd-4f05-94e4-7428dd198c2f · lv_swap 4G
GRUB cmdline actual (sin resume=): loglevel=3 quiet
  rd.luks.name=cf17e13e-14aa-4ea5-9fe0-807d42e189ae=cryptlvm root=/dev/vg0/lv_root
Error textual del blocker: "Call to Hibernate failed: No such file or directory"
  (systemd issue #15354, cerrado en 2020 sin fix; ProtectHome=yes de systemd-logind)
Referencias: kernel doc swsusp-and-swap-files (resume_offset en unidades PAGE_SIZE) ·
  ArchWiki Power management/Suspend and hibernate ("No such file or directory")
Limpieza sesión: /home 85→38 %; borrados ~/.cache/copilot* (342 M), MX-23.6_386.iso,
  cachés spotify/firefox/thunderbird/huggingface/npm
```

---

## 9 · Destino sugerido

**Doc canónico:** `proyectos/P2/COSMIC_setup_custom.md` §10.7 — **ya actualizado** (j + pointer en f).
**Actualiza `perfil_maestro`:** ya hecho (regla §10). No requiere más.
**Código a extraer:** no.
**Insight cross-lens:** P2 × P8 — un límite del filesystem (contigüidad ext4) y un sandbox de systemd decidieron el diseño de energía; el camino mínimo resultó ser un estado ACPI (S3) disponible desde el día uno sin evaluar.
