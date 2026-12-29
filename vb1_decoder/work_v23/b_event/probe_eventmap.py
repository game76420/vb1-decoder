#!/usr/bin/env python3
"""靜態解析 VBRUN200/300 類別 header eventmap（不執行 runtime）。
header: [16xx][name][winclass][propmap][eventmap]... WORD 指標（資料段相對）。
eventmap 猜測與 propmap 同形：WORD 陣列 0 結尾，正值=事件描述子指標
（首字=事件名指標），負值=共通事件代碼。"""
import struct, sys, os, json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.dirname(__file__))
import original as D
CLASSES=["Form","CheckBox","ComboBox","CommandButton","DirListBox","DriveListBox","FileListBox","Frame","HScrollBar","Label","Line","ListBox","MDIForm","Menu","OptionButton","PictureBox","TextBox","Timer","VScrollBar","Data","Image","Shape"]
out={}
for label,p in [("VB2","work_v6/runtime/VBRUN200.DLL"),("VB3","work_v6/runtime/VBRUN300.DLL"),("VB1","work_v3/orig/vbrun100.dll")]:
 data=open(os.path.join(ROOT,p),'rb').read(); ne=D.NEFile(data)
 off=data.find(b"Enabled\x00")
 seg=[s for s in ne.segments if s['file_off']<=off<s['file_off']+s['length']][0]
 base=seg['file_off']
 def s_at(rel):
  if rel>=seg['length']: return ''
  end=data.find(b'\x00',base+rel,base+seg['length'])
  t=data[base+rel:end] if end>=0 else b''
  return t.decode() if 1<=len(t)<=40 and all(32<=c<127 for c in t) else ''
 def W(rel): return struct.unpack_from('<H',data,base+rel)[0]
 print(f"\n===== {label} seg{seg['index']} len={seg['length']}")
 out[label]={}
 for name in CLASSES:
  noff=None
  for rel in range(0,0xb00):
   if s_at(rel)==name and (rel==0 or data[base+rel-1]==0): noff=rel;break
  if noff is None: print(name,"(no class name)");continue
  occ=[rel-2 for rel in range(2,seg['length']-16,2) if W(rel)==noff and 0x1000<=W(rel-2)<=0x1fff]
  for h in occ:
   propmap,eventmap=W(h+6),W(h+8)
   print(f"\n{name} header@{hex(h)} hdrwords={[hex(W(h+2*t)) for t in range(10)]} winclass={s_at(W(h+4))!r} propmap@{hex(propmap)} eventmap@{hex(eventmap)}")
   for tag,mp in (("prop",propmap),("event",eventmap)):
    if not (0<mp<seg['length']): print(tag,"bad ptr");continue
    rows=[]
    for idx in range(90):
     v=W(mp+2*idx)
     if v==0: rows.append((idx,"END"));break
     if v>=0x8000: rows.append((idx,f"common {v-0x10000}"))
     else:
      nm=s_at(W(v)) if v<seg['length'] else '?'
      words=[W(v+2*t) for t in range(10)] if v+20<=seg['length'] else []
      rows.append((idx,f"desc@{hex(v)} {nm!r} "+" ".join(f"{w:04x}" for w in words)))
    print(f" --{tag}map--")
    for idx,r in rows: print(f"  {idx:2d} {r}")
    out[label].setdefault(name,{})[tag]=rows
json.dump(out,open(os.path.join(os.path.dirname(__file__),"eventmap_raw.json"),"w"),ensure_ascii=False,indent=1)
