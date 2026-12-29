#!/usr/bin/env python3
import os,sys,struct,collections,re
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));sys.path.insert(0,ROOT);sys.path.insert(0,os.path.join(ROOT,'work_v17/audit'));sys.path.insert(0,os.path.join(ROOT,'work_v16'))
import vb1_decoder as D
from audit_visual import build_plan
plan=[p for p in build_plan() if p[2]==1]
print('VB1 samples',len(plan))
tail_counter=collections.Counter(); zero=[]; forms=0; complete=0
for name,rel,ver,grp in plan:
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=D.NEFile(data,os.path.basename(rel))
 for res in ne.resources:
  if res['type']!='RCDATA': continue
  blob=ne.resource_bytes(res)
  if blob[:2]!=b'\x23\xcc': continue
  forms+=1
  p=D._fp_parse_vb1_form(blob); ae=p['area_end']; ln=blob[14]; hs=15+ln
  recs,end,comp=D._fp_vb1_seq_records(blob,ae,p['geometry'],hs)
  if comp: complete+=1
  tail=blob[end:ae] if recs else blob[max(hs,ae-12):ae]
  # classify last 8 bytes
  last8=blob[ae-8:ae]
  # end marker pattern search in last 16
  m=None
  for i in range(ae-16,ae-5):
      if blob[i]==0xFF and blob[i+1]==4 and i+6==ae: m=('FF04@ae-6',struct.unpack_from('<I',blob,i+2)[0])
      if blob[i]==0xFF and all(b in (2,3) for b in blob[i+1:ae-5]) and blob[ae-5]==4: m=('FF(02|03)+04',struct.unpack_from('<I',blob,ae-4)[0],blob[i+1:ae-5].hex())
  tail_counter[(bool(recs),comp,m[0] if m else None)]+=1
  if not recs or len(p['controls'])==0:
      zero.append((name,p['name'],len(blob),ae,hs,p['caption'],p['geometry'],last8.hex(' '),m))
      # symbols after area: strings in blob[ae:]
      strs=[s.decode() for s in re.findall(rb'[\x20-\x7e]{4,}',blob[ae:ae+3000])]
      print('ZERO',name,p['name'],'area_end',ae,'last12',blob[ae-12:ae].hex(' '),'marker',m)
      print('  strings after area (first 40):',strs[:40])
print('forms',forms,'seq complete',complete)
print(tail_counter)
print('zero forms',len(zero))
for z in zero: print(z)
# For complete forms, what is u32 in end marker vs controls count / area?
print('\nend marker u32 samples (complete forms):')
n=0
for name,rel,ver,grp in plan:
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=D.NEFile(data,os.path.basename(rel))
 for res in ne.resources:
  if res['type']!='RCDATA': continue
  blob=ne.resource_bytes(res)
  if blob[:2]!=b'\x23\xcc': continue
  p=D._fp_parse_vb1_form(blob); ae=p['area_end']
  if blob[ae-5]==4:
      u=struct.unpack_from('<I',blob,ae-4)[0]
      if n<25: print(name,p['name'],'controls',len(p['controls']),'ae',ae,'end_u32',u,'marks',blob[ae-16:ae-5].hex())
      n+=1
print('forms ending ..04<u32>',n)
