# 05-12-26 — Cuelgue duro #5: watchdog auto-reboot validado post-mitigación

**Lente(s):** P2

## Qué

Quinto cuelgue duro de plataforma (05-12 13:02:23). El kernel murió sin log (última línea: poll ollama 13:02:23). El watchdog `intel_oc_wdt` (30 s, activado esa misma mañana) disparó ~30 s después → reboot automático 13:03:30 (67 s total). fsck recuperó journal + limpió inodo huérfano uid=0 (225951 B). NO fue SysRq-B (no hay sysrq en journal). Las 3 medidas inmediatas (microcódigo 0x100, deep persistido, watchdog 30 s) estaban vigentes; ninguna previno el cuelgue, el watchdog lo contuvo. Límite de carga 80 % ([Custom]) también vigente (78 %, Not charging). BIOS intacto verificado 05-12 (bloque 4): Custom/Disabled/50/80. Violación del 30-11 fue override temporal del EC tras colapso de gauge del 29-11 (relearn); pila CMOS descartada.

## Por qué me sirve

Valida el watchdog como red de seguridad en incidente real. Confirma que el microcódigo no fue suficiente por sí solo. Establece el patrón: cuelgue duro de plataforma, sin errores previos de kernel, sin relación con compositor. Próximo paso: `i915.enable_psr=0` (una variable) o memtest86+ una noche.

## Fuente

journalctl boots -1 y 0 del 05-12-26; ToDo "CUELGUE DURO DE PLATAFORMA" sección actualizada.
