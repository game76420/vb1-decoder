import collections,sys,string
sys.path.insert(0,'.'); import vb1_decoder as D
data=open('../../work_v31/c_ide_ne/samples/WINLITE.EXE','rb').read()
ne=D._ne_parse(data); lay=D.winlite_layout(data)
streams={s['index']:data[s['offset']:s['offset']+i['stream_end_inferred']] for s,i in zip(ne['segments'],lay['segments'])}
def score(b):
 return sum(1 for x in b if x==0 or 32<=x<127)/len(b), b.count(0)/len(b)
s=streams[3]
print("seg3 raw score",score(s))
# period candidates from autocorr; key from tail assuming zero plaintext, phase anchored at tail start
for period in (23,26,3):
 tail=s[-period*4:-8]  # avoid final bytes
 # build key by majority vote per phase assuming zero plaintext in tail region
 key=[]
 region=s[5546:5546+23*20]
 for ph in range(period):
  vals=[region[i] for i in range(ph,len(region),period)]
  key.append(collections.Counter(vals).most_common(1)[0][0])
 for mode in ('xor','sub','add'):
  for anchor in (5546,0):
   out=bytes(((b^key[(i-anchor)%period]) if mode=='xor' else (b-key[(i-anchor)%period])&255 if mode=='sub' else (b+key[(i-anchor)%period])&255) for i,b in enumerate(s))
   print(period,mode,anchor,[round(x,3) for x in score(out)],out[:48])
# seg2 period 12/2 similarly: no known zero region; try key=most common per phase? skip, print phase histograms top
s2=streams[2]; print("seg2 raw",score(s2))
for period in (2,12):
 for ph in range(period):
  c=collections.Counter(s2[ph::period]); print(f"seg2 p{period} ph{ph} top",c.most_common(3))
