#!/usr/bin/env python3
"""Genera STATUS.md con el avance por experimento. Uso: status.py"""
import csv
import glob
import os
from collections import Counter, defaultdict
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
MERGED = os.path.join(HERE, 'data', 'merged')
OUT = os.path.join(HERE, 'STATUS.md')

PLAN = [
    ('strategic_50k', 30, 'strategic per-step 50k'),
    ('random_50k', 30, 'random final 50k'),
    ('income_50k', 15, 'income-level final 50k'),
    ('controles_50k', 5, 'random+income per-step 50k'),
    ('conflictivos_100k', 30, 'strategic per-step 100k'),
]


def count_tag(tag):
    path = os.path.join(MERGED, f'{tag}.csv')
    if not os.path.exists(path):
        return 0, 0, 0
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        rows = list(csv.reader(f))
    header = rows[6]
    data = rows[7:]
    i_run = header.index('[run number]')
    param_idx = [i for i, h in enumerate(header)
                 if i != i_run and h != '[step]' and not h.startswith(
                     ('mean ', 'PIAR', 'PRA', 'acum_', 'SS_', 'count tax'))]
    c = Counter(tuple(r[i] for i in param_idx) for r in data)
    if not c:
        return 0, 0, 0
    return min(c.values()), len(data), len(c)


def main():
    lines = ['# Estado de las corridas en servidor', '',
             f'Actualizado: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', '',
             '| Experimento | N alcanzado (min por celda) | Objetivo | Filas | Celdas | Estado |',
             '|---|---|---|---|---|---|']
    all_done = True
    for tag, target, desc in PLAN:
        mn, total, cells = count_tag(tag)
        ok = mn >= target
        all_done &= ok
        lines.append(f'| `{tag}` ({desc}) | {mn} | {target} | {total} | {cells} | '
                     f'{"OK" if ok else "en curso"} |')
    lines += ['', f'**Global: {"COMPLETO" if all_done else "EN CURSO"}**', '']
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
