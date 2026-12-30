import importlib.util, struct, os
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
for off in range(356,len(img),2):
 print(off, struct.unpack_from('<h',img,off)[0], hex(struct.unpack_from('<H',img,off)[0]))
