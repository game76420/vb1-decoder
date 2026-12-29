#!/usr/bin/env python3
import collections, os, re
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
EXP=os.path.join(ROOT,"work_v26/d_pack/exports_v26")
cp=collections.defaultdict(collections.Counter)
vals=collections.defaultdict(collections.Counter)
menu_props=collections.Counter()
form_props=collections.Counter()
for proj in sorted(os.listdir(EXP)):
 d=os.path.join(EXP,proj)
 if not os.path.isdir(d): continue
 for f in sorted(os.listdir(d)):
  if not f.lower().endswith(".frm"): continue
  stack=[]
  for raw in open(os.path.join(d,f),"rb").read().decode("latin1").splitlines():
   s=raw.strip()
   m=re.match(r"Begin\s+(\S+)\s+(\S+)$",s)
   if m: stack.append(m.group(1)); continue
   if s.startswith("BeginProperty"): stack.append("BeginProperty"); continue
   if s in ("End","EndProperty"):
    if stack: stack.pop()
    continue
   if not stack or s.startswith("'"): continue
   m=re.match(r"([A-Za-z_]\w*)\s*=\s*(.+)$",s)
   if m:
    cls=stack[-1]; prop=m.group(1); v=re.sub(r"\s*'.*$","",m.group(2)).strip()
    cp[cls][prop]+=1
    if re.fullmatch(r"-?\d+",v): vals[(cls,prop)][int(v)]+=1
for cls in sorted(cp):
 print("\n",cls, "blocks props:", dict(cp[cls].most_common()))
print("\n== int ranges suspicious ==")
for (cls,prop),c in sorted(vals.items()):
 lo,hi=min(c),max(c)
 if prop in ("TabIndex","Index","Alignment","BorderStyle","ScaleMode","MousePointer","BackStyle","LinkMode","WindowState","Style","ScrollBars","MultiSelect","DragMode","FillStyle","DrawMode","DrawStyle","Shape","Value","Checked","Shortcut","Font3D","BevelOuter","BevelInner","RoundedCorners","Charset","Weight"):
  print(cls,prop,"range",lo,hi,"distinct",sorted(c)[:20])
