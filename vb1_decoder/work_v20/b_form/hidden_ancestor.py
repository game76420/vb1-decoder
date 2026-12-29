#!/usr/bin/env python3
import pickle,collections,os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
rows=pickle.load(open(os.path.join(ROOT,'work_v19/controls_after.pkl'),'rb'))
tot=collections.Counter(); per_sample=collections.Counter(); examples=[]
for r in rows:
 for f in r['forms']:
  ctrls=f['controls']; byname={}
  for c in ctrls: byname.setdefault(c['name'],c)
  def chain(c):
      out=[];cur=c;seen=set()
      for _ in range(15):
          pp=cur.get('parent_pos');pn=cur.get('parent_name');nxt=None
          if pp is not None and 0<=pp<len(ctrls): nxt=ctrls[pp]
          elif pn and pn in byname: nxt=byname[pn]
          if nxt is None or id(nxt) in seen: break
          seen.add(id(nxt));out.append(nxt);cur=nxt
      return out
  drawn=[]
  for c in ctrls:
      if not c.get('geometry') or c.get('menu'): continue
      app=c.get('appearance') or {}
      if app.get('visible') is False: tot['visible_false_self']+=1; continue
      if c.get('outside_form_full'): tot['staging_self']+=1; continue
      drawn.append(c)
      anc=chain(c)
      hidden_anc=[a for a in anc if (a.get('appearance') or {}).get('visible') is False]
      staging_anc=[a for a in anc if a.get('outside_form_full')]
      disabled_anc=[a for a in anc if (a.get('appearance') or {}).get('enabled') is False]
      c['_hidden_anc']=bool(hidden_anc)
      if hidden_anc:
          tot['drawn_with_hidden_ancestor']+=1; per_sample[r['sample']]+=1
          if len(examples)<25: examples.append(f"{r['sample']} {f.get('name')} {c['name']}({c.get('class_name')}) hidden_anc={[a['name'] for a in hidden_anc]}")
      if staging_anc: tot['drawn_with_staging_ancestor']+=1
      if disabled_anc and (c.get('appearance') or {}).get('enabled') is not False: tot['drawn_enabled_but_disabled_ancestor']+=1
  # overlap pairs involving hidden-anc drawn
  for i,a in enumerate(drawn):
   for b in drawn[i+1:]:
    ga=a.get('geometry_abs') or a['geometry'];gb=b.get('geometry_abs') or b['geometry']
    ix=max(0,min(ga[0]+ga[2],gb[0]+gb[2])-max(ga[0],gb[0]));iy=max(0,min(ga[1]+ga[3],gb[1]+gb[3])-max(ga[1],gb[1]))
    if ix*iy>0.5*min(ga[2]*ga[3],gb[2]*gb[3]) and a.get('parent_name')!=b['name'] and b.get('parent_name')!=a['name']:
        tot['overlap3218']+=1
        if a.get('_hidden_anc') or b.get('_hidden_anc'): tot['overlap_involving_hidden_anc']+=1
        if a.get('_hidden_anc') and b.get('_hidden_anc'): tot['overlap_both_hidden_anc']+=1
print(tot)
print('per sample hidden-anc drawn',per_sample.most_common(20))
for e in examples: print(e)
