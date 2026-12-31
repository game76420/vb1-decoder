import sys,json,struct,collections
sys.path.insert(0,'../..'); import vb1_decoder as D
S=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']

def parse(stream,cls):
 pos=0; props={}
 while pos<len(stream):
  ff=stream[pos]==0xff
  if ff:
   if pos+1>=len(stream): return props,False,f'ff-eof@{pos}'
   pid=stream[pos+1]; pos+=2
  else:
   pid=stream[pos]; pos+=1
  typ=D._FP_PROP_TYPES.get((cls,pid))
  # VB4 overrides guessed
  if cls=='Form' and pid in (65,68): typ='u8'
  if typ is None: return props,False,f'unknown {cls} {pid} @{pos} next={stream[pos:pos+16].hex()}'
  try:
   if typ in ('u8','bool'): val=stream[pos]; pos+=1
   elif typ in ('u16','i16'): val=struct.unpack_from('<H',stream,pos)[0]; pos+=2
   elif typ in ('i32','color'): val=struct.unpack_from('<i',stream,pos)[0]; pos+=4
   elif typ=='geom8': val=list(struct.unpack_from('<4h',stream,pos)); pos+=8
   elif typ=='geom16': val=list(struct.unpack_from('<4i',stream,pos)); pos+=16
   elif typ=='str':
    ln=struct.unpack_from('<H',stream,pos)[0]; pos+=2; val=stream[pos:pos+ln].decode('latin1'); pos+=ln
    if pos<len(stream) and stream[pos]==0: pos+=1
    else: return props,False,f'str-no-nul {cls} {pid} @{pos}'
   elif typ=='font':
    # guess VB4 font: ? dump
    return props,False,f'font {cls} {pid} @{pos} {stream[pos:pos+32].hex()}'
   elif typ=='pic':
    ln=struct.unpack_from('<i',stream,pos)[0]; pos+=4; val=('pic',ln)
    if ln==-1: pass
    elif ln>0:
     # lt wrapper?
     if stream[pos:pos+4]==b'lt\x00\x00':
      ln2=struct.unpack_from('<i',stream,pos+4)[0]; val=('piclt',ln,ln2); pos+=8+ln2
     else: pos+=ln
   elif typ=='formscale':
    val=struct.unpack_from('<H',stream,pos)[0]; pos+=2
    if val==0: pos+=18
   else: return props,False,f'badtype {typ} {cls} {pid} @{pos}'
  except Exception as e: return props,False,f'trunc {cls} {pid} @{pos} {e}'
  if pos>len(stream): return props,False,f'overrun {cls} {pid}'
  props.setdefault(pid,val)
 return props,True,None

for s in S:
 data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,s['name'])
 forms=[]
 for seg in ne.segments:
  b=ne.segment_bytes(seg); i=0
  while True:
   i=b.find(b'\xff\xcc\x2d',i)
   if i<0: break
   f=D._vb4_parse_form_blob(b[i:],seg['index'],i)
   if f: forms.append((seg,b[i:i+f['blob_length']],f)); i+=max(f['blob_length'],4)
   else: i+=4
 ok=fail=0; errs=collections.Counter(); examples={}
 for seg,blob,f in forms:
  recs,anoms,start,actual,end=D._fp_parse_vb23_record_list(blob)
  # head props: after name00 0d
  nl=struct.unpack_from('<H',blob,14)[0]; hpos=16+nl+2
  head=blob[hpos:start]
  # head may end with padding? print lengths
  p,good,err=parse(head,'Form')
  if good: ok+=1
  else: fail+=1; errs[err.split(' @')[0]]+=1; examples.setdefault(err.split(' @')[0],(s['name'],f['name'],err,head[:80].hex()))
  for r in recs:
   if r['index'] is None: continue
   stream=r['stream']; cname=cls=None; props=stream
   if stream[:1]==b'\x00':
    e=stream.find(b'\x00',1)
    if e>1 and e+1<len(stream): cname=stream[1:e].decode('latin1'); cls=D._FP_CLASS_NAMES.get(stream[e+1],f"code{stream[e+1]}"); props=stream[e+2:]
   p,good,err=parse(props,cls)
   if good: ok+=1
   else: fail+=1; k=err.split(' @')[0]; errs[k]+=1; examples.setdefault(k,(s['name'],f['name'],cname,cls,err,props[:80].hex()))
 print(s['name'],'ok',ok,'fail',fail,'errs',errs.most_common(12))
 for k,v in list(examples.items())[:12]: print(' ',k,v)
