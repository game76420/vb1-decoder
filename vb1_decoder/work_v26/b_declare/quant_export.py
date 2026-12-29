import importlib.util,os,sys,json,collections
from multiprocessing import Pool
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
CASES=[("main31_VB1_rodent","work_v3/orig/rodent.exe",1),("main31_VB2_Hangem","work_v6/samples/vb2/hangem/HANGEM.EXE",2),("main31_VB3_Bogle","work_v6/samples/vb3/bogle/BOGLE.EXE",3),("blind_VB1_CodeBreaker","work_v20/d_blind/samples/CodeBreaker/extracted/CODEBRK.EXE",1),("blind_VB2_Nails","work_v20/d_blind/samples/Nails/extracted/NAILS.EXE",2),("blind_VB3_WordsearchMania","work_v20/d_blind/samples/WordsearchMania/extracted/WS.EXE",3),("blindold_VB2_PIM","work_v11/blind/samples/win3_3dcal/extracted/PIM.EXE",2),("blindold_VB3_CalendarMaster","work_v11/blind/samples/CALMAST_ZIP/extracted/CALMAST.EXE",3)]
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
DEC=None
def init(p):
 global DEC
 s=importlib.util.spec_from_file_location("dec",p); DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def one(case):
 label,rel,ver=case; exe=os.path.join(ROOT,rel)
 r=DEC.analyze(exe,os.path.join(ROOT,RT[ver]))
 out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"exports_v26",label)
 st=DEC.export_project(exe,r,out)
 return label,{k:st.get(k) for k in ('parsed_props','exported_named','exported_comment','lost_props','resolved_props','resolved_by_kind','prop_named_ratio','prop_resolved_ratio','pictures','picture_sentinel','inferred_prop_names','declares','declares_comment')}
if __name__=='__main__':
 with Pool(4,initializer=init,initargs=(os.path.abspath(sys.argv[1]),)) as p: rows=p.map(one,CASES)
 agg=collections.Counter(); kinds=collections.Counter()
 for label,st in rows:
  print(label,st)
  for k in ('parsed_props','exported_named','exported_comment','lost_props','resolved_props','pictures','picture_sentinel','inferred_prop_names','declares','declares_comment'): agg[k]+=st.get(k) or 0
  kinds.update(st.get('resolved_by_kind') or {})
 agg['resolved_by_kind']=dict(kinds)
 agg['prop_named_ratio']=round(agg['exported_named']/agg['parsed_props'],4)
 agg['prop_resolved_ratio']=round((agg['exported_named']+agg['resolved_props'])/agg['parsed_props'],4)
 print('AGG',dict(agg))
 json.dump({'cases':rows,'agg':dict(agg)},open('quant_export_v26.json','w'),ensure_ascii=False,indent=1)
