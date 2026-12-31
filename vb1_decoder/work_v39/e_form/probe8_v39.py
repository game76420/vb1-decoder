import pickle,collections,re
rows=pickle.load(open('rows_before.pkl','rb'))
mt=collections.Counter(); ex={}
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   if c.get('class_name')=='Menu':
       m=c.get('menu') or {}; t=m.get('unknown_tail')
       if t:
           pat=re.sub(r'[0-9a-f]{2}','..',t)
           # classify: 0c + 4B + ff01/ff00 prefix within 8B capture
           kind='other'
           if t.startswith('0c') and t[10:14] in ('ff01','ff00'): kind='0c_i32_then_end'
           elif t.startswith('ffff01') or t.startswith('ffff00'): kind='ff_then_end'
           mt[(kind,t[:2])]+=1; ex.setdefault(kind,(r['sample'],c.get('name'),t))
print(mt); print(ex)
