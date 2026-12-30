#!/usr/bin/env python3
"""續跑 export_validate：238 支已完成匯出重算 rt/strict，
18 支未完成全跑，合併輸出 export_validate_v35.json。"""
import collections, hashlib, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import export_validate_v35 as ev
import strict_checker_v35 as strict_checker
DEC = os.path.join(HERE, 'vb1_decoder.py')
OUT = os.path.join(HERE, 'exports_v35')

def reuse(item):
    name, rel, ver, grp = item
    out = os.path.join(OUT, f"{grp}_{name}")
    row = dict(name=name, group=grp, vb_version=ver, exe_path=rel)
    try:
        st = json.load(open(os.path.join(out, 'export_stats.json')))
        row['export_stats'] = {k: v for k, v in st.items()
            if isinstance(v, (int, float, str)) or v is None}
        row['export_stats_extra'] = {k: v for k, v in st.items()
            if not isinstance(v, (int, float, str)) and v is not None}
        rt = ev.DEC.parse_exported_project(out)
        row['roundtrip_consistency'] = rt['consistency']
        row['roundtrip_checks'] = rt['checks']
        row['roundtrip_errors'] = rt['errors']
        sc = strict_checker.check_project(out)
        row['strict_consistency'] = sc['consistency']
        row['strict_checks'] = sc['checks']
        row['strict_errors'] = sc['errors']
    except Exception as e:
        import traceback
        row['error'] = repr(e); row['tb'] = traceback.format_exc()[-1500:]
    print('reuse', name, grp, row.get('roundtrip_consistency'),
          row.get('strict_consistency'), row.get('error', ''), flush=True)
    return row

def work(item):
    name, rel, ver, grp = item
    if os.path.isfile(os.path.join(OUT, f"{grp}_{name}",
                                   'export_stats.json')):
        return reuse(item)
    return ev.one(item)

if __name__ == '__main__':
    p = ev.plan(); print('plan', len(p), flush=True)
    with Pool(4, initializer=ev.init, initargs=(DEC, OUT)) as pool:
        rows = pool.map(work, p)
    def summ(ss):
        es = [r.get('export_stats') or {} for r in ss]
        return dict(samples=len(ss),
            errors=[r['name'] for r in ss if 'error' in r],
            parsed_props=sum(e.get('parsed_props') or 0 for e in es),
            exported_named=sum(e.get('exported_named') or 0 for e in es),
            exported_comment=sum(e.get('exported_comment') or 0 for e in es),
            lost_props=sum(e.get('lost_props') or 0 for e in es),
            name_known=sum(e.get('name_known') or 0 for e in es),
            pictures=sum(e.get('pictures') or 0 for e in es),
            frx_records=sum(e.get('frx_records') or 0 for e in es))
    summary = {'all': summ(rows),
        'old235': summ([r for r in rows if r['group'] != 'v34blind21']),
        'v34blind21_subset': summ([r for r in rows
                                   if r['group'] == 'v34blind21'])}
    for grp in sorted(set(r['group'] for r in rows)):
        summary[grp] = summ([r for r in rows if r['group'] == grp])
    for ver in (1, 2, 3):
        summary[f'VB{ver}'] = summ([r for r in rows
                                    if r['vb_version'] == ver])
    for s in summary.values():
        s['named_ratio'] = round(s['exported_named'] / s['parsed_props'], 4) \
            if s['parsed_props'] else None
        s['name_known_ratio'] = round(s['name_known'] / s['parsed_props'], 4) \
            if s['parsed_props'] else None
    data = dict(meta=dict(decoder=DEC,
        sha256=hashlib.sha256(open(DEC, 'rb').read()).hexdigest(),
        n=len(rows), resumed=True),
        summary=summary,
        roundtrip_checks_agg=ev.agg(rows, 'roundtrip_checks'),
        strict_checks_agg=ev.agg(rows, 'strict_checks'),
        samples=rows)
    json.dump(data, open(os.path.join(HERE, 'export_validate_v35.json'),
              'w', encoding='utf-8'), ensure_ascii=False, indent=1,
              default=str)
    print(json.dumps(summary, ensure_ascii=False))
    print('RT agg fails:', {k: v for k, v in
          data['roundtrip_checks_agg'].items() if v['ok'] < v['total']})
    print('STRICT agg fails:', {k: v for k, v in
          data['strict_checks_agg'].items() if v['ok'] < v['total']})
