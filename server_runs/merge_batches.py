#!/usr/bin/env python3
"""Concatena tandas de un tag, renumera [run number] por celda y reporta conteos.

Uso:
  merge_batches.py <tag> [--target N] [--count]
Salida: server_runs/data/merged/<tag>.csv
"""
import csv
import glob
import os
import sys
from collections import defaultdict, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'data', 'raw')
MERGED = os.path.join(HERE, 'data', 'merged')

META_ROWS = 6


def is_metric(h):
    return (h.startswith(('mean ', 'PIAR', 'PRA', 'acum_', 'SS_', 'count tax'))
            or h.startswith('mean ['))


def load(path):
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        rows = list(csv.reader(f))
    if len(rows) < META_ROWS + 1:
        raise ValueError(f'{path}: demasiado corto')
    meta = rows[:META_ROWS]
    header = rows[META_ROWS]
    data = [r for r in rows[META_ROWS + 1:] if len(r) == len(header)]
    return meta, header, data


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    tag = sys.argv[1]
    target = None
    if '--target' in sys.argv:
        target = int(sys.argv[sys.argv.index('--target') + 1])
    count_only = '--count' in sys.argv

    files = sorted(glob.glob(os.path.join(RAW, f'{tag}_*.csv')))
    if not files:
        print(f'MIN=0 TOTAL=0 CELLS=0/0')
        return 0

    meta, header, data = None, None, []
    for p in files:
        m, h, d = load(p)
        if header is None:
            meta, header = m, h
        elif h != header:
            print(f'ERROR: header distinto en {os.path.basename(p)}', file=sys.stderr)
            return 3
        data.extend(d)

    idx_run = header.index('[run number]')
    idx_step = header.index('[step]') if '[step]' in header else None
    param_idx = [i for i, h in enumerate(header)
                 if i != idx_run and h != '[step]' and not is_metric(h)]

    # renumerar por celda en orden de aparicion
    counts = defaultdict(int)
    for r in data:
        key = tuple(r[i] for i in param_idx)
        counts[key] += 1
        r[idx_run] = str(counts[key])

    # firma por run para detectar duplicados de seed
    sig_idx = [i for i, h in enumerate(header) if is_metric(h)]
    seen, dups = set(), 0
    by_run = defaultdict(list)
    for r in data:
        by_run[(tuple(r[i] for i in param_idx), r[idx_run])].append(r)
    for k, rs in by_run.items():
        sig = (k, len(rs), tuple(rs[-1][i] for i in sig_idx))
        if sig in seen:
            dups += 1
        seen.add(sig)

    cell_counts = sorted(counts.values())
    mn = cell_counts[0] if cell_counts else 0
    cells_done = sum(1 for c in counts.values() if target and c >= target)
    print(f'MIN={mn} TOTAL={len(data)} CELLS={cells_done if target else len(counts)}/'
          f'{len(counts)} FILES={len(files)} DUPLICADOS={dups}')

    if count_only:
        return 0

    os.makedirs(MERGED, exist_ok=True)
    out = os.path.join(MERGED, f'{tag}.csv')
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerows(meta)
        w.writerow(header + ['batch'])
        for bi, p in enumerate(files):
            _, _, d = load(p)
            w.writerows([r + [os.path.basename(p)] for r in d])
    print(f'OK -> {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
