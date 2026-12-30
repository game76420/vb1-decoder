import os,re,collections,json
root="../../work_v31/c_ide_ne/exports_v31"
props=collections.Counter(); vals=collections.defaultdict(collections.Counter)
files=0; frm=0
opt=collections.Counter(); codepat=collections.Counter()
for d in sorted(os.listdir(root)):
 p=os.path.join(root,d)
 if not os.path.isdir(p): continue
 for f in os.listdir(p):
  fp=os.path.join(p,f); files+=1
  if f.lower().endswith((".frm",".bas")):
   t=open(fp,'rb').read().decode('latin1')
   if f.lower().endswith('.frm'): frm+=1
   # design section only for frm: before root End? approximate: lines indented prop=
   for ln in t.splitlines():
    m=re.match(r'^\s+([A-Za-z_]\w*)\s*=\s*(.+)$',ln)
    if m:
     prop,val=m.group(1),m.group(2).strip()
     # classify
     if re.fullmatch(r'-?\d+',val): k='int'
     elif re.fullmatch(r'-?[\d.]+',val): k='float'
     elif re.fullmatch(r'&H[0-9A-Fa-f]+&?',val): k='hex'
     elif re.fullmatch(r'"(?:[^"]|"")*"',val): k='quoted'
     elif re.fullmatch(r'\$?"[^"]*\.frx":[0-9A-Fa-f]+',val,re.I) or re.fullmatch(r'\S+\.FRX:[0-9A-Fa-f]+',val,re.I): k='frx'
     elif re.fullmatch(r'[A-Za-z_]\w*',val): k='ident'
     else: k='other:'+val[:40]
     props[prop]+=1; vals[prop][k]+=1
   for pat,name in [(r'(?mi)^Option Explicit','OptionExplicit'),(r'(?mi)^Option Base','OptionBase'),
     (r'(?mi)^\s*Declare ','Declare'),(r'(?mi)^\s*Const ','Const'),(r'(?mi)^\s*Type ','Type')]:
    if re.search(pat,t): codepat[name]+=1
print("files",files,"frm",frm,"codepat",codepat)
for prop,c in props.most_common(120):
 print(prop,c,dict(vals[prop].most_common(4)))
