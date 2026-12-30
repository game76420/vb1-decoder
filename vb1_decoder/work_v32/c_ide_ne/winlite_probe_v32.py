import collections,math,struct,sys,json,zlib
sys.path.insert(0,'.')
import vb1_decoder as D
data=open('../../work_v31/c_ide_ne/samples/WINLITE.EXE','rb').read()
lay=D.winlite_layout(data); print(json.dumps(lay,ensure_ascii=False,indent=1)[:3000])
ne=D._ne_parse(data)
for seg,info in zip(ne['segments'],lay['segments']):
 body=data[seg['offset']:info['boundary_inferred']]
 stream=body[:info['stream_end_inferred']] if info['stream_end_inferred'] else body
 trailer=body[info['reloc_table_off']+2+info['reloc_count']*8:] if info['reloc_count'] else b''
 print(f"\nseg{seg['index']} decl={seg['length']} space={len(body)} stream={len(stream)} trailer={trailer.hex()}")
 c=collections.Counter(stream); n=len(stream)
 ent=-sum(v/n*math.log2(v/n) for v in c.values())
 chi=sum((c.get(i,0)-n/256)**2/(n/256) for i in range(256))
 print(f" entropy={ent:.3f} distinct={len(c)} chi2={chi:.0f} (df255, uniform~255) top={c.most_common(8)} zero={c[0]}")
 # autocorrelation equality rate lags 1..64 (short XOR key period would spike)
 rates=[]
 for lag in range(1,65):
  eq=sum(1 for i in range(n-lag) if stream[i]==stream[i+lag])/(n-lag)
  rates.append((eq,lag))
 print(" autocorr top lags",[(l,round(r,4)) for r,l in sorted(rates,reverse=True)[:5]],"base~",round(sum(v*v for v in c.values())/n/n,4))
 # trailer checksum hypotheses
 if trailer:
  for name,src in [('stream',stream),('body_without_trailer',body[:len(body)-len(trailer)]),('reloc',body[info['reloc_table_off']:len(body)-len(trailer)])]:
   print(f"  trailer vs {name}: sum8={sum(src)&0xff:02x} xor={__import__('functools').reduce(lambda a,b:a^b,src,0):02x} sum16={sum(src)&0xffff:04x} crc32={zlib.crc32(src)&0xffffffff:08x} adler={zlib.adler32(src):08x}")
  print("  trailer as u16s",[hex(x) for x in struct.unpack('<%dH'%(len(trailer)//2),trailer[:len(trailer)//2*2])])
 # reloc flags/type
 if info['reloc_count']:
  recs=[struct.unpack_from('<BBHHH',body,info['reloc_table_off']+2+i*8) for i in range(info['reloc_count'])]
  print("  reloc flags/type",collections.Counter((r[0],r[1]) for r in recs))
  print("  reloc offsets sorted?",[r[2] for r in recs]==sorted(r[2] for r in recs))
 # 01 07 06 pattern spacing (seg3)
 pat=b'\x01\x07\x06'; pos=[]; i=0
 while True:
  j=stream.find(pat,i)
  if j<0: break
  pos.append(j); i=j+1
 if pos:
  gaps=[b-a for a,b in zip(pos,pos[1:])]
  print(f"  010706 count={len(pos)} first={pos[:5]} gap hist={collections.Counter(gaps).most_common(8)}")
