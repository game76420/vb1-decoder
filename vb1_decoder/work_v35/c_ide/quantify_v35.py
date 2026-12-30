#!/usr/bin/env python3
"""匯出驗證量化彙整：全256/舊235/v34blind21 子集 strict/roundtrip
總計、種類數、失敗種類；generated LinkTopic 計數。"""
import collections, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, 'export_validate_v35.json')))
rows = d['samples']
def agg(ss, key):
    tot = collections.Counter(); ok = collections.Counter()
    for r in ss:
        for k, c in (r.get(key) or {}).items():
            tot[k] += c['total']; ok[k] += c['ok']
    return ok, tot
for name, ss in (('all256', rows),
                 ('old235', [r for r in rows if r['group'] != 'v34blind21']),
                 ('v34blind21', [r for r in rows if r['group'] == 'v34blind21'])):
    print(name, 'samples', len(ss), 'errors', [r['name'] for r in ss if 'error' in r])
    for key in ('roundtrip_checks', 'strict_checks'):
        ok, tot = agg(ss, key)
        print(' ', key, f"{sum(ok.values())}/{sum(tot.values())}",
              'kinds', len(tot),
              'fails', {k: (ok[k], tot[k]) for k in tot if ok[k] < tot[k]})
print('summary', json.dumps(d['summary'], ensure_ascii=False))
# generated LinkTopic / alignment spot count in exports
gen = gen_form1 = frm = 0
exp = os.path.join(HERE, 'exports_v35')
for root, _, files in os.walk(exp):
    for fn in files:
        if fn.lower().endswith('.frm'):
            frm += 1
            t = open(os.path.join(root, fn), 'rb').read().decode('latin1')
            for m in re.finditer(r'LinkTopic\s*=\s*"([^"]*)"[^\n]*\[generated\]', t):
                gen += 1; gen_form1 += int(m.group(1) == 'Form1')
print('exports frm files', frm, 'generated LinkTopic', gen, 'of which Form1', gen_form1)
# strict/roundtrip error samples detail
for r in rows:
    se = [e for e in (r.get('strict_errors') or [])]
    re_ = [e for e in (r.get('roundtrip_errors') or [])]
    if se or re_:
        print('ERRS', r['group'], r['name'], 'strict', se[:4], 'rt', re_[:4])
