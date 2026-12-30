import importlib.util, struct, os, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); os.chdir(ROOT)
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
def templates(blob):
 out=[]
 for o in range(len(blob)-8):
  md,size,c,d=struct.unpack_from('<4H',blob,o)
  if size and size%2==0 and 20<=size<=16384 and c==0 and d==30 and o+8+size<=len(blob): out.append((o,md,size,blob[o+8:o+8+size]))
 return out
exe="work_v22/c_blind/samples/BBox10/extracted/BLACKBOX.EXE"
ne=D.NEFile(open(exe,'rb').read()); forms,project,blob,skipped=D._vb23_parse_forms(ne,2)
img=[im for o,m,size,im in templates(blob) if m==256][0]
W=lambda off: struct.unpack_from('<h',img,off)[0] if 0<=off<len(img) else None
r=D.analyze(exe,"work_v6/runtime/VBRUN200.DLL")
for mod in r['modules']:
 if mod['name']!='Form1': continue
 for pr in mod['procs']:
  ops={}
  for i in pr['instructions']:
   m=i['mnemonic'] or ''
   if 'LOCAL' in m and i['operands'] and 300<i['operands'][0]<0x8000:
    ops.setdefault(i['operands'][0],set()).add(m.replace('LOAD_LOCAL_','L:').replace('STORE_LOCAL_','S:'))
  if ops:
   print(pr['name'],(pr.get('event') or {}).get('event'))
   for op in sorted(ops):
    print(f"  op{op} {sorted(ops[op])} img[-6..+4]={[W(op+k) for k in (-6,-4,-2,0,2,4)]}")
