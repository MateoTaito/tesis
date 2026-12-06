#!/usr/bin/env python3
"""Genera STATUS.md con el avance por experimento (streaming). Uso: status.py"""
import csv
import os
from collections import Counter
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
MERGED = os.path.join(HERE, 'data', 'merged')
OUT = os.path.join(HERE, 'STATUS.md')
META_ROWS = 6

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
        for _ in range(META_ROWS):
            next(f)
        header = next(csv.reader([next(f)]))
        i_run = header.index('[run number]')
        param_idx = [i for i, h in enumerate(header)
                     if i != i_run and h not in ('[step]', 'batch')
                     and not h.startswith(('mean ', 'PIAR', 'PRA', 'acum_', 'SS_', 'count tax'))]
        runs = set()
        for row in csv.reader(f):
            if len(row) != len(header):
                continue
            runs.add((tuple(row[i] for i in param_idx), row[i_run]))
    per_cell = Counter(k for k, _ in runs)
    if not per_cell:
        return 0, 0, 0
    return min(per_cell.values()), len(runs), len(per_cell)


def main():
    lines = ['# Estado de las corridas en servidor', '',
             f'Actualizado: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', '',
             '| Experimento | N (min por celda) | Objetivo | Runs | Celdas | Estado |',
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
