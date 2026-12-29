import importlib.util, struct, json
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
P=json.load(open('work_v27/a_sig/procs_mainblind.json'))
targets={('BALLCLIM.EXE','Picture1_KeyPress'),('BALLCLIM.EXE','Form1_Proc5'),('BALLCLIM.EXE','Command1_Click'),
('FS.EXE','optAutoSpeed_Click'),('FS.EXE','optErrorHandling_Click'),('FS.EXE','txtName_KeyPress'),('FS.EXE','seg4_Proc4'),('FS.EXE','seg6_Proc0')}
for exe,ver in [("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE",2),("work_v6/samples/vb2/four-seasons/FS.EXE",2)]:
 ne=D.NEFile(open(exe,'rb').read()); seg3=ne.segment_bytes(ne.segments[2])
 forms,project,blob,skipped=D._vb23_parse_forms(ne,ver)
 print('\n====',exe,'seg3',len(seg3),'blob',len(blob))
 for p in P:
  if (p['sample'],p['name']) in targets:
   w=p['words']; print(p['name'],p['types'],'w0,w2,w3,w4,w5,w9,w14,w25',w[0],w[2],w[3],w[4],w[5],w[9],w[14],w[25])
   for label,off in [('w2',w[2]),('w9',w[9]),('w14',w[14])]:
    for bn,base in [('seg3',seg3),('blob',blob)]:
     if off+32<=len(base):
      print(' ',label,bn,off,[struct.unpack_from('<h',base,off+i*2)[0] for i in range(16)])
