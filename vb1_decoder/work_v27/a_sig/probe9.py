import importlib.util, struct
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
def templates(blob):
 out=[]
 for o in range(len(blob)-8):
  md,size,c,d=struct.unpack_from('<4H',blob,o)
  if size and size%2==0 and 20<=size<=16384 and c==0 and d==30 and o+8+size<=len(blob):
   out.append((o,md,size,blob[o+8:o+8+size]))
 return out
for exe,ver in [("work_v22/c_blind/samples/BBox10/extracted/BLACKBOX.EXE",2),("work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE",3)]:
 ne=D.NEFile(open(exe,'rb').read()); forms,project,blob,skipped=D._vb23_parse_forms(ne,ver)
 print('\n====',exe,'blob',len(blob),'templates',[(o,md,size) for o,md,size,img in templates(blob)])
 for o,md,size,img in templates(blob):
  if size>400:
   print('md',md,'size',size)
   for off in range(440,min(size,560),2):
    print(off,struct.unpack_from('<h',img,off)[0],end='; ')
   print()
