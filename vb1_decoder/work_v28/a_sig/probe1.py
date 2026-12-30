import importlib.util, struct, collections, os, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
os.chdir(ROOT)
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
def templates(blob):
 out=[]
 for o in range(len(blob)-8):
  md,size,c,d=struct.unpack_from('<4H',blob,o)
  if size and size%2==0 and 20<=size<=16384 and c==0 and d==30 and o+8+size<=len(blob):
   out.append((o,md,size,blob[o+8:o+8+size]))
 return out
for exe,ver,rt in [("work_v22/c_blind/samples/BBox10/extracted/BLACKBOX.EXE",2,"work_v6/runtime/VBRUN200.DLL"),
 ("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE",2,"work_v6/runtime/VBRUN200.DLL")]:
 ne=D.NEFile(open(exe,'rb').read()); forms,project,blob,skipped=D._vb23_parse_forms(ne,ver)
 tpls=templates(blob)
 print('\n====',exe,'blob',len(blob),'templates',[(o,md,size) for o,md,size,img in tpls])
 r=D.analyze(exe,rt)
 for mod in r['modules']:
  md=(mod.get('module_descriptor') or {}).get('module_desc_off')
  print('mod',mod['name'],'seg',mod['segment'],'md',md)
  img=next((im for o,m,size,im in tpls if m==md),None)
  if img is None: continue
  print(' img size',len(img))
  for pr in mod['procs']:
   sg=pr.get('signature') or {}
   ops=sorted({i['operands'][0] for i in pr['instructions'] if i['mnemonic'] and 'LOCAL' in i['mnemonic'] and i['operands'] and i['operands'][0]<0x8000})
   if not ops: continue
   print(' ',pr['name'],(pr.get('event') or {}).get('event'),'n',sg.get('nparam'),[p.get('type') for p in sg.get('params',[])],'ops',ops[:14])
   lo=max(0,min(ops)-16); hi=min(len(img),max(ops[:6])+24)
   for off in range(lo,hi,2):
    mark='*' if off in ops else ' '
    print(f"   {off:5d}{mark} {struct.unpack_from('<h',img,off)[0]:7d} 0x{struct.unpack_from('<H',img,off)[0]:04x}")
