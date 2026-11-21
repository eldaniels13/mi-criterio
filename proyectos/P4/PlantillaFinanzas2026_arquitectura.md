# PlantillaFinanzas2026.xlsx — arquitectura, decisiones e historial

> **Documento único.** Consolida `inbox/04-07-26_audit_finanzas2026.md` y
> `inbox/04-07-26_sesion_diseno_finanzas.md` (jul 2026) más la sesión de conciliación
> del 10-ago-2026. Actualizar **en su sitio**, no crear documentos nuevos por sesión.
>
> **Privacidad:** este doc no contiene cifras, saldos, ni nombres de instituciones
> financieras. Las cuentas se refieren por su posición (`Saldos!B31`, `B32`…) o como
> `Cuenta-A`, `Cuenta-B`. El mapeo real vive **solo** en el `.xlsx`, que **desde
> 16-sep-2026 vive fuera del repo** en
> `~/Documents/Dineros/Finanzas-Personales/PlantillaFinanzas2026.xlsx` (antes estaba
> gitignored dentro de `proyectos/P4/`; se sacó del árbol del repo por completo como
> defensa en profundidad — `mi-criterio` es un repo pensado para pastear en
> conversaciones de IA, no debe alojar cifras reales ni siquiera protegidas por
> gitignore). Este archivo `.md` sí se versiona.
>
> **Para retomar con cualquier IA:** este `.md` + el `.xlsx` son suficientes. El `.md`
> explica el modelo, los invariantes y el porqué de cada decisión; el `.xlsx` aporta
> los nombres y las cifras. No hace falta precargar más contexto. Historial de
> sesiones adicional (no necesario, pero disponible): ver §9.

---

## 1. Qué es

Libro de finanzas personales en LibreOffice Calc. Registro manual de todos los
movimientos de dinero desde ene-2026, con conciliación contra los saldos reales que
eldaniels ve en las apps de sus bancos.

No es un proyecto de software. La hoja **es** el producto; los scripts solo la auditan.

**Hojas:** `Transacciones` · `Saldos` · `Inversiones` · `Dashboard` · `Listas`

---

## 2. Protocolo de trabajo (leer antes de tocar el archivo)

1. **Cerrar LibreOffice antes de escribir** (con openpyxl o con UNO). Si existe un
   `.~lock…#`, el archivo está abierto y escribir encima lo corrompe.
2. **Respaldar antes de editar**, en la misma carpeta del archivo (fuera del repo):
   `~/Documents/Dineros/Finanzas-Personales/PlantillaFinanzas2026.bak-AAAAMMDD_HHMM.xlsx`
3. **Parchear en vivo, nunca regenerar.** Hay datos reales tecleados a mano; ningún
   script debe reconstruir el libro desde cero.
4. **Escribir con LibreOffice (UNO), no con openpyxl.** Medido el 20-nov-2026: un
   round-trip de openpyxl pierde `xl/charts/style*.xml` y `colors*.xml`, reescribe los
   drawings y mueve los comentarios. openpyxl sirve para **leer** y para el auditor;
   para guardar, LibreOffice es el dueño del formato y además recalcula.
5. **openpyxl escribe fórmulas pero no las evalúa.** Al leer con `data_only=True`
   devuelve el último valor cacheado — `None` para fórmulas recién escritas. El auditor
   falla cerrado si detecta fórmulas sin caché en `D`/`E`.
6. **La herramienta edita solo lo técnico**: fórmulas, referencias, dropdowns, formato
   condicional, named ranges. **Nunca inventa ni modifica montos, fechas o
   descripciones reales** — esos los captura eldaniels a mano.
7. **Principio no negociable: no inventar nada.** Un hueco sin explicar se marca como
   hueco. No se cierra con un ajuste de conciliación salvo autorización explícita.
8. **`insert_rows` en `Saldos` desplaza TODO lo que está debajo**, no solo el bloque
   donde se inserta. Categorías (§3), el bloque de cuentas con el invariante `G` (§4) y
   el formato condicional del semáforo (rangos `G31:G41`/`G42`, ver §6 clase #9) usan
   auto-referencias por número de fila que openpyxl **no ajusta solo**. Cualquier
   inserción de fila debe reescribir a mano esas auto-referencias en todo lo que quedó
   debajo, y también los rangos de formato condicional (`ws.conditional_formatting`).
   Verificar siempre recalculando en LibreOffice y comparando `G` cuenta por cuenta
   contra un backup pre-edición antes de confirmar que el invariante sigue intacto.
9. `proyectos/P4/audit_finanzas.py` es el auditor. Solo lectura, versionado, sin
   nombres de institución (los lee del `.xlsx`). Acepta una ruta opcional para auditar
   un backup y devuelve `0` si todo cuadra, `1` si hay hallazgos, `2` si no pudo leer.

---

## 3. Modelo de datos

### `Transacciones` — una fila por movimiento físico

| Col | Campo | Notas |
|---|---|---|
| A | `Monto` | Siempre positivo. El signo lo da `Tipo`. |
| B | `Tipo` | `Ingreso` · `Egreso` · `Transferencia` |
| C | `Categoria` | Dropdown dependiente de `Tipo` (named ranges `CatIngreso`/`CatEgreso`/`CatTrans`) |
| D | `Tarjeta` | Cuenta. En transferencias, código compuesto `Origen->Destino` |
| E | `Fecha` | Formato `DD-MM-YY` |
| F | `Descripción` | Texto libre |

**Principio de diseño (explícito y defendido):** *un movimiento físico es exactamente
un renglón.* Las columnas `Mes`, `Año` y `Semana` se eliminaron — eran derivables de
`Fecha` y el Dashboard las obtendrá por agrupamiento automático de tabla dinámica.

### `Saldos` (antes `Catalogos`, renombrada 10-ago-2026)

Una fila por cuenta desde la 31 (desde 16-sep-2026; era desde la 30 antes de insertar
la categoría `TME-Viaticos` en B21 — ver §6 clase #9). Encabezados en la fila 30.

| Col | Campo | Origen |
|---|---|---|
| C | Balance calculado | Fórmula (ver §4) |
| D | Saldo inicial | Dinero anterior a 2026 **únicamente** |
| E | Rendimientos | **Manual** — lo que la app del banco reporta como interés |
| F | Balance real actual | **Manual** — la verdad, tecleada desde la app |
| G | Diferencia | `=ROUND(C−F,2)` — debe ser 0 |

Filas 43-45: leyenda del semáforo. Fila 42: dinero total
(`=ROUND(SUM(F31:F41),2)`, sin nombre en `B`).

---

## 4. El invariante de conciliación (el corazón del libro)

```
C = D + Σ Ingresos − Σ Egresos + E + Σ transferencias_entrantes − Σ transferencias_salientes
G = ROUND(C − F, 2)   →   debe ser 0
```

**Semáforo en `G31:G41`:**

| Color | Condición | Diagnóstico |
|---|---|---|
| 🟢 Verde | `G = 0` | La cuenta cuadra con el banco |
| 🔴 Rojo claro | `G > 0` | El libro cree que hay **más** dinero del que existe → falta registrar un egreso, o hay un ingreso/transferencia duplicado |
| 🔴 Rojo fuerte | `G < 0` | El libro cree que hay **menos** dinero del que existe → falta registrar un ingreso o rendimiento, o hay un egreso duplicado |

Cualquier rojo es error de registro. La meta permanente es toda la columna en verde.
Explicación completa en el comentario de `Saldos!G30`.

**`G42` es la excepción semántica:** no es un descuadre sino `=ROUND(SUM(F31:F41),2)`,
el dinero total. Verde si es positivo, rojo fuerte si es negativo (deber más de lo que
se tiene = problema crítico).

**Descuadres abiertos al 20-nov-2026 (residuales, ya con las transferencias
normalizadas):** `Uala` y `Mercado Pago` quedan por debajo de un movimiento típico
(centavos y decenas); `Nu` queda por encima, señal de un egreso faltante o un ingreso
duplicado. Nada de ese orden de magnitud se explica por las herramientas: es captura
pendiente de eldaniels. `BBVA` cerró con la normalización de las 9 transferencias (§6
clase #1). Las cifras exactas las imprime `audit_finanzas.py`; no se versionan.

### Por qué `E` (rendimientos) es manual y debe seguir siéndolo

Se propuso calcular los rendimientos con fórmulas de interés compuesto, alimentadas
por las tasas de cada banco y la trayectoria de la tasa de referencia de Banxico.
**Se descartó, y la razón importa:**

> Los bancos capitalizan diario con su propio redondeo, cambian tasa sin avisar y
> aplican retención de ISR. Cualquier modelo de tasa da un número *parecido* pero
> nunca *igual*, y eso rompería el invariante `G = 0`.

En cambio, teclear lo que la app reporta hace que `G = 0` funcione como **doble
verificación**: valida el registro de movimientos *y* que el rendimiento observado
coincida con el esperado. El rendimiento se deriva por resta, exacto, sin modelar nada.

Corolario útil: la *tasa implícita* (`rendimiento ÷ capital × 365/días`) mide sola la
caída de tasas de Banxico sin necesidad de investigarla. Pendiente de agregar a
`Inversiones`.

### Regla del saldo inicial

**`D` contiene únicamente dinero anterior a 2026.** Si una fila de `Transacciones`
de 2026 aporta ese capital, ponerlo también en `D` lo cuenta dos veces. Esta fue la
causa de dos descuadres reales (§6). Excepción legítima: una inversión hecha en 2025
que no tiene fila en este libro — ahí `D` es su saldo de apertura al 01-01-26.

---

## 5. Modelo de transferencias

`Tipo = "Transferencia"` y la columna `Tarjeta` recibe el código compuesto
`Cuenta-A->Cuenta-B` desde un dropdown (named range `TransCodes` en `Listas`, con
todas las permutaciones más `Cuenta Externa`).

```
Interna         (A->B)               A −monto, B +monto.  Total sin cambio.
Entrada externa (Cuenta Externa->A)  A +monto.            Total sube.
Salida externa  (A->Cuenta Externa)  A −monto.            Total baja.
```

Las fórmulas usan comodín:
`SUMIFS(…, Tarjeta, "*->"&cuenta)` = entradas · `SUMIFS(…, Tarjeta, cuenta&"->*")` = salidas.

**Por qué código compuesto en vez de dos columnas `Origen`/`Destino`:** dos columnas
nuevas desplazaban las existentes y obligaban a dos lookups en vez de un parseo. El
código compuesto logra lo mismo con menos superficie de cambio y funciona igual en
móvil (dropdown nativo, sin texto libre).

**Riesgo conocido y aceptado:** una transferencia escrita sin `->` es **ignorada en
silencio** por el comodín — la hoja miente sin avisar. `audit_finanzas.py` detecta
ese caso (incluida la flecha tipográfica `→`, que se cuela al teclear a mano) y las
transferencias hacia cuentas no dadas de alta.

Desde 20-nov-2026 `TransCodes` se genera como **todas** las permutaciones de las 11
cuentas más `Cuenta Externa` (132 códigos, `Listas!B2:B133`). Antes era una lista
parcial: al no incluir `Mercado Pago`, el dropdown no lo ofrecía y la transferencia se
tecleaba a mano — que es exactamente cómo nacieron las 9 mal formadas.

**Mejora pendiente (aprobada, no construida):** migrar a columnas `Origen` + `Destino`
con validación por dropdown contra la lista de cuentas. Elimina el riesgo de typo y
el matching por comodín. Requiere reescribir las fórmulas de `Saldos`.

---

## 6. Clases de error encontradas (catálogo de diagnóstico)

Cada una causó un descuadre real. Sirven como checklist cuando `G ≠ 0`.

| # | Clase | Síntoma | Cómo se detecta |
|---|---|---|---|
| 1 | Transferencia sin `->` (o con `→`) | Desaparece de ambos lados | `audit_finanzas.py` |
| 2 | Doble registro por método antiguo | Un movimiento anotado como "desde X" *y* "a Y", ambos convertidos a formato flecha | Buscar mismo monto + misma fecha entre dos cuentas |
| 3 | Sub-cuenta fantasma | El padre parece retener dinero que ya movió a un instrumento no dado de alta | Transferencia hacia cuenta inexistente |
| 4 | Saldo inicial duplicado | `D` incluye capital que también entra por una fila de 2026 | Comparar `D` contra las transferencias de entrada |
| 5 | Origen mal atribuido | Transferencia marcada desde el padre cuando salió de la sub-cuenta | Solo por memoria del usuario / app |
| 6 | Match parcial de nombre | Una cuenta absorbe los movimientos de su sub-cuenta (`X` capturando `X Plus`) | Usar comparación exacta, nunca `in` |
| 7 | Residuo de punto flotante | `G` se ve como 0 pero vale ~1e-12, el semáforo lo pinta rojo | Resuelto en la raíz con `ROUND(…,2)` |
| 8 | Columna `E` mal cableada | Solo una fila sumaba `E` en su fórmula `C` | Comparar las fórmulas `C` entre filas |
| 9 | `insert_rows` desfasa autoreferencias | Tras insertar una fila en `Saldos`, cada cuenta debajo calcula con los datos de la cuenta anterior (off-by-one) | Comparar `G` cuenta por cuenta contra un backup pre-edición tras cualquier inserción de fila |
| 10 | Cuenta sin alta en `Listas!Cuentas` | El dropdown no la ofrece, la fila se teclea libre y termina mal formada (caso `Mercado Pago`, 20-nov-2026) | `audit_finanzas.py`: cuentas con movimientos que no están en el dropdown y códigos usados fuera de `TransCodes` |

**Errores históricos ya cerrados (jul-2026):** Dashboard con `#ref!` por funciones
localizadas de LibreOffice (`si.error`, `sumar.si.conjunto`) que no migran al guardar
como `.xlsx`; Dashboard filtrando `"Gasto"` cuando los datos dicen `"Egreso"`;
categorías fantasma sin match; promedio mensual mal calculado con `#DIV/0!` en enero;
named range multi-área que `INDIRECT` no resuelve; fecha reordenada a mm-dd por
formato US + configuración regional en inglés.

---

## 7. Estado al 10-ago-2026 (ver actualizaciones 16-sep y 20-nov más abajo)

- **Conciliación cerrada** (al 10-ago). Las 9 cuentas con saldo real conocido daban `G = 0`.
- `Catalogos` renombrada a `Saldos` (27 fórmulas y 4 named ranges actualizados).
- Semáforo y leyenda funcionando; `G42` (dinero total) con su propia regla de signo.
- Efectivo **deliberadamente fuera del control**: el volumen es bajo y difícil de
  rastrear, así que el dinero que sale a efectivo se considera gastado en el momento.
  Sus filas históricas se conservan como registro; su balance se ignora (`C = 0`).
- `audit_finanzas.py` reescrito: sin nombres de institución, detecta transferencias
  malformadas y cuentas huérfanas, deriva la lista de cuentas del propio libro.

### Pendientes

1. **Dashboard** — siguiente etapa. Ver `contexto_dashboard_claude_web.md`.
2. Borrar el bloque `Saldos!A1:D28` (KPIs que pertenecen al Dashboard) **después** de
   verificar que el Dashboard reproduce esas métricas. Mapeo de migración acordado
   (16-sep-2026), sin construir aún:
   - Gasto por categoría (hoy `Saldos!B2:B21` + totales `C`/`D`) → gráfico de **pastel**
     (distribución del mes) + tabla dinámica filtrable por periodo y categoría.
   - Evolución del ahorro en el tiempo → gráfico de **línea**.
   - Fijo vs Variable (named ranges `Fijo`/`Variable`, existen sin usar, ver pendiente 6)
     → gráfico de **barras** apiladas.
   - KPIs (Ingreso/Egreso/Ahorro/Saldo líquido) → tarjetas. Detalle completo de cómo
     construir todo esto (pivots, agrupamiento por fecha, slicers, gráfico conectado) ya
     está en `contexto_dashboard_claude_web.md` — no duplicar aquí.
3. `Inversiones`: agregar columna de tasa implícita; incorporar todos los instrumentos.
4. Migrar `Tarjeta` a `Origen` + `Destino` con dropdown (§5).
5. Migrar los saldos iniciales (hoy sumas manuales embebidas en la fórmula, tipo
   `=1234+56+78`) a un log de ajustes con fecha y motivo, más auditable.
6. Formalizar Fijo vs Variable por categoría (los named ranges existen, sin usar).
7. Categorizar las filas con `Categoria` vacía.
8. Configuración regional de LibreOffice a español (México) para que el tecleo de
   fecha no reordene día/mes.
9. Resolver los descuadres abiertos en `BBVA` (`G=200`) y `Nu` (`G=-25243.19`) — ver §4.
   *Actualizado 20-nov-2026: BBVA cerrado; quedan los residuales de §4.*
10. Terminar la fila 782 de `Transacciones` (tiene `Monto` y `Tipo`, le faltan fecha y
    cuenta). Mientras no se complete, el auditor la reporta como fila parcial.
11. `Saldos!C49` (`RESUMEN GASTO REAL`) dice `=C46-C47` con `C46` vacío: da un ingreso
    negativo, no un gasto. Definir qué debe mostrar el bloque (¿ahorro `C47-C48`?) antes
    de tocarlo.

### Actualización 16-sep-2026

- Archivo movido fuera del repo: ver §8 (nueva ubicación).
- Categoría nueva `TME-Viaticos` añadida a `CatEgreso` (ahora `Saldos!$B$2:$B$21`), con
  sus fórmulas de total/promedio igual que las demás categorías. Motivo: gasto TME que
  no encaja en ninguna categoría existente (ej. paquetería). Los gastos TME que sí
  encajan en una categoría existente (gasolina/uber → `transporte`, teléfono →
  `internet/movil`) se quedaron o se movieron a esa categoría — no todo lo relacionado a
  TME es automáticamente `TME-Viaticos`.
- `TransCodes` (`Listas!$B$2:$B$75`) ganó `Nu Turbo->Nu` y `Nu Cajita->Nu` para poder
  registrar movimientos entre esas sub-cuentas de inversión y `Nu`.
- Se encontró y corrigió la clase de error #9 (§6): insertar la fila de la categoría
  nueva desplazó también el bloque de cuentas (§4) y el formato condicional del
  semáforo sin ajustar sus autoreferencias. Corregido y verificado recalculando en
  LibreOffice contra un backup pre-edición — ninguna cuenta cambió de `G` salvo por el
  desfase de numeración de fila.

### Actualización 20-nov-2026

- **9 transferencias normalizadas** en `Transacciones!D` (filas 621, 716, 721, 724, 748,
  754 y 766-768): 6 traían flecha `→` y 3 no traían `->`. En las tres últimas el destino
  (`Nu`) se tomó de la descripción de la propia fila; no se inventó nada. Efecto: `BBVA`
  cerró a `G=0`.
- **`Mercado Pago` dado de alta**: `Listas!A10`, con `Cuentas = Listas!$A$2:$A$10`. Ese
  hueco era la causa raíz de la clase #10 (§6): sin dropdown, el código se teclea a mano.
- **`TransCodes` regenerado**: 132 permutaciones de las 11 cuentas más `Cuenta Externa`
  (`Listas!$B$2:$B$133`), generadas por script, no a mano.
- **`audit_finanzas.py` reescrito** con foco en estabilidad: ruta nueva con override por
  argumento, cabecera localizada por texto (no por número de fila), cálculo fiel a
  `SUMIFS` (solo `->` literal), cuentas con `C` fijo (`efectivo`) fuera del invariante,
  chequeo de caché de fórmulas, detección de flechas tipográficas y de cuentas/códigos
  fuera de los dropdowns, códigos de salida 0/1/2. Sin dependencias nuevas.
- **Escritura con UNO**, no openpyxl: se midió que openpyxl pierde `style`/`colors` de
  los charts y mueve los comentarios (§2.4). Respaldo pre-edición:
  `PlantillaFinanzas2026.bak-20261120_2328.xlsx`.
- Al recalcular, el `Dashboard` pasó de `#ref!` a `#VALUE!` (sigue roto) y `C49` mostró
  su bug real (ver pendiente 11).

---

## 8. Soberanía de datos

- Cifras, transacciones, saldos y nombres de institución viven **exclusivamente** en el
  `.xlsx`, que desde 16-sep-2026 vive **fuera del repo**:
  `~/Documents/Dineros/Finanzas-Personales/PlantillaFinanzas2026.xlsx`. Antes estaba
  gitignored dentro de `proyectos/P4/` (`.gitignore:139`); se sacó del árbol del repo
  por completo — `mi-criterio` es un repo pensado para pastear en conversaciones de IA,
  no debe alojar cifras reales ni protegidas solo por gitignore.
- Los respaldos van en la misma carpeta: `~/Documents/Dineros/Finanzas-Personales/`.
- Este documento y `audit_finanzas.py` sí se versionan, y deben permanecer libres de
  información sensible o rastreable. Antes de commitear, verificar que no se colaron
  nombres de banco ni montos.
- Sin sincronización a la nube sin consentimiento explícito.

---

## 9. Memoria entre sesiones

Este documento es la fuente canónica y basta por sí solo (ver nota al inicio). Además
existe bitácora complementaria, útil pero no necesaria para retomar el trabajo:

- **Memory file de Claude Code:**
  `~/.claude/projects/-home-eldaniels-Codes-mi-criterio/memory/project_plantilla_finanzas_2026.md`
  (indexado en `MEMORY.md` del mismo directorio). Resume el modelo y el invariante en
  forma compacta, pensado para cargarse automáticamente al inicio de sesión.
- **Historial de sesiones vía claude-mem:** buscar con el skill `mem-search`
  (`search(query="PlantillaFinanzas", project="mi-criterio")` o `"Saldos"`,
  `"reconciliación"`, `"TME"`) para encontrar sesiones pasadas de trabajo en este
  archivo y su razonamiento, con IDs de observación fechados.

Ninguno de los dos sustituye a este `.md` — son bitácora de proceso, no la
especificación. Si algo en la memoria contradice este documento, este documento manda;
la memoria puede estar desactualizada.
