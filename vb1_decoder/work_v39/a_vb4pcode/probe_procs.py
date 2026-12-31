import sys,struct,re,collections,os
sys.path.insert(0,'work_v39/a_vb4pcode'); import vb1_decoder as D
ROOT='.'
SAMPLES=[("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
pat=re.compile(rb'\xb9(..)\x3d\x33\xc9\xb8(..)\xba(..)\xea(....)(....)',re.S)
for name,p in SAMPLES:
 data=open(p,'rb').read(); ne=D.NEFile(data); procs=[]; bad=[]
 for s in ne.segments:
  b=ne.segment_bytes(s)
  for m in pat.finditer(b):
   cx,ax,dx=[struct.unpack('<H',m.group(i))[0] for i in (1,2,3)]
   if ax+0x24>len(b): bad.append((s['index'],m.start(),'ax oob')); continue
   w=lambda o: struct.unpack_from('<H',b,o)[0]
   plen=w(ax+4); start=ax-plen
   procs.append(dict(seg=s['index'],thunk=m.start(),cx=cx,ax=ax,dx=dx,plen=plen,start=start,
     endtok=w(ax-2) if ax>=2 else None, f0=w(ax),f2=w(ax+2),f6=w(ax+6),f8=w(ax+8),
     desc=[w(ax+i) for i in range(0,0x24,2)]))
 print(name,"procs",len(procs),"bad",bad,
   "endtok",collections.Counter(hex(x['endtok']) for x in procs),
   "f6",collections.Counter(x['f6'] for x in procs),
   "f0",collections.Counter(x['f0'] for x in procs).most_common(5),
   "plen range",min(x['plen'] for x in procs),max(x['plen'] for x in procs),
   "start>=0",all(x['start']>=0 for x in procs),
   "pcode bytes",sum(x['plen'] for x in procs))
 # overlap check per seg
 for seg in sorted(set(x['seg'] for x in procs)):
  iv=sorted((x['start'],x['ax']+0x24) for x in procs if x['seg']==seg)
  ov=sum(1 for a,b in zip(iv,iv[1:]) if b[0]<a[1])
  print("  seg",seg,"procs",len(iv),"overlaps",ov,"span",hex(iv[0][0]),hex(iv[-1][1]))

print("\n=== descriptor search across segments ===")
for name,p in SAMPLES:
 data=open(p,'rb').read(); ne=D.NEFile(data)
 segs={s['index']:ne.segment_bytes(s) for s in ne.segments if s['flags']&0x10}
 tot=uniq=multi=none=0; plen_sum=0
 for s in ne.segments:
  b=ne.segment_bytes(s)
  for m in pat.finditer(b):
   cx,ax,dx=[struct.unpack('<H',m.group(i))[0] for i in (1,2,3)]; tot+=1; cands=[]
   for idx,bb in segs.items():
    if ax+0x24<=len(bb) and ax>=2:
     w=lambda o,bb=bb: struct.unpack_from('<H',bb,o)[0]
     if w(ax-2)==0x1069 and w(ax+6) in (22,26,30,34,38,42,46,50) and w(ax) in (4,8,12,16,20,24,28) and 0<w(ax+4)<=ax:
      cands.append((idx,w(ax+4)))
   if len(cands)==1: uniq+=1; plen_sum+=cands[0][1]
   elif len(cands)>1: multi+=1
   else: none+=1
 print(name,"thunks",tot,"unique desc",uniq,"multi",multi,"none",none,"pcode bytes",plen_sum)
