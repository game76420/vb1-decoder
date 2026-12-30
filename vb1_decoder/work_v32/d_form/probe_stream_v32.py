import sys; sys.path.insert(0,'pkg_before'); import vb1_gui as gui
orig=gui._fp_appearance
targets=set(sys.argv[3].split(','))
def wrap(stream,cls):
 r=orig(stream,cls)
 if cls in targets:
  print(cls,'len',len(stream),'hex',stream[:220].hex(),'parse_ok',r.get('parse_ok'),r.get('parse_error'),'props',r.get('props'))
 return r
gui._fp_appearance=wrap
rep=gui.decode_file(sys.argv[1],sys.argv[2])
forms=gui.form_preview_data(rep,sys.argv[1])
print('forms',len(forms))
