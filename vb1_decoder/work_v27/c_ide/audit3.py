#!/usr/bin/env python3
import collections, os, re
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
EXP=os.path.join(ROOT,"work_v26/d_pack/exports_v26")
issues=collections.Counter(); examples=[]
for proj in sorted(os.listdir(EXP)):
 d=os.path.join(EXP,proj)
 if not os.path.isdir(d): continue
 for f in sorted(os.listdir(d)):
  if not f.lower().endswith(".frm"): continue
  stack=[]; blocks=[]
  for raw in open(os.path.join(d,f),"rb").read().decode("latin1").splitlines():
   s=raw.strip(); m=re.match(r"Begin\s+(\S+)\s+(\S+)$",s)
   if m:
    node={"cls":m.group(1),"name":m.group(2),"props":{},"parent":stack[-1] if stack else None}
    blocks.append(node); stack.append(node); continue
   if s.startswith("BeginProperty"): stack.append({"cls":"BP","name":"","props":{}}); continue
   if s in ("End","EndProperty"):
    if stack: stack.pop()
    continue
   if stack and not s.startswith("'"):
    m=re.match(r"([A-Za-z_]\w*)\s*=\s*(.+)$",s)
    if m: stack[-1]["props"][m.group(1)]=re.sub(r"\s*'.*$","",m.group(2)).strip()
  # same name groups (exclude root)
  by=collections.defaultdict(list)
  for b in blocks[1:]: by[b["name"].lower()].append(b)
  for name,bs in by.items():
   if len(bs)>1:
    idx=[b["props"].get("Index") for b in bs]
    clss={b["cls"] for b in bs}
    if len(clss)>1: issues["same_name_diff_class"]+=1; examples.append((proj,f,name,clss,idx))
    if any(i is None for i in idx): issues["dup_name_missing_index"]+=1; examples.append((proj,f,name,"missing idx",idx))
    elif len(set(idx))!=len(idx): issues["dup_name_dup_index"]+=1; examples.append((proj,f,name,"dup idx",idx))
    else:
     iv=sorted(int(i) for i in idx)
     if iv!=list(range(min(iv),max(iv)+1)): issues["index_noncontiguous"]+=1; examples.append((proj,f,name,"gap",iv))
   else:
    if "Index" in bs[0]["props"]: issues["single_with_index"]+=1
  # TabIndex contiguous from 0?
  tabs=[int(b["props"]["TabIndex"]) for b in blocks if "TabIndex" in b["props"]]
  if tabs and sorted(tabs)!=list(range(len(tabs))):
   issues["tabindex_not_0_contiguous"]+=1
   if len(examples)<60: examples.append((proj,f,"tabindex",sorted(tabs)[:30],len(tabs)))
  # reserved names?
  for b in blocks:
   if b["name"].lower() in ("form","menu","label","textbox","commandbutton","picturebox","timer","frame","image","shape","line","data","ole"):
    issues["reserved_name"]+=1; examples.append((proj,f,b["cls"],b["name"]))
print(issues)
for e in examples[:80]: print(e)
