#!/usr/bin/env python3
"""Reduce un CSV per-step a ~1 fila cada K ticks por run (para respaldo en git).

Uso: downsample.py <tag> [K=100]
Salida: server_runs/data/slim/<tag>_down<K>.csv
"""
import csv
import os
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
    dst = os.path.join(SLIM, f'{tag}_down{k}.csv')

    with open(src, newline='', encoding='utf-8', errors='replace') as f:
        rows = list(csv.reader(f))
    header = rows[META_ROWS]
    data = rows[META_ROWS + 1:]
    i_step = header.index('[step]') if '[step]' in header else None
    if i_step is None:
        # final-only: se copia tal cual al directorio slim (es pequeno)
        import shutil
        dst = os.path.join(SLIM, f'{tag}_slim.csv')
        shutil.copyfile(src, dst)
        print(f'OK -> {dst} (final-only, copia directa)')
        return 0
    i_run = header.index('[run number]')

    out = []
    last_key = None
    for r in data:
        step = int(float(r[i_step]))
        key = (r[i_run],) + tuple(r[:i_run])
        if step % k == 0 or key != last_key:
            out.append(r)
        last_key = key
    # asegurar ultimo tick de cada run
    seen_last = {}
    for r in data:
        seen_last[r[i_run]] = r
    out.extend(seen_last.values())

    with open(dst, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerows(rows[:META_ROWS])
        w.writerow(header)
        w.writerows(out)
    print(f'OK -> {dst} ({len(out)} filas, de {len(data)})')
    return 0


if __name__ == '__main__':
    sys.exit(main())
