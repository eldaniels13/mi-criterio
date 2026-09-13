#!/usr/bin/env python3
# racha_carta_blanca.py — contador de rachas de Carta Blanca (FreeCell) para rojita.
#
# Pensado para el plugin Genmon del panel XFCE:
#   comando: python3 ~/.local/bin/racha_carta_blanca.py
#   periodo: 2 s
#
# Aisleriot guarda en GConf solo {wins, total, best, worst} por juego (sin rachas).
# Este contador deriva las rachas comparando los agregados entre refrescos y las
# conserva en ~/.config/racha_carta_blanca.json:
#   - record_win  arranca en 73  y crece
#   - record_loss arranca en 11  y crece
#   - current_*   arrancan en 0
#
# Uso: racha_carta_blanca.py [--detail]

import json
import os
import subprocess
import sys

KEY = "/apps/aisleriot/statistics"
STATE = os.path.expanduser("~/.config/racha_carta_blanca.json")
DEFAULT = {
    "record_win": 73, "record_loss": 11,
    "current_win": 0, "current_loss": 0,
    "last_wins": 1769, "last_total": 2092,
}


def load_state():
    if os.path.exists(STATE):
        try:
            with open(STATE) as f:
                d = json.load(f)
            for k, v in DEFAULT.items():
                d.setdefault(k, v)
            return d
        except Exception:
            pass
    return dict(DEFAULT)


def save_state(d):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    tmp = STATE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(d, f, indent=2)
    os.replace(tmp, STATE)


def gconf_list():
    try:
        r = subprocess.run(["gconftool-2", "--get", KEY],
                           capture_output=True, text=True, timeout=8)
    except Exception:
        return None
    if r.returncode != 0:
        return None
    s = r.stdout.strip()
    if s.startswith("[") and s.endswith("]"):
        s = s[1:-1]
    if s == "":
        return []
    return [x.strip().strip('"') for x in s.split(",")]


def freecell_stats(items):
    if not items:
        return None
    for i in range(0, len(items) - 4, 5):
        if "freecell" in items[i].lower():
            try:
                return int(items[i + 1]), int(items[i + 2])   # wins, total
            except ValueError:
                return None
    return None


def display(d):
    if d["current_win"] > 0:
        cur = "\u25b2%d" % d["current_win"]
    elif d["current_loss"] > 0:
        cur = "\u25bc%d" % d["current_loss"]
    else:
        cur = "\u2014"
    return "R\u00e9cord \u25b2%d \u25bc%d \u00b7 Actual %s" % (
        d["record_win"], d["record_loss"], cur)


def main():
    detail = "--detail" in sys.argv
    d = load_state()
    st = freecell_stats(gconf_list())

    if st is None:
        # Sin Aisleriot/GConf/entrada: solo mostrar lo que tenemos.
        print(display(d))
        if detail:
            print("(sin datos de Aisleriot: abre Aisleriot una vez)", file=sys.stderr)
        return

    wins, total = st
    dw = wins - d["last_wins"]
    dl = (total - d["last_total"]) - dw

    if dw < 0 or dl < 0:
        # El store se reinició/reinstaló: re-baseline sin tocar records.
        d["last_wins"], d["last_total"] = wins, total
        save_state(d)
        print(display(d))
        return

    if dw > 0 and dl == 0:
        d["current_win"] += dw
        d["current_loss"] = 0
    elif dl > 0 and dw == 0:
        d["current_loss"] += dl
        d["current_win"] = 0
    elif dw > 0 and dl > 0:
        # Intervalo ambiguo (victorias y derrotas mezcladas): conservador.
        d["current_win"] = 0
        d["current_loss"] = 0

    d["record_win"] = max(d["record_win"], d["current_win"])
    d["record_loss"] = max(d["record_loss"], d["current_loss"])
    d["last_wins"], d["last_total"] = wins, total
    save_state(d)
    print(display(d))

    if detail:
        print("wins=%d total=%d (+%d/+%d)" % (wins, total, dw, dl), file=sys.stderr)


if __name__ == "__main__":
    main()
