#!/usr/bin/env python3
"""battery-patterns.py — patrones de uso de batería de fibonacci.

Responde "¿cómo uso la batería?": horas dormida / despierta / apagada,
sesiones de carga y eventos de descarga profunda (<= RISK_PCT).

bat_analyze.py responde otra pregunta ("¿cuánto gasta durmiendo?") sobre la
misma fuente de sueño. No se fusionan: cada uno tiene un contrato estable.

Sin dependencias duras: matplotlib se importa solo con --plot; si falta, el
script sigue funcionando en modo texto.

Fuentes (auto-descubiertas; funcionan en otro hardware):
  /var/lib/upower/history-charge-*.dat   epoch <TAB> % <TAB> estado
  /var/lib/upower/history-rate-*.dat     epoch <TAB> W <TAB> estado
  /var/log/bat-sleep.csv                 ventanas exactas de suspensión

Retención: UPower reescribe esos .dat (~7 días / ~1000 muestras aquí). Usa
--archive para guardar una copia antes de que se pierda.

Extensión: define analyze_<nombre>(ctx) -> str y regístralo en ANALYZERS.
"""

import argparse
import bisect
import csv
import shutil
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime, time as dtime
from pathlib import Path

UPOWER_DIR = Path("/var/lib/upower")
SLEEP_CSV = Path("/var/log/bat-sleep.csv")
STATE_DIR = Path.home() / ".local/state/battery-patterns"

RISK_PCT = 10          # umbral de descarga profunda (política del 20/15/10)
SLEEP_MAX_PCT_H = 2.0  # <= esto, la batería baja como dormida
AWAKE_MIN_PCT_H = 8.0  # >= esto, baja como despierta
MAX_GAP_S = 30 * 3600  # hueco mayor: dato perdido, no un episodio
SLOT_S = 15 * 60       # resolución del timeline ASCII

KINDS = ("sleep", "awake", "idle", "ac", "off", "gap")
GLYPH = {"sleep": "·", "awake": "█", "idle": "▒", "ac": "─", "off": " ", "gap": "?"}
LABEL = {
    "sleep": "dormida",
    "awake": "despierta",
    "idle": "encendida sin carga",
    "ac": "en AC",
    "off": "apagada",
    "gap": "sin dato",
}


@dataclass
class Sample:
    ts: int
    value: float
    state: str


@dataclass
class Interval:
    start: int
    end: int
    kind: str
    pct_start: float


@dataclass
class Context:
    charge: list = field(default_factory=list)
    rate: list = field(default_factory=list)
    intervals: list = field(default_factory=list)
    windows: list = field(default_factory=list)
    files: dict = field(default_factory=dict)


# ---------------------------------------------------------------- carga ------

def _pick(prefix):
    """El .dat más grande de ese tipo: en un equipo con varios dispositivos el
    de la batería es el que acumula más muestras (los periféricos BT no)."""
    files = sorted(
        UPOWER_DIR.glob(f"{prefix}-*.dat"), key=lambda p: p.stat().st_size, reverse=True
    )
    return files[0] if files else None


def load_series(path):
    """Lee epoch <TAB> valor <TAB> estado. Tolerante a líneas rotas."""
    out = []
    if not path:
        return out
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 3:
                    continue
                try:
                    ts, value = int(parts[0]), float(parts[1])
                except ValueError:
                    continue
                out.append(Sample(ts, value, parts[2].strip()))
    except OSError:
        return []
    out.sort(key=lambda s: s.ts)
    dedup = []  # UPower escribe timestamps duplicados; nos quedamos con el último
    for s in out:
        if dedup and dedup[-1].ts == s.ts:
            dedup[-1] = s
        else:
            dedup.append(s)
    return dedup


def load_sleep_windows(path=SLEEP_CSV):
    """Ventanas exactas pre/post del hook. Mandan sobre la heurística."""
    try:
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
    except OSError:
        return []
    windows, pre = [], None
    for r in rows:
        if r.get("phase") == "pre":
            pre = r
        elif r.get("phase") == "post" and pre and pre.get("action") == r.get("action"):
            try:
                start, end = int(pre["epoch"]), int(r["epoch"])
            except (KeyError, ValueError):
                pre = None
                continue
            if end > start:
                windows.append((start, end))
            pre = None
    return windows


# ----------------------------------------------------------- clasificación ---

def normalize(state):
    if state in ("charging", "pending-charge", "full", "fully-charged"):
        return "ac"
    if state == "discharging":
        return "discharging"
    return "other"


def classify(series, windows):
    """Clasifica cada intervalo entre muestras.

    `unknown` aparece en boot/apagado (UPower escribe 0): ese intervalo es
    tiempo con la máquina apagada, no un drenaje.
    """
    ivs = []
    for a, b in zip(series, series[1:]):
        dt = b.ts - a.ts
        if dt <= 0:
            continue
        if a.state == "unknown" or b.state == "unknown":
            kind = "off"
        elif normalize(a.state) == "ac":
            kind = "ac"
        elif normalize(a.state) == "discharging":
            slope = (a.value - b.value) / (dt / 3600)  # %/h (positivo al bajar)
            if slope <= SLEEP_MAX_PCT_H:
                kind = "sleep"
            elif slope >= AWAKE_MIN_PCT_H:
                kind = "awake"
            else:
                kind = "idle"
        else:
            continue
        if dt > MAX_GAP_S:
            kind = "gap"
        ivs.append(Interval(a.ts, b.ts, kind, a.value))

    # Las ventanas del hook son exactas: pisa la heurística cuando hay mayoría.
    for iv in ivs:
        for w0, w1 in windows:
            overlap = max(0, min(iv.end, w1) - max(iv.start, w0))
            if overlap * 2 >= (iv.end - iv.start):
                iv.kind = "sleep"
                break
    return ivs


def low_events(series, threshold=RISK_PCT):
    """Rachas contiguas con batería <= threshold y descargando."""
    events, cur = [], None
    for s in series:
        if s.state == "discharging" and s.value <= threshold:
            if cur is None:
                cur = [s.ts, s.ts, s.value]
            else:
                cur[1] = s.ts
                cur[2] = min(cur[2], s.value)
        elif cur:
            events.append(tuple(cur))
            cur = None
    if cur:
        events.append(tuple(cur))
    return events


def charge_sessions(series):
    """Rachas de carga. pending-charge entra: es el techo 80 % sostenido."""
    out, cur = [], None
    for s in series:
        if s.state in ("charging", "pending-charge"):
            if cur is None:
                cur = [s.ts, s.ts, s.value, s.value]
            else:
                cur[1] = s.ts
                cur[3] = s.value
        elif cur:
            if cur[1] > cur[0]:
                out.append(tuple(cur))
            cur = None
    if cur and cur[1] > cur[0]:
        out.append(tuple(cur))
    return out


# ------------------------------------------------------------- analizadores --

def fmt_h(seconds):
    return f"{seconds / 3600:5.1f} h"


def analyze_summary(ctx):
    total = defaultdict(float)
    for iv in ctx.intervals:
        total[iv.kind] += iv.end - iv.start
    grand = sum(total.values()) or 1
    lines = []
    for kind in KINDS:
        if total[kind]:
            lines.append(
                f"  {LABEL[kind]:<20}{fmt_h(total[kind])}  {100 * total[kind] / grand:5.1f} %"
            )
    return "\n".join(lines)


def day_segments(start, end):
    """Parte un intervalo en los días locales que toca (un sueño de 20 h
    cruza medianoche y no debe contarse entero en el día de inicio)."""
    cur = start
    while cur < end:
        day = date.fromtimestamp(cur)
        nxt = int(datetime.combine(day, dtime.min).timestamp()) + 86400
        stop = min(end, nxt)
        yield day, stop - cur
        cur = stop


def analyze_daily(ctx):
    per_day = defaultdict(lambda: defaultdict(float))
    for iv in ctx.intervals:
        for day, seconds in day_segments(iv.start, iv.end):
            per_day[day][iv.kind] += seconds
    head = f"{'día':<12}{'dormida':>9}{'despierta':>10}{'idle':>7}{'AC':>7}{'apagada':>9}"
    rows = [head, "-" * len(head)]
    for day in sorted(per_day):
        d = per_day[day]
        rows.append(
            f"{day.isoformat():<12}{d['sleep'] / 3600:9.1f}{d['awake'] / 3600:10.1f}"
            f"{d['idle'] / 3600:7.1f}{d['ac'] / 3600:7.1f}{d['off'] / 3600:9.1f}"
        )
    return "\n".join(rows)


def analyze_risk(ctx):
    events = low_events(ctx.charge)
    if not events:
        return "  sin eventos <= %d %%" % RISK_PCT
    rows = [f"{'fecha':<17}{'mín':>5}{'duración':>12}"]
    for start, end, low in events:
        dur = end - start
        # Marca los eventos que atravesaron una suspensión: ahí no hay muestras
        # y el drenaje es el de deep, no el de uso despierto.
        snooze = any(max(0, min(end, w1) - max(start, w0)) for w0, w1 in ctx.windows)
        tail = " ·sueño" if snooze else ""
        rows.append(
            f"{datetime.fromtimestamp(start):%Y-%m-%d %H:%M}{low:5.0f}"
            f"{(f'{dur / 60:.0f} min' if dur else '< 1 muestra'):>12}{tail}"
        )
    rows.append(f"  total: {len(events)} evento(s)")
    return "\n".join(rows)


def analyze_sessions(ctx):
    sessions = charge_sessions(ctx.charge)
    if not sessions:
        return "  sin sesiones de carga en la ventana"
    rows = [f"{'inicio':<17}{'desde':>6}{'hasta':>6}{'dura':>9}{'hasta 80':>10}"]
    for start, end, first, last in sessions:
        rows.append(
            f"{datetime.fromtimestamp(start):%Y-%m-%d %H:%M}{first:6.0f}{last:6.0f}"
            f"{(end - start) / 60:8.0f}m"
            f"{'sí' if last >= 79 else 'no':>10}"
        )
    return "\n".join(rows)


def analyze_timeline(ctx):
    if not ctx.intervals:
        return "  sin datos"
    days = sorted({date.fromtimestamp(iv.start) for iv in ctx.intervals})
    rows = [f"{'día':<11}" + "0" + " " * 23 + "6" + " " * 23 + "12" + " " * 22 + "18"]
    for day in days:
        base = int(datetime.combine(day, dtime.min).timestamp())
        slots = [" "] * 96
        for iv in ctx.intervals:
            a, b = max(iv.start, base), min(iv.end, base + 86400)
            if b <= a:
                continue
            for i in range((a - base) // SLOT_S, (b - base - 1) // SLOT_S + 1):
                if 0 <= i < 96:
                    slots[i] = GLYPH[iv.kind]
        rows.append(f"{day.isoformat():<11}" + "".join(slots))
    rows.append(" " * 11 + "· dormida   █ despierta   ▒ encendida sin carga   ─ AC")
    return "\n".join(rows)


ANALYZERS = {
    "summary": analyze_summary,
    "daily": analyze_daily,
    "risk": analyze_risk,
    "sessions": analyze_sessions,
    "timeline": analyze_timeline,
}
DEFAULT = ("summary", "timeline", "risk")


# ---------------------------------------------------------------- plot -------

def plot(ctx, path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.dates as mdates
        import matplotlib.pyplot as plt
    except ImportError:
        return None

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(14, 7), sharex=True, gridspec_kw={"height_ratios": [3, 1]}
    )
    xs = [datetime.fromtimestamp(s.ts) for s in ctx.charge if s.state != "unknown"]
    ys = [s.value for s in ctx.charge if s.state != "unknown"]
    if xs:
        ax1.plot(xs, ys, lw=1, color="#2b8a3e")
    for iv in ctx.intervals:
        if iv.kind == "sleep":
            ax1.axvspan(
                datetime.fromtimestamp(iv.start),
                datetime.fromtimestamp(iv.end),
                color="#4c6ef5", alpha=0.12, lw=0,
            )
    ax1.set_ylabel("SoC %")
    ax1.set_ylim(0, 100)
    ax1.grid(alpha=0.3)
    ax1.set_title("fibonacci — batería (azul = dormida)")

    if ctx.rate:
        ax2.plot(
            [datetime.fromtimestamp(s.ts) for s in ctx.rate],
            [s.value for s in ctx.rate],
            lw=0.6, color="#e8590c",
        )
        ax2.set_ylabel("W")
        ax2.grid(alpha=0.3)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d %H:%M"))
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


# ---------------------------------------------------------------- archive ----

def archive(ctx):
    stamp = date.today().isoformat()
    dst = STATE_DIR / "archive" / stamp
    dst.mkdir(parents=True, exist_ok=True)
    copied = []
    for path in [*ctx.files.values(), SLEEP_CSV]:
        if path and Path(path).exists():
            shutil.copy2(path, dst / Path(path).name)
            copied.append(Path(path).name)
    return dst, copied


# ------------------------------------------------------------------- main ----

def build(days):
    charge_file = _pick("history-charge")
    rate_file = _pick("history-rate")
    ctx = Context(
        charge=load_series(charge_file),
        rate=load_series(rate_file),
        windows=load_sleep_windows(),
        files={"charge": charge_file, "rate": rate_file},
    )
    ctx.intervals = classify(ctx.charge, ctx.windows)
    cutoff = int(datetime.now().timestamp()) - days * 86400
    ctx.charge = [s for s in ctx.charge if s.ts >= cutoff]
    ctx.rate = [s for s in ctx.rate if s.ts >= cutoff]
    ctx.intervals = [iv for iv in ctx.intervals if iv.end >= cutoff]
    return ctx


def main():
    ap = argparse.ArgumentParser(description="Patrones de uso de batería.")
    ap.add_argument("--days", type=int, default=14, help="ventana en días (default 14)")
    ap.add_argument("--only", choices=sorted(ANALYZERS), help="un solo analizador")
    ap.add_argument("--plot", action="store_true", help="PNG + abrir")
    ap.add_argument("--no-open", action="store_true", help="solo guardar el PNG")
    ap.add_argument("--archive", action="store_true", help="copiar histórico a ~/.local/state")
    args = ap.parse_args()

    ctx = build(args.days)
    if not ctx.charge:
        sys.exit("Sin datos de UPower. ¿Corre upowerd?")

    first, last = ctx.charge[0].ts, ctx.charge[-1].ts
    span = (last - first) / 86400
    print("fibonacci — patrones de uso de batería")
    print(f"datos: {datetime.fromtimestamp(first):%Y-%m-%d %H:%M} → "
          f"{datetime.fromtimestamp(last):%Y-%m-%d %H:%M}  ({span:.1f} días)")
    if span < args.days - 0.5:
        print(f"nota: pediste {args.days} días pero UPower solo conserva ~{span:.0f}. "
              "Usa --archive para no perder histórico.")

    if args.archive:
        dst, copied = archive(ctx)
        print(f"archivo: {dst} ({len(copied)} archivo(s))")

    print()
    for name in [args.only] if args.only else DEFAULT:
        print(f"[{name}]")
        print(ANALYZERS[name](ctx))
        print()

    if args.plot:
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        out = STATE_DIR / f"battery-{date.today().isoformat()}.png"
        if plot(ctx, out) is None:
            print("matplotlib no está instalado: gráfica omitida.")
        else:
            print(f"gráfica: {out}")
            if not args.no_open:
                import subprocess
                subprocess.run(["xdg-open", str(out)], check=False)


if __name__ == "__main__":
    main()
