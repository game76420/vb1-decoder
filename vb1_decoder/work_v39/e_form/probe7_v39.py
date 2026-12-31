import pickle,collections
rows=pickle.load(open('rows_before.pkl','rb'))
mt=collections.Counter(); ex={}
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   if c.get('class_name')=='Menu':
       m=c.get('menu') or {}; t=m.get('unknown_tail')
       if t:
           key=(t[:4],len(t)//2,(c.get('menu_evidence') or {}).get('basis_band'))
           mt[key]+=1; ex.setdefault(key,(r['sample'],f['name'],c.get('name'),c.get('caption'),t,m.get('event'),m.get('end')))
for k,v in mt.most_common(30): print(k,v,ex[k])
