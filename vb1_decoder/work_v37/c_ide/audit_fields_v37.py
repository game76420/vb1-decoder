#!/usr/bin/env python3
"""v37-C 新 strict 欄位候選稽核: 對 v36 exports 277支 全掃 (靜態)。"""
import collections, glob, json, re
files = sorted(glob.glob("work_v36/c_ide/exports_v36/*/*.frm") +
               glob.glob("work_v36/c_ide/exports_v36/*/*.FRM"))
bas = sorted(glob.glob("work_v36/c_ide/exports_v36/*/*.bas") +
             glob.glob("work_v36/c_ide/exports_v36/*/*.BAS"))
print("frm", len(files), "bas", len(bas))
name_bad=[]; name_len=collections.Counter(); idx_dup=[]; proc_dup=[]
line_max=[]; tab_neg=idx_neg=0; tab_n=idx_n=0; help_over=0; int_over=0
proc_n=0; name_n=0
for f in files+bas:
    lines=open(f,encoding="utf-8",errors="replace").read().splitlines()
    mx=max((len(x) for x in lines),default=0); line_max.append((mx,f))
    seen_idx={}; procs={}
    cur_name=None
    for ln in lines:
        m=re.match(r"\s*Begin\s+([\w.]+)\s+(\S+)\s*$",ln)
        if m:
            cur_name=m.group(2); name_n+=1; name_len[len(cur_name)]+=1
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*",cur_name):
                name_bad.append((f,cur_name))
            continue
        m=re.match(r"\s*(TabIndex|Index|HelpContextID|Interval)\s*=\s*(-?\d+)\s*$",ln)
        if m:
            p,v=m.group(1),int(m.group(2))
            if p=="TabIndex": tab_n+=1; tab_neg+=v<0
            if p=="Index":
                idx_n+=1; idx_neg+=v<0
                k=(cur_name.lower() if cur_name else "",v)
                if k in seen_idx: idx_dup.append((f,cur_name,v))
                seen_idx[k]=1
            if p=="HelpContextID" and v>65535: help_over+=1
            if p=="Interval" and v>65535: int_over+=1
        m=re.match(r"(?:Public |Private )?(?:Sub|Function)\s+([A-Za-z_]\w*)",ln)
        if m:
            proc_n+=1; k=m.group(1).lower()
            if k in procs: proc_dup.append((f,m.group(1)))
            procs[k]=1
line_max.sort(reverse=True)
print("names",name_n,"bad_identifier",len(name_bad),name_bad[:10])
print("name_len max",max(name_len)," >40:",sum(v for k,v in name_len.items() if k>40))
print("TabIndex n",tab_n,"neg",tab_neg," Index n",idx_n,"neg",idx_neg,
      " idx_dup_same_name",len(idx_dup),idx_dup[:10])
print("HelpContextID>65535",help_over,"Interval>65535",int_over)
print("procs",proc_n,"dup_in_file",len(proc_dup),proc_dup[:10])
print("line_len top5",line_max[:5]," >1023:",sum(1 for m,_ in line_max if m>1023),
      " >255:",sum(1 for m,_ in line_max if m>255))
json.dump(dict(frm=len(files),bas=len(bas),names=name_n,
  name_bad=name_bad[:50],name_len_max=max(name_len),
  tabindex_n=tab_n,tabindex_neg=tab_neg,index_n=idx_n,index_neg=idx_neg,
  index_dup=idx_dup[:50],help_over=help_over,interval_over=int_over,
  procs=proc_n,proc_dup=proc_dup[:50],
  line_max=line_max[:10],
  line_over_1023=sum(1 for m,_ in line_max if m>1023)),
  open("work_v37/c_ide/audit_fields_v37.json","w"),ensure_ascii=False,indent=1)
