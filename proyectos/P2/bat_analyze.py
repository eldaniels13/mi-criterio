#!/usr/bin/env python3
"""Empareja pre/post de bat-sleep.csv y calcula W y %/h por modo.

Uso: python3 bat_analyze.py [csv]
"""
import csv
import statistics as st
import sys
from collections import defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else "/var/log/bat-sleep.csv"
MIN_MIN = 10

try:
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
except OSError as exc:
    sys.exit(f"No se pudo leer {path}: {exc}")

by_mode = defaultdict(list)
pre = None

for r in rows:
    if r.get("phase") == "pre":
        pre = r
        continue
    if r.get("phase") != "post" or pre is None or pre.get("action") != r.get("action"):
        continue
    try:
        dt_h = (int(r["epoch"]) - int(pre["epoch"])) / 3600
        de_wh = (int(pre["energy_uwh"]) - int(r["energy_uwh"])) / 1e6
        d_cap = int(pre["capacity"]) - int(r["capacity"])
    except (KeyError, TypeError, ValueError):
        pre = None
        continue
    on_bat = pre.get("ac") == "0" and r.get("ac") == "0"
    if dt_h * 60 >= MIN_MIN and on_bat and de_wh >= 0:
        by_mode[f'{r["action"]}/{pre["mem_sleep"]}'].append((de_wh / dt_h, d_cap / dt_h))
    pre = None

print(f"{'modo':<24}{'n':>4}{'W medio':>10}{'W mediana':>11}{'W max':>9}{'%/h medio':>12}")
for mode, samples in sorted(by_mode.items()):
    ws = [w for w, _ in samples]
    pcts = [p for _, p in samples]
    print(
        f"{mode:<24}{len(ws):>4}{st.mean(ws):>10.3f}"
        f"{st.median(ws):>11.3f}{max(ws):>9.3f}{st.mean(pcts):>12.2f}"
    )
if not by_mode:
    print("Sin muestras válidas todavía (>=10 min, en batería).")
