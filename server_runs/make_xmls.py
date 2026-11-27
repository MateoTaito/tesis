#!/usr/bin/env python3
"""Genera los XML de BehaviorSpace del experimento definitivo.

Uso: python3 make_xmls.py
Regenera server_runs/xml/*.xml desde la especificacion de abajo.
"""
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'xml')
os.makedirs(OUT, exist_ok=True)

FIXED = [
    ('nr-tax-payers', ['500']),
    ('nr-auditors', ['20']),
    ('tax-rate', ['0.27']),
    ('penalty-rate', ['1.5']),
    ('learning-rate', ['0.05']),
    ('initial-Risk-aversion', ['0.5']),
    ('treshold-influence-income', ['1.65']),
    ('institutional-memory', ['1']),
    ('audit-noise', ['0']),
    ('visual-fraud-spread?', ['false']),
    ('start-all-honest?', ['false']),
    ('seed-fraud?', ['false']),
]

METRICS = [
    'mean [pct-income-report] of tax-payers',
    'mean [risk-aversion] of tax-payers',
    'PIAR_10000',
    'PRA_10000',
    'acum_frauds_detected',
    'acum_frauds_perpretated',
    'acum_frauds_perpretated_all_ags',
    'SS_PIAR',
    'SS_RA',
    'count tax-payers with [sum fraud-detect-hist > 0] / count tax-payers',
    'mean [fiscal-risk-score] of tax-payers',
]

RATES = ['0.005', '0.01', '0.015', '0.02', '0.025', '0.03', '0.035', '0.04']


def xml(name, reps, steps, rates, strategies, pfs, per_step, tax_payers='500', auditors='20'):
    q = lambda v: '"%s"' % v
    l = []
    l.append('<?xml version="1.0" encoding="UTF-8"?>')
    l.append('<!DOCTYPE experiments SYSTEM "behaviorspace.dtd">')
    l.append('<experiments>')
    l.append(f'  <experiment name="{name}" repetitions="{reps}" '
             f'runMetricsEveryStep="{"true" if per_step else "false"}">')
    l.append('    <setup>setup</setup>')
    l.append('    <go>go</go>')
    l.append(f'    <timeLimit steps="{steps}"/>')
    for m in METRICS:
        l.append(f'    <metric>{escape(m)}</metric>')
    l.append('    <enumeratedValueSet variable="nr-tax-payers">')
    l.append(f'      <value value="{tax_payers}"/>')
    l.append('    </enumeratedValueSet>')
    l.append('    <enumeratedValueSet variable="nr-auditors">')
    l.append(f'      <value value="{auditors}"/>')
    l.append('    </enumeratedValueSet>')
    l.append('    <enumeratedValueSet variable="actual-audit-rate">')
    for r in rates:
        l.append(f'      <value value="{r}"/>')
    l.append('    </enumeratedValueSet>')
    for var, vals in FIXED:
        if var in ('nr-tax-payers', 'nr-auditors'):
            continue
        l.append(f'    <enumeratedValueSet variable="{var}">')
        for v in vals:
            l.append(f'      <value value="{v}"/>')
        l.append('    </enumeratedValueSet>')
    l.append('    <enumeratedValueSet variable="tax-payer-audit-selection">')
    for s in strategies:
        l.append(f'      <value value="{q(s).replace(chr(34), "&quot;")}"/>')
    l.append('    </enumeratedValueSet>')
    l.append('    <enumeratedValueSet variable="period-frauds">')
    for pf in pfs:
        l.append(f'      <value value="{pf}"/>')
    l.append('    </enumeratedValueSet>')
    l.append('    <enumeratedValueSet variable="max-nr-simulated-steps">')
    l.append(f'      <value value="{steps}"/>')
    l.append('    </enumeratedValueSet>')
    l.append('  </experiment>')
    l.append('</experiments>')
    return '\n'.join(l) + '\n'


SPECS = [
    # archivo, nombre experimento, reps, ticks, rates, estrategias, PF, per_step
    ('strategic_50k_perstep', 'StrategicPerStep', 5, 50000, RATES, ['strategic'], ['1', '5'], True),
    ('random_50k_final', 'RandomFinal', 10, 50000, RATES, ['random'], ['1', '5'], False),
    ('income_50k_final', 'IncomeFinal', 5, 50000, RATES, ['income-level'], ['1', '5'], False),
    ('controles_50k_perstep', 'ControlesPerStep', 1, 50000, RATES,
     ['random', 'income-level'], ['1', '5'], True),
    ('conflictivos_100k', 'Conflictivos100k', 5, 100000,
     ['0.005', '0.01', '0.015', '0.02', '0.025'], ['strategic'], ['1', '5'], True),
    ('smoke', 'Smoke', 2, 200, ['0.02'], ['random'], ['1'], False,
     '100', '5'),
    ('perstep_test', 'PerStepTest', 2, 300, ['0.02'], ['strategic'], ['1'], True,
     '100', '5'),
]

for spec in SPECS:
    fname, name, reps, steps, rates, strats, pfs, per = spec[:8]
    extra = spec[8:] if len(spec) > 8 else ()
    body = xml(name, reps, steps, rates, strats, pfs, per, *extra)
    with open(os.path.join(OUT, f'{fname}.xml'), 'w', encoding='utf-8') as f:
        f.write(body)
    runs = len(rates) * len(strats) * len(pfs) * reps
    print(f'{fname}.xml  reps={reps} ticks={steps} runs/invocacion={runs}')
print('OK')
