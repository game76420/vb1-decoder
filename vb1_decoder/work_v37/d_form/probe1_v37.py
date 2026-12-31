# 盤點 v36 rows_after 長尾分布(同92支分母)
import pickle, collections
rows=pickle.load(open('../../work_v36/d_form/rows_after.pkl','rb'))
print('samples',len(rows),'errors',sum(1 for r in rows if r.get('error')))
cls=collections.Counter(); zcls=collections.Counter(); fontcls=collections.Counter(); colcls=collections.Counter()
parsefail=collections.Counter(); geomnone=collections.Counter(); keys=collections.Counter()
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   cls[c.get('class_name')]+=1
   for k in c: keys[k]+=1
print('classes',len(cls))
for k,v in cls.most_common(60): print(v,k)
print('control keys:',keys.most_common())
# sample control dump
for r in rows:
 for f in r['forms']:
  if f['controls']:
   import pprint; pprint.pprint(f['controls'][0]); raise SystemExit
