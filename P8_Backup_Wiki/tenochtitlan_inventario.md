# tenochtitlan — inventario del disco de backup

> Documento canónico de referencia. Propósito: no volver a investigar lo que ya se sabe.
> Snapshot: **2026-12-12**. Regla de privacidad: usar `FAM-32` (sin apellidos) y no describir
> nombres de terceros; este repo es público.

## 1 · Identidad del disco

| Dato | Valor |
|---|---|
| Disco | Kingston NV3 500 GB M.2 NVMe en carcasa USB-C |
| Filesystem | NTFS · label `tenochtitlan` |
| UUID | `7C6AE8D96AE890E6` |
| Capacidad | ~470 GiB (47 % usado · 252 GB libres a 2026-12-12) |
| Dispositivo | `/dev/sdc` (NO asumir: cambia con el orden de conexión) |
| Montaje | `/run/media/eldaniels/tenochtitlan` (on-demand COSMIC o `safe-mount tenochtitlan`) |

**No se auto-monta.** Al conectar hay que montarla (abrir COSMIC Files o `safe-mount`). El
comando `safe-mount` (v2, `~/.local/bin`) monta por etiqueta/subcadena.

## 2 · Contenido (top-level)

| Ruta | Tamaño | Qué es |
|---|---|---|
| `backup_critico.vc` | 161 GB (150 GiB) | Contenedor VeraCrypt de fibonacci (Capa A) |
| `backupGABY/` | 61 GB · ~18 k archivos | Backup **deduplicado** de la laptop de Gaby |
| `backupFRIDA/` | 3.4 GB | Entregable consolidado de FAM-32 (ver §4) |
| `scripts_rojita/` | 192 KB | Scripts de restauración de Gaby |
| `VeraCrypt_Linux_Montaje.txt` | — | Nota de montaje (STALE, ver §3) |

**Borrados 2026-12-12** (espacio recuperado): raw PhotoRec de FAM-32 (21 GB),
`~/Documents/backupGABY` (68 GB, deduplicado verificado 100 % redundante),
`backupFRIDA-recuperacion` (9.1 MB) y restos `photorec.*` del home.

## 3 · Contenedor VeraCrypt (fibonacci)

- Archivo `backup_critico.vc` montado como loop → `/run/media/veracrypt1` (label `backup`,
  NTFS, ~91 GB libres dentro).
- Dentro: `fibonacci/` (receta + home + sistema.tar.gz), `AppData_Roaming/`,
  `arch-setup-backup/`, `Galerías/`, `MATLAB/`, `Música/`, `OneDrive - ITESO/`, etc.
- **Refresco 2026-12-12**: `fibonacci/` regenerado y verificado — 26 905 archivos
  íntegros, 8.9 GB (`respaldar-fibonacci --verificar` limpio).
- Montar (a confirmar el path del `.vc`):
  `sudo veracrypt --text --mount /run/media/eldaniels/tenochtitlan/backup_critico.vc /run/media/veracrypt1`
- Desmontar: `veracrypt --text --dismount`.
- ⚠️ `VeraCrypt_Linux_Montaje.txt` está **desactualizado** (referencia `/dev/sdb1`, un setup
  viejo de volumen-en-partición, no el contenedor-archivo actual).

## 4 · FAM-32 (recuperación) — veredicto, no re-investigar

- **Origen**: laptop de FAM-32 (Lenovo IdeaPad 330S, hostname `estrella-roja`). El respaldo se
  corrompió al moverlo con Ctrl+X vía USB y luego instalar Zorin OS (borró Windows).
- **Sesión forense**: opencode `ses_f113b898…` (29-sep → 10-oct). PhotoRec escaneó `/home`
  completo (4 h 34 m, 441 060 archivos).
- **Lista de FAM-32** (`lista_estrella-roja.md`): 317 con contenido / 720 perdidos (0 bytes).
- **Entregable**: `backupFRIDA/backupFRIDA_recup.zip` — 47 entradas · 8.19 MB ·
  sha256 `91c857da79c9721467fb0d8bb4655962fa4980fc5136ebf658ecb1827c5592bb`.
  6 documentos confirmados + 1 posible; 305 `_POR_CONFIRMAR` descartados como falsos positivos.
- **Residuo único** (12-dic): 7 630 documentos únicos no entregados, 3.4 GiB, en
  `backupFRIDA/residual/`. Verificado byte-idéntico al raw.
- **Pendiente histórico**: FAM-32 nunca mandó la lista v4 (por eso el residuo se conserva).

Estructura de `backupFRIDA/`:
```
backupFRIDA/
├── backupFRIDA_recup.zip    ← entregable
├── residual/                ← 7 630 docs únicos (red de seguridad)
├── lista_estrella-roja.md   ← lista de FAM-32
├── scripts/                 ← pausar/reanudar/offload/script_frida*.sh
└── checkpoint/              ← photorec.ses/log + README_pausa.txt
```

## 5 · GABY — estado

- **Origen**: Acer Aspire One D270 (Windows 7 Starter), laptop de familiar.
- **Deduplicación** (2026-09-07, czkawka, hash BLAKE3): 2 592 grupos; 3 570+ archivos movidos
  a cuarentena. `RESPALDO-MGCS/` pasó de 18 315 → 14 745 archivos sin perder contenido.
- **Verificación de manifiesto** (12-dic): cuarentena 4 104 archivos / 7.56 GiB → **0 únicos**
  (100 % redundante; cada archivo tiene gemelo byte-idéntico en el árbol conservado).
- tenochtitlan tiene la copia deduplicada (61 GB); faltaban ~36 archivos reales
  (3 `Del derecho y del reves*` + metadata de integridad).
- Local: `~/Documents/backupGABY` borrado el 12-dic (68 GB liberados); la copia
  deduplicada vive en tenochtitlan.

## 6 · Advertencias y convenciones

- NTFS: sin permisos POSIX ni hardlinks confiables; la integridad se verifica por **hash**
  (manifiestos + `sha256`), no por metadatos.
- **PII en claro** (decisión tomada): GABY y FAM-32 van sin cifrar; solo fibonacci va en
  VeraCrypt.
- El raw/residuo de FAM-32 contiene **nombres de terceros** (contexto médico): mantener privado,
  jamás al repo público.
- No mover `backup_critico.vc` mientras esté montado.
- El repo público NO debe contener: la lista de FAM-32 (tiene apellidos), ni nombres de
  terceros. Usar `FAM-32` / `[redactado]`.
