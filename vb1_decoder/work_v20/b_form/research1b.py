#!/usr/bin/env python3
import os,sys,struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));sys.path.insert(0,ROOT)
import vb1_decoder as D
SAMPLES=[('JREHomeInventory','work_v15/blind/samples/JREHOME_ZIP/extracted/JREHOME.EXE','JREABOUT'),('WinCraps','work_v16/blind_vb1/samples/win3_WINCRAPS/extracted/CRAPS.EXE','aboutfrm'),('CSChange','work_v15/blind/samples/CSCHANGE_ZIP/extracted/CSCHANGE.EXE','Form1')]
# also a normal small form for comparison: collect all VB1 forms stats head_end vs first record
for name,rel,want in SAMPLES:
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=D.NEFile(data,os.path.basename(rel))
 for res in ne.resources:
  if res['type']!='RCDATA': continue
  blob=ne.resource_bytes(res)
  if blob[:2]!=b'\x23\xcc': continue
  p=D._fp_parse_vb1_form(blob)
  if p['name']!=want: continue
  ln=blob[14]; hs=15+ln; ae=p['area_end']
  print('='*70,name,want,'blob',len(blob),'area_end',ae,'head_start',hs,'geom',p['geometry'])
  stream=blob[hs:ae]
  props,ok,err,pos=D._fp_parse_props(stream,'Form',want_pos=True)
  print(' form props parse_ok',ok,'err',err)
  for pid in sorted(props):
      print(f"  prop{pid} type={D._FP_PROP_TYPES.get(('Form',pid))} val={props[pid] if not (isinstance(props[pid],tuple)) else props[pid]} pos={pos.get(pid)} abs={[ (hs+a,ff,hs+e) for a,ff,e in pos.get(pid,[])]}")
  # picture spans in head
  pics=D._fp_picture_spans2(stream,0)
  for pic in pics: print('  picspan rel',pic['start'],pic['end'],'abs',hs+pic['start'],hs+pic['end'],'prop',hex(pic['prop']),pic['format'],'sentinel',pic['sentinel'],'bytes',len(pic['payload'] or b''))
  # bytes after last prop end
  ends=[e for v in pos.values() for a,ff,e in v]
  print('  last prop end rel',max(ends) if ends else None,'abs',hs+max(ends) if ends else None,'remaining to area_end',ae-(hs+max(ends)) if ends else None)
  tail_start=hs+(max(ends) if ends else 0)
  print('  tail hex',blob[tail_start:ae].hex(' '))
  print('  tail repr',blob[tail_start:ae])
  print('  bytes area_end..+32',blob[ae:ae+32].hex(' '))
  # scan named controls / symbols? module symbols containing control names?
  # Check end marker pattern anywhere near ae
  for i in range(max(hs,ae-40),ae):
      print(f"   @{i} {blob[i:i+16].hex(' ')}")
      break
  # header fields compare other forms in same exe
  print('  header',blob[:15].hex(' '),'u32@2?',struct.unpack_from('<I',blob,2)[0],'u32@5',struct.unpack_from('<I',blob,5)[0],'u32@9',struct.unpack_from('<I',blob,9)[0],'byte13',blob[13])
