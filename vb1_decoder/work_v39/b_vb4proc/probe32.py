import sys,json,struct,re,collections
sys.path.insert(0,'../..'); import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
def records(ne):
 out=[]
 for seg in ne.segments:
  if seg['flags']!=0x1d50: continue
  b=ne.segment_bytes(seg)
  for m in re.finditer(rb'(.)\x16\x89\xe9\xda\x45\x1b\x10\xb1\x76\x08\x00\x2b\x33\x6f\x60',b,re.S):
   o=m.start()
   if b[o-2:o]!=b'\x03\x00': continue
   a,three,size,bb,c,z=struct.unpack_from('<6H',b,o+16)
   if three==3: out.append(dict(seg=seg['index'],off=o-2,guid=b[o],a=a,size=size,b=bb,c=c,tail=b[o+28:o+28+size-2]))
 return out
def chains(recs):
 by={(r['seg'],r['off']):r for r in recs}; pointed={(r['seg'],r['b']) for r in recs if r['b']}
 out=[]; seen=set()
 for h in recs:
  if (h['seg'],h['off']) in pointed: continue
  ch=[]; r=h
  while r and (r['seg'],r['off']) not in seen:
   seen.add((r['seg'],r['off'])); ch.append(r); r=by.get((r['seg'],r['b'])) if r['b'] else None
  out.append(ch)
 return out
for s in samples:
 data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name']); rpt=D.analyze('../../'+s['path'])
 recs=records(ne); chs=chains(recs)
 # form unique control keys
 formsets=[]
 for f in rpt['forms']:
  seen={}
  for c in f['control_records']:
   if c['index'] not in seen: seen[c['index']]=c
   elif c['array_index'] is not None: seen[c['index']]=dict(seen[c['index']],array_index=c['array_index'])
  keys=set()
  for c in seen.values():
   if c['class_code'] in (22,23,255) or c['class_code'] is None: continue
   g=0x1a+8*c['class_code']+(1 if c['array_index'] is not None else 0)
   keys.add((c['index'],g))
  formsets.append((f['name'],f['segment'],keys))
 cand=[]
 for ch in chs:
  keys={(r['a'],r['guid']) for r in ch}
  cand.append([i for i,(n,seg,ks) in enumerate(formsets) if keys<=ks])
 print(s['name'],'forms',[(n,seg,len(k)) for n,seg,k in formsets])
 print(' chains',len(chs),'cand hist',collections.Counter(len(c) for c in cand),'zero',[i for i,c in enumerate(cand) if not c])
