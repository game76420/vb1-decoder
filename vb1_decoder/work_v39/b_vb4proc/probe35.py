import sys,json,struct,re,collections
sys.path.insert(0,'../..'); import vb1_decoder as D
S=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
GUID=re.compile(rb'(.)\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',re.S)
STUB=re.compile(rb'\xb9..\x3d\x33\xc9\xb8..\xba..\xea....\x00\x00\x00\x00\x00',re.S)
tot=collections.Counter()
for s in S:
 data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name']); rpt=D.analyze('../../'+s['path'])
 recs=[]
 for seg in ne.segments:
  if seg['flags']!=0x1d50: continue
  b=ne.segment_bytes(seg)
  for m in GUID.finditer(b):
   o=m.start()
   if b[o-2:o]!=b'\x03\x00': continue
   a,three,size,bb,c,z=struct.unpack_from('<6H',b,o+16)
   if three==3: recs.append(dict(seg=seg['index'],off=o-2,guid=b[o],a=a,size=size,b=bb,c=c,tail=b[o+28:o+28+size-2]))
 stubs={}
 for seg in ne.segments:
  if seg['flags']!=0x1d10: continue
  b=ne.segment_bytes(seg)
  for h in STUB.finditer(b): stubs.setdefault(h.start(),[]).append(seg['index'])
 uniq=[]
 for fi,f in enumerate(rpt['forms']):
  seen={}
  for c in f['control_records']:
   if c['index'] not in seen: seen[c['index']]=c
   elif c['array_index'] is not None: seen[c['index']]=dict(seen[c['index']],array_index=c['array_index'])
  for c in seen.values():
   if c['class_code'] is None or c['class_code'] in (22,23,255): continue
   g=0x1a+8*c['class_code']+(1 if c['array_index'] is not None else 0)
   uniq.append((fi,f['name'],c,(c['index'],g)))
 reckey=collections.defaultdict(list); ctlkey=collections.defaultdict(list)
 for r in recs: reckey[(r['a'],r['guid'])].append(r)
 for u in uniq: ctlkey[u[3]].append(u)
 uniq_match=sum(1 for k,v in reckey.items() if len(v)==1 and len(ctlkey.get(k,[]))==1)
 amb=sum(len(v) for k,v in reckey.items() if not(len(v)==1 and len(ctlkey.get(k,[]))==1))
 # handler counts in amb records
 def handlers(r):
  return [(i,)+struct.unpack_from('<HH',r['tail'],i) for i in range(2,len(r['tail'])-3,4) if struct.unpack_from('<HH',r['tail'],i)[0] and struct.unpack_from('<HH',r['tail'],i)[1]]
 amb_h=sum(len(handlers(r)) for k,v in reckey.items() if not(len(v)==1 and len(ctlkey.get(k,[]))==1) for r in v)
 tot_h=sum(len(handlers(r)) for r in recs)
 print(s['name'],'recs',len(recs),'unique-key',uniq_match,'ambig-rec',amb,'handlers',tot_h,'ambig-handlers',amb_h,'descsegs',collections.Counter(r['seg'] for r in recs))
 tot.update(recs=len(recs),uniq=uniq_match,amb=amb,handlers=tot_h,amb_h=amb_h)
print('TOTAL',tot)
