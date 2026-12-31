"""探針：BOS 段未 restored 的阻擋 token 統計 + 分支型態 + stack 模擬問題。"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RUNTIME = os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL")
SAMPLES = [
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE"),
]
rt = D._Vb4RuntimeInfo(open(RUNTIME,'rb').read())
blocker_tok = collections.Counter()   # token 出現在未 restored 段且本身非證實
blocker_kind = collections.Counter()
sole_blocker = collections.Counter()  # 段內唯一阻擋 token 種類
seg_len = []
restored = stmts = 0
only_segbad = 0   # 全證實但 seg_bad（underflow/渲染）而未 restored —— 需 render 內部，改用近似：全證實段數
all_proven_segs = 0
branch_stat = collections.Counter()
tok_freq = collections.Counter()
tok_class = {}
for name, rel in SAMPLES:
    data = open(os.path.join(ROOT, rel),'rb').read()
    ne = D.NEFile(data, name)
    procs, unres, segs = D._vb4_find_procs(ne)
    for proc in procs:
        toks = D._vb4_decode_proc(segs[proc['segment']], proc['start'], proc['end'], rt)
        if toks is None: continue
        for t in toks:
            tok_freq[t['token']] += 1
            sem = D._vb4_semantic(t['token'])
            tok_class[t['token']] = sem[2] if sem else '未知'
            if t['token'] in D._VB4_BRANCH_TOKENS and t['operands']:
                off = D._vb4_signed(t['operands'][0])
                branch_stat[(hex(t['token']), 'fwd' if off>0 else 'back' if off<0 else 'zero')] += 1
        # BOS 切分（同 render：首段亦計，空段不計）
        segs_list, cur = [], []
        for t in toks:
            if t['token'] == 0x0F92:
                segs_list.append(cur); cur = [t]
            else:
                cur.append(t)
        segs_list.append(cur)
        for s in segs_list:
            real = [t for t in s if t['token'] != 0x0F92]
            if not real: continue
            stmts += 1; seg_len.append(len(real))
            bad = [t for t in real if not (t['proven'] and D._vb4_semantic(t['token']) and D._vb4_semantic(t['token'])[2]=='證實')]
            if not bad:
                all_proven_segs += 1
            else:
                kinds = set()
                for t in bad:
                    blocker_tok[t['token']] += 1
                    sem = D._vb4_semantic(t['token'])
                    k = sem[0] if sem else 'unknown'
                    if not t['proven']: k += '/oplen推定'
                    blocker_kind[k] += 1; kinds.add(t['token'])
                if len(kinds) == 1:
                    sole_blocker[next(iter(kinds))] += 1
print(f"stmts={stmts} all_proven_segs={all_proven_segs} (restored 129 => 差 {all_proven_segs-129} 為 seg_bad/underflow)")
seg_len.sort()
print(f"seg len: median={seg_len[len(seg_len)//2]} mean={sum(seg_len)/len(seg_len):.1f} max={seg_len[-1]} <=5:{sum(1 for x in seg_len if x<=5)} <=10:{sum(1 for x in seg_len if x<=10)}")
print("branch:", dict(branch_stat))
print("\n阻擋 token top40 (token freq_in_bad_segs total_freq class kind sole_blocker_segs):")
for tok, c in blocker_tok.most_common(40):
    sem = D._vb4_semantic(tok)
    print(f"  {tok:04x} bad={c} total={tok_freq[tok]} {tok_class[tok]} {sem[0]+'/'+sem[1] if sem else '-'} sole={sole_blocker[tok]}")
print("\n阻擋 kind top20:", blocker_kind.most_common(20))
print("\n未知 token top30:")
unk = [(tok,c) for tok,c in tok_freq.items() if tok_class[tok]=='未知']
for tok,c in sorted(unk, key=lambda x:-x[1])[:30]:
    print(f"  {tok:04x} {c}")
print("unknown distinct", len(unk), "total", sum(c for _,c in unk))
print("\n推定 token top30:")
inf = [(tok,c) for tok,c in tok_freq.items() if tok_class[tok]=='推定']
for tok,c in sorted(inf, key=lambda x:-x[1])[:30]:
    sem=D._vb4_semantic(tok); print(f"  {tok:04x} {c} {sem[0]}/{sem[1]}")
