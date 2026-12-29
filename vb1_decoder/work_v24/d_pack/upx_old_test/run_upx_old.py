import os, shutil, subprocess, sys, hashlib, json
sys.path.insert(0,'.')
import vb1_decoder as v
BASES={'3.91':['hello64.exe','libtest64.dll'],'3.96':['vb6like.exe','vb6_norsrc.exe','vb6_noreloc.exe','hello64.exe','noimp32.exe','libtest64.dll','vb6_overlay.exe','vb6_icon3.exe']}
SRC='../../work_v23/a_upx/samples'
# dll in samples?
print(os.listdir(SRC))
tools={'3.91':'tools_upx_old/upx-3.91-amd64_linux/upx','3.96':'tools_upx_old/upx-3.96-amd64_linux/upx'}
opts_all=[[],['--nrv2b'],['--nrv2d'],['--nrv2e'],['--lzma'],['--best'],['-1']]
opts_small=[[],['--nrv2b'],['--lzma'],['--best']]
results=[]
for ver,tool in tools.items():
 for base in BASES[ver]:
  src=os.path.join(SRC,base)
  if not os.path.exists(src): continue
  orig=open(src,'rb').read()
  for opt in (opts_small if os.path.getsize(src)>50000 else opts_all):
   tag='_'.join(opt).replace('-','') or 'default'
   work=f'upx_old_test/{ver}_{base}_{tag}'
   shutil.copy(src,work)
   r=subprocess.run([tool,'-qq','-f']+opt+[work],capture_output=True,text=True,timeout=30)
   if r.returncode!=0:
    results.append(dict(ver=ver,base=base,opt=tag,pack='fail',err=r.stderr.strip()[-120:])); continue
   packed=open(work,'rb').read()
   ph=v.find_upx_pack_header(packed)
   # reference unpack with same tool
   ref=work+'_ref'; shutil.copy(work,ref)
   r2=subprocess.run([tool,'-qq','-d','-f',ref],capture_output=True,text=True,timeout=30)
   refdata=open(ref,'rb').read() if r2.returncode==0 else None
   try:
    out,info=v.unpack_upx_pe(packed)
    ok=True; err=''
   except Exception as e:
    out=None; ok=False; err=str(e)
   results.append(dict(ver=ver,base=base,opt=tag,pack='ok',
     ph_version=ph['version'] if ph else None,method=ph['method_name'] if ph else None,
     filter=ph['filter'] if ph else None,ver_str=ph['upx_version_str'] if ph else None,
     unpack_ok=ok,err=err,
     eq_ref=(out==refdata) if out is not None and refdata is not None else None,
     eq_orig=(out==orig) if out is not None else None,
     packed_size=len(packed),out_size=len(out) if out else None))
   os.remove(work)
   if os.path.exists(ref): os.remove(ref)
json.dump(results,open('upx_old_test/results.json','w'),ensure_ascii=False,indent=1)
print('done',len(results))
import collections
print(collections.Counter((r['ver'],r['pack'],r.get('unpack_ok'),r.get('eq_ref')) for r in results))
for r in results:
 if r['pack']!='ok' or not r.get('unpack_ok') or r.get('eq_ref') is False: print(r)
print('ph versions',collections.Counter((r['ver'],r.get('ph_version'),r.get('method')) for r in results if r['pack']=='ok'))
