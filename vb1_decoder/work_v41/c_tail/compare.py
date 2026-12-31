#!/usr/bin/env python3
"""v41C vs v40 量化對照: 聚合 + 逐支退步 + reason delta。"""
import json, collections, sys
old = json.load(open('../../work_v40/quant_v40.json'))
new = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'quant_v41.json'))
for agg in old['agg']:
    o, n = old['agg'][agg], new['agg'].get(agg, {})
    print(agg, f"{o['restored']}/{o['stmts']}={o['pct']}% ->",
          f"{n.get('restored')}/{n.get('stmts')}={n.get('pct')}%",
          'desync', o['desync'], '->', n.get('desync'),
          'parse_error', o.get('parse_error'), '->', n.get('parse_error'))
imp, reg, den = [], [], []
for k, o in old['samples'].items():
    n = new['samples'].get(k)
    if n is None:
        reg.append((k, 'missing')); continue
    if n['restored'] > o['restored']:
        imp.append((k, n['restored'] - o['restored']))
    elif n['restored'] < o['restored']:
        reg.append((k, n['restored'] - o['restored']))
    if n['stmts'] != o['stmts']:
        den.append((k, o['stmts'], n['stmts']))
print('improved', len(imp), 'total +', sum(d for _, d in imp))
for k, d in sorted(imp, key=lambda x: -x[1]):
    print('  +', d, k)
print('regressed', len(reg))
for k, d in reg:
    print('  ', d, k)
print('denominator changes', den)
for agg in ('all509', 'all494'):
    o = collections.Counter(old['agg'][agg]['reasons'])
    n = collections.Counter(new['agg'][agg]['reasons'])
    print(agg, 'reason deltas:')
    for r in sorted(set(o) | set(n), key=lambda r: n[r] - o[r]):
        if n[r] != o[r]:
            print(f"  {r}: {o[r]} -> {n[r]} ({n[r]-o[r]:+d})")
