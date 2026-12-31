import sys,json,struct,re,collections
sys.path.insert(0,'../..'); import vb1_decoder as D
S=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
GUID=re.compile(rb'(.)\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',re.S)
STUB=re.compile(rb'\xb9..\x3d\x33\xc9\xb8..\xba..\xea....\x00\x00\x00\x00\x00',re.S)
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
 handlers=[]
 for r in recs:
  for i in range(2,len(r['tail'])-3,4):
   x,y=struct.unpack_from('<HH',r['tail'],i)
   if x and y: handlers.append((r,i,x,y))
 # unique controls
 uniq=[]
 for f in rpt['forms']:
  seen={}
  for c in f['control_records']:
   if c['index'] not in seen: seen[c['index']]=c
   elif c['array_index'] is not None: seen[c['index']]=dict(seen[c['index']],array_index=c['array_index'])
  for c in seen.values(): uniq.append((f['name'],c))
 key=lambda a,g:(a,g)
 reckey=collections.Counter(key(r['a'],r['guid']) for r in recs)
 ctlkey=collections.Counter()
 for fn,c in uniq:
  if c['class_code'] is None or c['class_code'] in (22,23,255): continue
  g=0x1a+8*c['class_code']+(1 if c['array_index'] is not None else 0)
  ctlkey[key(c['index'],g)]+=1
 print(s['name'],'recs',len(recs),'uniqctl',len(uniq),'keymatch',sum((reckey&ctlkey).values()),'rec_only',sum((reckey-ctlkey).values()),'ctl_only',sum((ctlkey-reckey).values()),
       'handlers',len(handlers),'x_in_stub',sum(1 for r,i,x,y in handlers if x in stubs),'x_stub_segs_hist',collections.Counter(len(stubs.get(x,[])) for r,i,x,y in handlers),
       'stubs',sum(len(v) for v in stubs.values()),'stub_off_uniq',len(stubs))
