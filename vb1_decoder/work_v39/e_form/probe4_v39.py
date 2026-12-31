import pickle, collections, json
rows=pickle.load(open('../../work_v38/d_form/rows_after.pkl','rb'))
want={'VBX:vsInForm','VBX:VBAScroll','VBX:VideoSoftAwk','VBX:CSFORM','VBX:CSPict','VBX:MsgBlaster','VBX:CGroupBox','VBX:TxtWnd','VBX:PictureClip','VBX:CommonDialog','VBX:MhInvisible','VBX:VBMailslots','VBX:SSMenu','VBX:VBMsg','VBX:Init'}
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   if c.get('class_name') in want:
    app=c.get('appearance') or {}
    print(r['sample'],f['name'],c['class_name'],c.get('name'),'geom',c.get('geometry'),'parse',app.get('parse_ok'),app.get('parse_error'),'props',app.get('props'),'conf',app.get('confidence'),'en/vis',app.get('enabled'),app.get('visible'))
