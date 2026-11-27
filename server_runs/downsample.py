#!/usr/bin/env python3
"""Reduce un CSV per-step a ~1 fila cada K ticks por run (streaming, para git).

Uso: downsample.py <tag> [K=100]
Salida: server_runs/data/slim/<tag>_down<K>.csv
"""
import csv
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MERGED = os.path.join(HERE, 'data', 'merged')
SLIM = os.path.join(HERE, 'data', 'slim')
META_ROWS = 6


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    tag = sys.argv[1]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    src = os.path.join(MERGED, f'{tag}.csv')
    if not os.path.exists(src):
        print(f'ERROR: falta {src}')
        return 3
    os.makedirs(SLIM, exist_ok=True)

    with open(src, newline='', encoding='utf-8', errors='replace') as f:
        meta = [next(f) for _ in range(META_ROWS)]
        header = next(csv.reader([next(f)]))
    if '[step]' not in header:
        dst = os.path.join(SLIM, f'{tag}_slim.csv')
        shutil.copyfile(src, dst)
        print(f'OK -> {dst} (final-only, copia directa)')
        return 0

    i_step = header.index('[step]')
    i_run = header.index('[run number]')
    dst = os.path.join(SLIM, f'{tag}_down{k}.csv')

    written = 0
    last_row = {}
    with open(src, newline='', encoding='utf-8', errors='replace') as fi, \
         open(dst, 'w', newline='', encoding='utf-8') as fo:
        w = csv.writer(fo)
        w.writerows([next(csv.reader([line.rstrip('\n')])) for line in meta])
        w.writerow(header)
        for _ in range(META_ROWS + 1):
            next(fi)
        cur_run, first = None, True
        for row in csv.reader(fi):
            if len(row) != len(header):
                continue
            run = row[i_run]
            if run != cur_run:
                cur_run, first = run, True
            step = int(float(row[i_step]))
            if first or step % k == 0:
                w.writerow(row)
                written += 1
                first = False
            last_row[run] = row
        for run, row in last_row.items():
            if int(float(row[i_step])) % k != 0:
                w.writerow(row)
                written += 1

    print(f'OK -> {dst} ({written} filas)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
