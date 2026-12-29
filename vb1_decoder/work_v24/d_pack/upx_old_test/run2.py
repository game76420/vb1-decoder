import os,shutil,subprocess,sys,json,collections
sys.path.insert(0,'.'); import vb1_decoder as v
SRC='../../work_v23/a_upx/samples'
plan=[('3.91','hello64.exe',[]),('3.91','hello64.exe',['--lzma']),
('3.91','libtest64.dll',[]),('3.91','libtest64.dll',['--nrv2e']),
('3.96','hello64.exe',[]),('3.96','libtest64.dll',['--nrv2d'])]
for base in ['vb6like.exe','vb6_norsrc.exe','vb6_noreloc.exe','noimp32.exe','vb6_overlay.exe','vb6_icon3.exe']:
 for opt in [[],['--nrv2b'],['--nrv2d'],['--nrv2e'],['--lzma'],['--best'],['-1']]:
  plan.append(('3.96',base,opt))
results=json.load(open('upx_old_test/results.json')) if os.path.exists('upx_old_test/results.json') else []
done={(r['ver'],r['base'],r['opt']) for r in results}
for ver,base,opt in plan:
 if (ver,base,'_'.join(opt).replace('-','') or 'default') in done: continue
 tool=f'tools_upx_old/upx-{ver}-amd64_linux/upx'
 src=os.path.join(SRC,base); orig=open(src,'rb').read()
 tag='_'.join(opt).replace('-','') or 'default'
 work=f'upx_old_test/w_{ver}_{base}_{tag}'
 shutil.copy(src,work)
 r=subprocess.run([tool,'-qq','-f']+opt+[work],capture_output=True,text=True,timeout=30)
 if r.returncode!=0:
  results.append(dict(ver=ver,base=base,opt=tag,pack='fail')); print('packfail',ver,base,tag); continue
 packed=open(work,'rb').read(); ph=v.find_upx_pack_header(packed)
 ref=work+'_ref'; shutil.copy(work,ref)
 r2=subprocess.run([tool,'-qq','-d','-f',ref],capture_output=True,text=True,timeout=30)
 refdata=open(ref,'rb').read() if r2.returncode==0 else None
 try: out,info=v.unpack_upx_pe(packed); ok=True; err=''
 except Exception as e: out=None; ok=False; err=str(e)
 results.append(dict(ver=ver,base=base,opt=tag,pack='ok',ph_version=ph['version'] if ph else None,
  method=ph['method_name'] if ph else None,filter=ph['filter'] if ph else None,
  ver_str=ph['upx_version_str'] if ph else None,unpack_ok=ok,err=err,
  eq_ref=(out==refdata) if out is not None and refdata is not None else None,
  eq_orig=(out==orig) if out is not None else None,packed_size=len(packed),
  diff_ref=sum(1 for a,b in zip(out,refdata) if a!=b) if out is not None and refdata else None,
  diff_orig=sum(1 for a,b in zip(out,orig) if a!=b) if out is not None else None))
 print(ver,base,tag,ok,results[-1]['eq_ref'],flush=True)
 os.remove(work)
 if os.path.exists(ref): os.remove(ref)
 json.dump(results,open('upx_old_test/results.json','w'),ensure_ascii=False,indent=1)
print(collections.Counter((r['ver'],r['pack'],r.get('unpack_ok'),r.get('eq_ref')) for r in results))
print(collections.Counter((r['ver'],r.get('ph_version'),r.get('method')) for r in results if r['pack']=='ok'))
