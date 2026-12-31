exec(open('probe_wingen.py').read().split("for name,rel")[0])
ne,h,seg_data,info,counts=setup('work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/WINGEN.EXE',3,'work_v6/runtime/VBRUN300.DLL')
# direct call operands distribution vs desc_owner
import collections
ops=collections.Counter()
for d in seg_data:
 for i in d['insns']:
  if i['token'] in dec.VB23_DIRECT_CALL_TOKENS[3]: ops[i['operands'][1]]+=1
print('direct distinct',len(ops),'total',sum(ops.values()))
print('in desc_owner',sum(v for k,v in ops.items() if k in info['desc_owner']))
print('in ext',sum(v for k,v in ops.items() if k in info['ext_records']))
print('unres distinct',[(k,v) for k,v in ops.most_common() if k not in info['desc_owner'] and k not in info['ext_records']][:40])
# For each descriptor segment, record offsets set; check operand-2, -4 etc membership
for si in (2,3,4):
 blob=ne.segment_bytes(ne.segments[si]); recs=set()
 for off in range(0,len(blob)-55,2):
  w=struct.unpack_from('<28H',blob,off)
  if (w[7]&0xff)==0x34 and w[20]==0x0ffe: recs.add(off)
 for delta in range(-2,9):
  print('seg',si+1,'delta operand-rec=',delta,sum(v for k,v in ops.items() if k-delta in recs))
 # ext-like
