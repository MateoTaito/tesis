#!/usr/bin/env python3
"""Concatena tandas de un tag, renumera [run number] por celda y reporta conteos.

Streaming: no carga el CSV completo en memoria (soporta archivos de GB).
Uso:
  merge_batches.py <tag> [--target N] [--count]
Salida: server_runs/data/merged/<tag>.csv
"""
import csv
import glob
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'data', 'raw')
MERGED = os.path.join(HERE, 'data', 'merged')
META_ROWS = 6


def is_metric(h):
    return h.startswith(('mean ', 'PIAR', 'PRA', 'acum_', 'SS_', 'count tax'))


def read_head(path):
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        meta = [next(f) for _ in range(META_ROWS)]
        header = next(csv.reader([next(f)]))
    return meta, header


def stream(path):
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        for _ in range(META_ROWS + 1):
            next(f)
        for row in csv.reader(f):
            yield row


def count_runs(files, header):
    """Cuenta runs unicos por celda usando (archivo, params, run original)."""
    i_run = header.index('[run number]')
    param_idx = [i for i, h in enumerate(header)
                 if i != i_run and h != '[step]' and not is_metric(h)]
    per_cell = Counter()
    seen = set()
    for p in files:
        for r in stream(p):
            if len(r) != len(header):
                continue
            key = (os.path.basename(p),) + tuple(r[i] for i in param_idx) + (r[i_run],)
            if key in seen:
                continue
            seen.add(key)
            per_cell[tuple(r[i] for i in param_idx)] += 1
    return per_cell, len(seen)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    tag = sys.argv[1]
    target = int(sys.argv[sys.argv.index('--target') + 1]) if '--target' in sys.argv else None
    count_only = '--count' in sys.argv

    files = sorted(glob.glob(os.path.join(RAW, f'{tag}_*.csv')))
    if not files:
        print('MIN=0 TOTAL=0 CELLS=0/0 FILES=0 DUPLICADOS=0')
        return 0

    meta, header = read_head(files[0])
    i_run = header.index('[run number]')
    param_idx = [i for i, h in enumerate(header)
                 if i != i_run and h != '[step]' and not is_metric(h)]
    metric_idx = [i for i, h in enumerate(header) if is_metric(h)]

    if count_only:
        per_cell, total = count_runs(files, header)
        mn = min(per_cell.values()) if per_cell else 0
        done = sum(1 for v in per_cell.values() if target and v >= target)
        print(f'MIN={mn} TOTAL={total} CELLS={done if target else len(per_cell)}/'
              f'{len(per_cell)} FILES={len(files)} DUPLICADOS=0')
        return 0

    os.makedirs(MERGED, exist_ok=True)
    out = os.path.join(MERGED, f'{tag}.csv')
    assigned = Counter()          # runs ya asignados por celda
    sigs = set()                  # firmas de runs para detectar seeds repetidas
    dups = 0
    total = 0

    def close_run(key, n, last):
        nonlocal dups
        if key is None:
            return
        sig = (key, n, last)
        if sig in sigs:
            dups += 1
        else:
            sigs.add(sig)

    with open(out, 'w', newline='', encoding='utf-8') as fo:
        w = csv.writer(fo)
        w.writerows([next(csv.reader([line.rstrip('\n')])) for line in meta])
        w.writerow(header + ['batch'])
        cur_key = cur_orig = cur_new = None
        cur_n, cur_last = 0, None
        for p in files:
            bname = os.path.basename(p)
            for r in stream(p):
                if len(r) != len(header):
                    continue
                key = tuple(r[i] for i in param_idx)
                if key != cur_key or r[i_run] != cur_orig:
                    close_run(cur_key, cur_n, cur_last)
                    assigned[key] += 1
                    cur_key, cur_orig, cur_new = key, r[i_run], assigned[key]
                    cur_n, cur_last = 0, None
                r[i_run] = str(cur_new)
                cur_n += 1
                cur_last = tuple(r[i] for i in metric_idx)
                total += 1
                w.writerow(r + [bname])
        close_run(cur_key, cur_n, cur_last)

    per_cell, _ = count_runs(files, header)
    mn = min(per_cell.values()) if per_cell else 0
    done = sum(1 for v in per_cell.values() if target and v >= target)
    print(f'MIN={mn} TOTAL={total} CELLS={done if target else len(per_cell)}/'
          f'{len(per_cell)} FILES={len(files)} DUPLICADOS={dups}')
    print(f'OK -> {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
