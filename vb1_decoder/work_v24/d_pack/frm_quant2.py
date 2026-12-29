import sys, os, zipfile, io, hashlib, json, collections, pickle
sys.path.insert(0, 'work_v24/d_pack')
import vb1_decoder as v

os.makedirs('work_v24/d_pack/out/frm', exist_ok=True)
items = []
local = [
    (1, 'work_v23/e_vb1_blind/samples/G630_KIDPLAY/extracted/MIDPLAY.FRM'),
    (1, 'work_v23/e_vb1_blind/samples/G630_KIDPLAY/extracted/PLAYWAV.FRM'),
    (1, 'work_v16/blind_vb1/samples/HA11_ZIP/extracted/HA.FRM'),
    (1, 'work_v15/blind/samples/MA11_ZIP/extracted/MA.FRM'),
    (3, 'work_v23/e_vb1_blind/samples/AllTheTime302/extracted/ATTABOUT.FRM'),
    (3, 'work_v23/e_vb1_blind/samples/AllTheTime302/extracted/ATTSET.FRM'),
]
for ver, p in local:
    items.append((ver, p, open(p, 'rb').read()))

cache_p = 'work_v24/d_pack/out/kwaj_cache.pkl'
cache = pickle.load(open(cache_p, 'rb')) if os.path.exists(cache_p) else {}
d = open('work_v24/d_pack/samples/dl/en_vb2.0.exe', 'rb').read()
z = zipfile.ZipFile(io.BytesIO(d[28217:]))
total = ok = 0
kinds = collections.Counter()
for info in z.infolist():
    if not info.filename.upper().endswith('.FR_'):
        continue
    total += 1
    if info.filename in cache:
        out = cache[info.filename]
        ok += 1
    else:
        try:
            out, _ = v.decompress_mscompress(z.read(info.filename))
            ok += 1
            cache[info.filename] = out
        except Exception:
            kinds['kwaj_err'] += 1
            continue
    if v.detect_binary_frm(out) == 2:
        kinds['vb2_binary'] += 1
        items.append((2, 'VB2Pro:' + info.filename, out))
    elif out[:7] == b'VERSION':
        kinds['text'] += 1
    elif out[:2] == b'\xfe\x02' or b'BM' in out[:8]:
        kinds['frx_binary'] += 1
    elif len(out) == 0:
        kinds['empty'] += 1
    else:
        kinds['other:' + out[:4].hex()] += 1
pickle.dump(cache, open(cache_p, 'wb'))
print('KWAJ FR_', ok, '/', total, kinds, flush=True)

results = []
for ver, name, data in items:
    outdir = f"work_v24/d_pack/out/frm/vb{ver}_{len(results)}"
    try:
        res = v.convert_binary_frm(
            data, outdir,
            os.path.splitext(os.path.basename(name))[0])
        text = open(os.path.join(outdir, res['file']), 'rb').read() \
            .decode('latin1')
        parsed = v.parse_text_frm(text)
        results.append(dict(
            ver=ver, name=name, size=len(data),
            sha=hashlib.sha256(data).hexdigest()[:16], ok=True,
            form=res.get('form'), controls=res.get('controls'),
            gen=res.get('controls_generated_name'),
            parsed_props=res.get('parsed_props'),
            named=res.get('exported_named'),
            comment=res.get('exported_comment'),
            lost=res.get('lost_props'),
            roundtrip=bool(parsed and parsed.get('root')
                           and not parsed.get('unclosed'))))
    except Exception as e:
        results.append(dict(ver=ver, name=name, size=len(data), ok=False,
                            err=f'{type(e).__name__}: {e}'))
    print(results[-1], flush=True)

json.dump(results, open('work_v24/d_pack/frm_results.json', 'w'),
          ensure_ascii=False, indent=1)
for ver in (1, 2, 3):
    sub = [r for r in results if r['ver'] == ver]
    print(f"VB{ver} ok {sum(r['ok'] for r in sub)}/{len(sub)} "
          f"roundtrip {sum(r.get('roundtrip', False) for r in sub)}/{len(sub)} "
          f"controls {sum(r.get('controls') or 0 for r in sub)} "
          f"gen {sum(r.get('gen') or 0 for r in sub)} "
          f"props {sum(r.get('parsed_props') or 0 for r in sub)} "
          f"named {sum(r.get('named') or 0 for r in sub)} "
          f"comment {sum(r.get('comment') or 0 for r in sub)} "
          f"lost {sum(r.get('lost') or 0 for r in sub)}")
