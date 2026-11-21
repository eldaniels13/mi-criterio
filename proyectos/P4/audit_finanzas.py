#!/usr/bin/env python3
"""Auditoría de conciliación de `PlantillaFinanzas2026.xlsx`.

Comprueba, sin escribir en el libro, que cada cuenta de la hoja `Saldos` cumple:

    C = D + ingresos - egresos + rendimientos + transferencias_entrantes
          - transferencias_salientes
    G = ROUND(C - F, 2) = 0        (F = saldo real tecleado desde la app)

Un G distinto de cero es siempre un error de registro:
    G > 0  el libro cree que hay más dinero del que existe
           (falta un egreso, o hay un ingreso/transferencia duplicado)
    G < 0  el libro cree que hay menos dinero del que existe
           (falta un ingreso o rendimiento, o hay un egreso duplicado)

También detecta las formas en que un movimiento se pierde en silencio:
transferencias sin `->` o con flecha tipográfica (`→`), movimientos en cuentas
que no existen en `Saldos`, y cuentas o códigos que faltan en los dropdowns de
`Listas`. Reporta, no corrige: el libro lo edita eldaniels.

El cálculo reproduce la semántica exacta de `SUMIFS`: solo el `->` literal mueve
dinero. Una flecha tipográfica es un hallazgo, no una transferencia — así la
tabla coincide con lo que muestra el libro. Las cuentas con `C` constante
(`efectivo`, fuera del invariante a propósito) y las que no tienen saldo real
tecleado en `F` quedan fuera del veredicto.

`openpyxl` no evalúa fórmulas: `D` y `E` se leen de la caché que dejó LibreOffice
al guardar. Si hay fórmulas sin recalcular, el script falla cerrado en vez de
reportar cifras falsas — abrir y guardar el libro en LibreOffice lo resuelve.

Uso:
    python3 audit_finanzas.py [RUTA.xlsx]

Sin argumento audita el libro real; con argumento, un backup (protocolo:
respaldar antes de editar y comparar contra el respaldo).

Códigos de salida: 0 todo cuadra · 1 hay hallazgos · 2 no se pudo auditar.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

from openpyxl import load_workbook

RUTA_POR_DEFECTO = (
    Path.home()
    / "Documents"
    / "Dineros"
    / "Finanzas-Personales"
    / "PlantillaFinanzas2026.xlsx"
)
HOJA_SALDOS = "Saldos"
HOJA_TRANS = "Transacciones"
HOJA_LISTAS = "Listas"
SELLO_ENCABEZADO = "Balance calculado"
TOLERANCIA = 0.01

TIPOS = ("Ingreso", "Egreso", "Transferencia")
# Flechas que se cuelan al teclear a mano. El SUMIFS solo entiende '->'.
FLECHAS = ("→", "⟶", "➔", "➜", "⇒", "=>", "-->", "—>", "–>")


class ErrorLibro(Exception):
    """El libro no se puede auditar: falta, está corrupto o no tiene caché."""


# --------------------------------------------------------------------------- #
# Lectura
# --------------------------------------------------------------------------- #

def _texto(valor) -> str:
    return valor.strip() if isinstance(valor, str) else ""


def _numero(valor) -> float | None:
    if isinstance(valor, (int, float)) and not isinstance(valor, bool):
        return float(valor)
    return None


def _vacia(valor) -> bool:
    return valor is None or (isinstance(valor, str) and not valor.strip())


def _fila_encabezado(hoja) -> int:
    """Busca el encabezado por texto, no por número: insertar filas arriba no lo rompe."""
    for fila in range(1, hoja.max_row + 1):
        if _texto(hoja[f"C{fila}"].value) == SELLO_ENCABEZADO:
            return fila
    raise ErrorLibro(
        f"no encuentro el encabezado '{SELLO_ENCABEZADO}' en {HOJA_SALDOS}!C"
    )


def _sin_cache(calc, crudo, filas, columnas) -> list[str]:
    """Celdas que son fórmula en el archivo pero no tienen valor cacheado."""
    return [
        f"{col}{fila}"
        for fila in filas
        for col in columnas
        if isinstance(crudo[f"{col}{fila}"].value, str)
        and crudo[f"{col}{fila}"].value.startswith("=")
        and calc[f"{col}{fila}"].value is None
    ]


def _leer_cuentas(calc, crudo):
    encabezado = _fila_encabezado(calc)
    cuentas = []
    for fila in range(encabezado + 1, calc.max_row + 1):
        nombre = _texto(calc[f"B{fila}"].value)
        real = _numero(calc[f"F{fila}"].value)
        if not nombre or real is None:
            continue  # leyenda, fila de total, o cuenta sin saldo real
        if _texto(calc[f"D{fila}"].value) and _numero(calc[f"D{fila}"].value) is None:
            continue  # fila de notas (p. ej. deudas), no de cuenta
        c_bruto = crudo[f"C{fila}"].value
        cuentas.append(
            {
                "fila": fila,
                "nombre": nombre,
                "inicial": _numero(calc[f"D{fila}"].value) or 0.0,
                "rendim": _numero(calc[f"E{fila}"].value) or 0.0,
                "real": real,
                "calculado_libro": _numero(calc[f"C{fila}"].value),
                # C fijo = cuenta deliberadamente fuera del invariante (efectivo).
                "c_formula": isinstance(c_bruto, str) and c_bruto.startswith("="),
            }
        )
    if not cuentas:
        raise ErrorLibro(f"{HOJA_SALDOS} no tiene cuentas con saldo real en F")
    sin_cache = _sin_cache(calc, crudo, [c["fila"] for c in cuentas], ("D", "E"))
    if sin_cache:
        raise ErrorLibro(
            "fórmulas sin valor cacheado en "
            + ", ".join(sin_cache[:5])
            + ("…" if len(sin_cache) > 5 else "")
            + " — abrir y guardar el libro en LibreOffice antes de auditar"
        )
    return cuentas


def _separar(codigo: str):
    """(origen, destino) solo si el código trae '->' literal: es lo que ve SUMIFS."""
    if "->" not in codigo:
        return None
    partes = [parte.strip() for parte in codigo.split("->")]
    if len(partes) != 2 or not all(partes):
        return None
    return partes[0], partes[1]


def _sugerencia(codigo: str) -> str | None:
    """Código corregido a partir de las flechas tipográficas, o None si no se puede."""
    normal = codigo
    for flecha in FLECHAS:
        normal = normal.replace(flecha, "->")
    partes = [parte.strip() for parte in normal.split("->")]
    if len(partes) != 2 or not all(partes) or normal == codigo:
        return None
    return f"{partes[0]}->{partes[1]}"


def _leer_movimientos(hoja):
    movimientos, incompletas = [], []
    for fila in range(2, hoja.max_row + 1):
        if all(_vacia(hoja[f"{col}{fila}"].value) for col in "ABCDEF"):
            continue
        monto = _numero(hoja[f"A{fila}"].value)
        tipo = _texto(hoja[f"B{fila}"].value)
        cuenta = _texto(hoja[f"D{fila}"].value)
        if monto is None or not tipo or not cuenta:
            incompletas.append(fila)
            continue
        par = _separar(cuenta) if tipo == "Transferencia" else None
        movimientos.append(
            {
                "fila": fila,
                "monto": monto,
                "tipo": tipo,
                "cuenta": cuenta,
                "par": par,
                "sugerencia": (
                    _sugerencia(cuenta)
                    if tipo == "Transferencia" and par is None
                    else None
                ),
            }
        )
    return movimientos, incompletas


def _leer_listas(hoja):
    return {
        "cuentas": [c for c in (_texto(hoja[f"A{f}"].value) for f in range(2, hoja.max_row + 1)) if c],
        "codigos": [c for c in (_texto(hoja[f"B{f}"].value) for f in range(2, hoja.max_row + 1)) if c],
    }


def cargar(ruta: Path):
    try:
        wb = load_workbook(ruta, data_only=True)
    except FileNotFoundError:
        raise ErrorLibro(f"no existe el libro: {ruta}") from None
    except PermissionError:
        raise ErrorLibro(f"sin permiso de lectura: {ruta}") from None
    except Exception as exc:  # zip corrupto, formato ajeno, etc.
        raise ErrorLibro(f"no es un .xlsx legible: {ruta} ({exc})") from None

    try:
        faltantes = [h for h in (HOJA_SALDOS, HOJA_TRANS, HOJA_LISTAS) if h not in wb.sheetnames]
        if faltantes:
            raise ErrorLibro("faltan hojas: " + ", ".join(faltantes))
        crudo = load_workbook(ruta, data_only=False)
        try:
            cuentas = _leer_cuentas(wb[HOJA_SALDOS], crudo[HOJA_SALDOS])
            movimientos, incompletas = _leer_movimientos(wb[HOJA_TRANS])
            listas = _leer_listas(wb[HOJA_LISTAS])
        finally:
            crudo.close()
    finally:
        wb.close()
    return cuentas, movimientos, incompletas, listas


# --------------------------------------------------------------------------- #
# Conciliación
# --------------------------------------------------------------------------- #

def conciliar(cuenta, movimientos):
    nombre = cuenta["nombre"]
    propios = [
        m for m in movimientos
        if m["cuenta"] == nombre and m["tipo"] in ("Ingreso", "Egreso")
    ]
    ingresos = math.fsum(m["monto"] for m in propios if m["tipo"] == "Ingreso")
    egresos = math.fsum(m["monto"] for m in propios if m["tipo"] == "Egreso")
    entradas = math.fsum(
        m["monto"] for m in movimientos
        if m["tipo"] == "Transferencia" and m["par"] and m["par"][1] == nombre
    )
    salidas = math.fsum(
        m["monto"] for m in movimientos
        if m["tipo"] == "Transferencia" and m["par"] and m["par"][0] == nombre
    )
    calculado = cuenta["inicial"] + ingresos - egresos + cuenta["rendim"] + entradas - salidas
    return {
        **cuenta,
        "calculado": calculado,
        "diferencia": calculado - cuenta["real"],
        "ingresos": ingresos,
        "egresos": egresos,
        "entradas": entradas,
        "salidas": salidas,
    }


def revisar(cuentas, movimientos, incompletas, listas):
    nombres = {c["nombre"] for c in cuentas}
    malformadas = [
        m for m in movimientos
        if m["tipo"] == "Transferencia" and m["par"] is None
    ]
    huerfanas = [
        m for m in movimientos
        if m["par"] and (m["par"][0] not in nombres or m["par"][1] not in nombres)
    ]
    fuera = [
        m for m in movimientos
        if m["tipo"] in ("Ingreso", "Egreso") and m["cuenta"] not in nombres
    ]
    tipos_raros = [m for m in movimientos if m["tipo"] not in TIPOS]

    con_movimientos = {
        m["cuenta"] for m in movimientos if m["tipo"] in ("Ingreso", "Egreso")
    }
    cuentas_sin_alta = sorted((con_movimientos & nombres) - set(listas["cuentas"]))
    codigos = set(listas["codigos"])
    codigos_fuera = sorted({
        m["cuenta"] for m in movimientos
        if m["par"] and m["cuenta"] not in codigos
    })

    resultados = [conciliar(c, movimientos) for c in cuentas]
    descuadres = [
        r for r in resultados
        if r["c_formula"] and abs(r["diferencia"]) > TOLERANCIA
    ]
    formulas = [
        r for r in resultados
        if r["c_formula"]
        and r["calculado_libro"] is not None
        and abs(r["calculado_libro"] - r["calculado"]) > TOLERANCIA
    ]

    hallazgos = bool(
        descuadres or formulas or malformadas or huerfanas or fuera
        or tipos_raros or incompletas or cuentas_sin_alta or codigos_fuera
    )
    return {
        "resultados": resultados,
        "descuadres": descuadres,
        "formulas": formulas,
        "malformadas": malformadas,
        "huerfanas": huerfanas,
        "fuera": fuera,
        "tipos_raros": tipos_raros,
        "incompletas": incompletas,
        "cuentas_sin_alta": cuentas_sin_alta,
        "codigos_fuera": codigos_fuera,
        "hallazgos": hallazgos,
    }


# --------------------------------------------------------------------------- #
# Reporte
# --------------------------------------------------------------------------- #

def _bloque(titulo, lineas):
    if not lineas:
        return
    print(f"[!] {titulo}")
    for linea in lineas:
        print(f"    {linea}")
    print()


def reportar(cuentas, movimientos, revision):
    ancho = max(len(c["nombre"]) for c in cuentas)
    print(f"{len(movimientos)} movimientos · {len(cuentas)} cuentas\n")
    print(f"{'Cuenta':<{ancho}} {'Calculado':>12} {'Real':>12} {'Dif':>10}  Estado")
    print("-" * (ancho + 48))

    total = 0.0
    for r in revision["resultados"]:
        total += r["real"]
        if not r["c_formula"]:
            estado = "fuera del invariante (C fijo)"
        elif abs(r["diferencia"]) <= TOLERANCIA:
            estado = "cuadra"
        elif r["diferencia"] > 0:
            estado = "SOBRA (falta egreso o hay duplicado)"
        else:
            estado = "FALTA (falta ingreso o hay duplicado)"
        print(
            f"{r['nombre']:<{ancho}} {r['calculado']:>12.2f} {r['real']:>12.2f} "
            f"{r['diferencia']:>10.2f}  {estado}"
        )

    print("-" * (ancho + 48))
    print(f"{'DINERO TOTAL':<{ancho}} {'':>12} {total:>12.2f}\n")

    _bloque(
        f"{len(revision['formulas'])} cuenta(s) donde la fórmula C no coincide con la "
        "recalculada por este script (posible desfase por insertar filas):",
        [
            f"fila {r['fila']:>3}  {r['nombre']:<{ancho}} libro {r['calculado_libro']:.2f} "
            f"· auditor {r['calculado']:.2f}"
            for r in revision["formulas"]
        ],
    )
    _bloque(
        f"{len(revision['malformadas'])} transferencia(s) mal formada(s) — el SUMIFS las ignora:",
        [
            f"fila {m['fila']:>4}  {m['monto']:>10.2f}  '{m['cuenta']}'"
            + (f"  ->  escribir '{m['sugerencia']}'" if m["sugerencia"] else "  (sin '->')")
            for m in revision["malformadas"]
        ],
    )
    _bloque(
        f"{len(revision['huerfanas'])} transferencia(s) hacia cuentas que no están en Saldos:",
        [
            f"fila {m['fila']:>4}  {m['monto']:>10.2f}  '{m['cuenta']}'"
            for m in revision["huerfanas"]
        ],
    )
    _bloque(
        f"{len(revision['fuera'])} movimiento(s) de Ingreso/Egreso en cuentas que no están en Saldos:",
        [
            f"fila {m['fila']:>4}  {m['monto']:>10.2f}  '{m['cuenta']}'  ({m['tipo']})"
            for m in revision["fuera"]
        ],
    )
    _bloque(
        f"{len(revision['tipos_raros'])} movimiento(s) con un Tipo fuera de {TIPOS}:",
        [f"fila {m['fila']:>4}  '{m['tipo']}'" for m in revision["tipos_raros"]],
    )
    _bloque(
        f"{len(revision['incompletas'])} fila(s) con datos parciales (monto, tipo o cuenta):",
        [f"fila {fila}" for fila in revision["incompletas"]],
    )
    _bloque(
        f"{len(revision['cuentas_sin_alta'])} cuenta(s) de Saldos sin alta en Listas!Cuentas:",
        revision["cuentas_sin_alta"],
    )
    _bloque(
        f"{len(revision['codigos_fuera'])} código(s) de transferencia fuera del dropdown Listas!TransCodes:",
        revision["codigos_fuera"],
    )

    if revision["hallazgos"]:
        print("Hay hallazgos sin resolver.")
    else:
        print("Todo cuadra.")


def main(argv: list[str]) -> int:
    if any(arg in ("-h", "--help") for arg in argv[1:]):
        print(__doc__)
        return 0
    sobrantes = [arg for arg in argv[1:] if arg.startswith("-")]
    if sobrantes:
        print(f"opción no reconocida: {sobrantes[0]}", file=sys.stderr)
        return 2
    ruta = Path(argv[1]).expanduser() if len(argv) > 1 else RUTA_POR_DEFECTO

    try:
        cuentas, movimientos, incompletas, listas = cargar(ruta)
    except ErrorLibro as exc:
        print(f"[x] {exc}", file=sys.stderr)
        return 2

    revision = revisar(cuentas, movimientos, incompletas, listas)
    reportar(cuentas, movimientos, revision)
    return 1 if revision["hallazgos"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
