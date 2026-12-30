#!/usr/bin/env python3
import pickle, collections
B=pickle.load(open('rows_before.pkl','rb')); A=pickle.load(open('rows_after.pkl','rb'))
def flat(rows):
    return {(r['sample'],f['name']):f for r in rows for f in r['forms']}
bm=flat(B); am=flat(A)
print('forms',len(bm),len(am))
for k in bm:
    bc=bm[k]['controls']; ac=am[k]['controls']
    if len(bc)!=len(ac): print('len diff',k,len(bc),len(ac)); continue
    for i,(x,y) in enumerate(zip(bc,ac)):
        diffs=[]
        for f in ('text','text_confidence','caption'):
            if x.get(f)!=y.get(f): diffs.append((f,x.get(f),y.get(f)))
        xa,ya=x.get('appearance') or {},y.get('appearance') or {}
        for f in ('parse_ok','back_color','fore_color'):
            if xa.get(f)!=ya.get(f): diffs.append((f,xa.get(f),ya.get(f)))
        for ev in ('color_evidence','border_evidence','font_evidence','zorder_evidence','menu_evidence','geometry_evidence'):
            xb=(x.get(ev) or {}).get('basis_band'); yb=(y.get(ev) or {}).get('basis_band')
            xc=(x.get(ev) or {}).get('confidence'); yc=(y.get(ev) or {}).get('confidence')
            if xb!=yb or xc!=yc: diffs.append((ev,(xc,xb),(yc,yb)))
        if (x.get('picture_mode') or {})!=(y.get('picture_mode') or {}):
            diffs.append(('picture_mode',x.get('picture_mode'),y.get('picture_mode')))
        if diffs:
            print(k,i,y.get('class_name'),y.get('name'),diffs)
