import os,re,collections
root="../../work_v31/c_ide_ne/exports_v31"
cand={"Caption","Text","Tag","LinkTopic","FontName","Interval","MaxLength","HelpContextID","BackStyle","X1","X2","Y1","Y2","FontBold","FontItalic","FontStrikethru","FontUnderline","FontSize","ShadowColor","ScaleWidth","ScaleHeight","ScaleLeft","ScaleTop","_ExtentX","_ExtentY","Min","Max","Value","SmallChange","LargeChange","PasswordChar","MultiSelect","Sorted","IntegralHeight","DragMode","OLEDropMode","NegotiateMenus","ShowInTaskbar","KeyPreview","MDIChild","AutoRedraw","HasDC","DrawWidth","FillStyle","Shape","WindowState","StartUpPosition"}
vals=collections.defaultdict(collections.Counter); indent=collections.Counter(); begin_indent=collections.Counter()
for d in sorted(os.listdir(root)):
 p=os.path.join(root,d)
 if not os.path.isdir(p): continue
 for f in os.listdir(p):
  if not f.lower().endswith(".frm"): continue
  t=open(os.path.join(p,f),'rb').read().decode('latin1')
  depth=0; done=False
  for ln in t.splitlines():
   s=ln.strip(); ind=len(ln)-len(ln.lstrip(' '))
   if done: continue
   m=re.match(r"Begin\s+(\S+)\s+(\S+)$",s)
   if m: begin_indent[(depth,ind)]+=1; depth+=1; continue
   if s.startswith("BeginProperty"): depth+=1; continue
   if s in ("End","EndProperty"):
    depth-=1
    if depth==0: done=True
    continue
   m=re.match(r"^([A-Za-z_]\w*)\s*=\s*(.+)$",s)
   if m and depth>0:
    indent[(depth,ind)]+=1
    if m.group(1) in cand:
     v=m.group(2).strip()
     v0=re.sub(r"\s+'.*$","",v) if not v.startswith('"') else v
     # strip trailing comment after quoted
     mm=re.match(r'^("(?:[^"]|"")*")\s*(\'.*)?$',v)
     if mm: v0=mm.group(1)
     if re.fullmatch(r'-?\d+',v0): k='int:'+v0 if m.group(1) in ("FontBold","BackStyle") else 'int'
     elif re.fullmatch(r'-?[\d.]+',v0): k='float'
     elif re.fullmatch(r'&H[0-9A-Fa-f]+&?',v0): k='hex'
     elif re.fullmatch(r'"(?:[^"]|"")*"',v0): k='quoted'
     elif '.frx' in v0.lower() or '.FRX' in v0: k='frx'
     elif re.fullmatch(r'[A-Za-z_]\w*',v0): k='ident:'+v0
     else: k='other:'+v0[:50]
     vals[m.group(1)][k]+=1
for k in sorted(vals): print(k,sum(vals[k].values()),dict(vals[k].most_common(6)))
print("begin_indent",sorted(begin_indent.items())[:20])
print("prop_indent",sorted(indent.items())[:20])
