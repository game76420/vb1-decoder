#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任務3a：重疊3218分類。母體同stats_v19（clean drawn）。
分類優先序（互斥）：
 A 祖先-後代（parent chain，含直接父子已被stats排除? stats只排直接父子名，
   祖孫仍計入3218） 
 B 容器包含（一方矩形>=95%包含另一方，且包含者為容器類別或大背景 Picture/Image/Shape/Label/SSPanel等）
 C 同矩形疊頁（IoU>0.9 或中心近+尺寸近，執行期切換候選）
 D 部分疊頁/分頁容器子項跨頁（不同父、父矩形重疊>50%）
 E 文字/裝飾疊放（一方 Label/Shape/Line/Image/PictureBox/SSPanel/Label3D 裝飾類）
 F 其餘真錯誤候選（同父或無父、互動控制項互相>50%遮擋）
另計：同父/異父/無父、類別對、樣本集中度、幾何證據等級（geometry_evidence confidence）、
visible來源、z序相鄰性。
"""
import pickle,collections,json,os
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(HERE,'../..'))
rows=pickle.load(open(os.path.join(ROOT,'work_v19/controls_after.pkl'),'rb'))
CONTAINER={'Frame','PictureBox','VBX:SSFrame','VBX:SSPanel','VBX:MhThreed','VBX:CGroupBox','VBX:VideoSoftElastic','VBX:ClfFld100','VBX:MhSpread','VBX:Label3D'}
DECOR={'Label','Shape','Line','Image','PictureBox','VBX:SSPanel','VBX:Label3D','VBX:MhThreed','VBX:SSFrame','Frame'}
INTERACT={'CommandButton','TextBox','ListBox','ComboBox','CheckBox','OptionButton','DriveListBox','DirListBox','FileListBox','HScrollBar','VScrollBar','VBX:SSCommand','VBX:SSCheck','VBX:SSOption','VBX:Grid','VBX:MhCardDeck','VBX:MMControl','VBX:Spin','VBX:SSRibbon','VBX:Mh3dButn','VBX:VideoSoftElastic','VBX:VideoSoftIndexTab','Data'}

def geom(c): return c.get('geometry_abs') or c['geometry']
def inter(a,b):
    ix=max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]));iy=max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]));return ix*iy,ix,iy

pairs=[]
for r in rows:
 if r.get('error'): continue
 for f in r['forms']:
  drawn=[]
  for idx,ctl in enumerate(f['controls']):
      ctl['_idx']=idx
      g=ctl.get('geometry')
      if not g or ctl.get('menu'): continue
      app=ctl.get('appearance') or {}
      if app.get('visible') is False: continue
      if ctl.get('outside_form_full'): continue
      drawn.append(ctl)
  # ancestor via parent_pos if present else parent_name chain (name lookup first)
  byname={}
  for c in f['controls']: byname.setdefault(c['name'],c)
  def ancestors(c):
      seen=set();cur=c
      for _ in range(12):
          pp=cur.get('parent_pos');pn=cur.get('parent_name')
          nxt=None
          if pp is not None and 0<=pp<len(f['controls']): nxt=f['controls'][pp]
          elif pn and pn in byname: nxt=byname[pn]
          if nxt is None or id(nxt) in seen: break
          seen.add(id(nxt));cur=nxt
      return seen
  anc={id(c):ancestors(c) for c in drawn}
  for i in range(len(drawn)):
   for j in range(i+1,len(drawn)):
    a,b=drawn[i],drawn[j];ga,gb=geom(a),geom(b)
    if ga[2]*ga[3]<=0 or gb[2]*gb[3]<=0: continue
    ia,ix,iy=inter(ga,gb)
    if ia<=0.5*min(ga[2]*ga[3],gb[2]*gb[3]): continue
    if a.get('parent_name')==b['name'] or b.get('parent_name')==a['name']: continue  # stats parent-child excluded
    pairs.append((r,f,a,b,ga,gb,ia,anc))

print('non-parent-child overlap50 pairs',len(pairs))
cat=collections.Counter(); examples=collections.defaultdict(list)
detail=collections.Counter()
for r,f,a,b,ga,gb,ia,anc in pairs:
    ca,cb=a.get('class_name') or '?',b.get('class_name') or '?'
    area_a,area_b=ga[2]*ga[3],gb[2]*gb[3]
    contain_a=ia/area_b; contain_b=ia/area_a  # a contains b / b contains a (approx by inter)
    iou=ia/(area_a+area_b-ia)
    same_parent=(a.get('parent_pos') is not None and a.get('parent_pos')==b.get('parent_pos')) or (a.get('parent_name') and a.get('parent_name')==b.get('parent_name'))
    both_root=not a.get('parent_name') and not b.get('parent_name')
    detail[('same_parent',bool(same_parent))]+=1
    detail[('both_root',bool(both_root))]+=1
    detail[('class_pair',tuple(sorted((ca,cb))))]+=1
    detail[('sample',r['sample'])]+=1
    detail[('ver',r['ver'])]+=1
    # geometry evidence
    for c in (a,b):
        ge=(c.get('geometry_evidence') or {}).get('confidence')
        detail[('geom_conf',ge)]+=1
    if id(b) in anc[id(a)] or id(a) in anc[id(b)]:
        k='A_ancestor_descendant'
    elif (contain_a>0.95 and ca in CONTAINER) or (contain_b>0.95 and cb in CONTAINER):
        k='B_container_contains_nonchild'
    elif iou>0.85:
        k='C_same_rect_stacked_page'
    elif (contain_a>0.95 or contain_b>0.95) and (ca in DECOR or cb in DECOR):
        k='E1_decor_contains'
    elif ca in DECOR or cb in DECOR:
        k='E2_decor_overlap'
    elif ca in INTERACT and cb in INTERACT:
        k='F_interactive_overlap_true_error_candidate'
    else:
        k='G_other'
    cat[k]+=1
    if len(examples[k])<12:
        examples[k].append(f"{r['sample']}/VB{r['ver']} {f.get('name')} {a['name']}({ca},{ga},parent={a.get('parent_name')}) x {b['name']}({cb},{gb},parent={b.get('parent_name')}) iou={iou:.2f} cap={a.get('caption')!r}/{b.get('caption')!r}")
print(cat)
for k,v in cat.most_common():
    print('\n',k,v)
    for e in examples[k]: print(' ',e)
print('\nsame_parent',detail[('same_parent',True)],'both_root',detail[('both_root',True)])
print('by ver',{k[1]:v for k,v in detail.items() if k[0]=='ver'})
print('geom_conf (2/pair)',{str(k[1]):v for k,v in detail.items() if k[0]=='geom_conf'})
print('top class pairs',[(k[1],v) for k,v in detail.most_common() if k[0]=='class_pair'][:25])
print('top samples',[(k[1],v) for k,v in detail.most_common() if k[0]=='sample'][:25])
# F subset breakdown
fcat=collections.Counter(); fex=[]
for r,f,a,b,ga,gb,ia,anc in pairs:
    ca,cb=a.get('class_name') or '?',b.get('class_name') or '?'
    if ca in INTERACT and cb in INTERACT and not (id(b) in anc[id(a)] or id(a) in anc[id(b)]):
        iou=ia/(ga[2]*ga[3]+gb[2]*gb[3]-ia)
        if iou>0.85: continue
        fcat[(tuple(sorted((ca,cb))),r['sample'])]+=1
        if len(fex)<40: fex.append(f"{r['sample']} {f.get('name')} {a['name']}({ca},{ga},p={a.get('parent_name')},cap={a.get('caption')!r}) x {b['name']}({cb},{gb},p={b.get('parent_name')},cap={b.get('caption')!r}) iou={iou:.2f}")
print('\nF breakdown top',fcat.most_common(30))
for e in fex: print(' F',e)
json.dump({'total':len(pairs),'cat':dict(cat)},open(os.path.join(HERE,'overlap_classify.json'),'w'),ensure_ascii=False,indent=1)
