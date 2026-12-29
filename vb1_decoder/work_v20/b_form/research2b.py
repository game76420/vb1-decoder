#!/usr/bin/env python3
import os,sys,hashlib,collections,struct,re
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));sys.path.insert(0,ROOT);sys.path.insert(0,os.path.join(ROOT,'work_v19'))
import vb1_decoder as D
from research_vbx_model import find_models,strings_in
# relaxed pprops: allow name ptr into middle of string (read cstring at ptr)
def cstr(d,off):
    if not (0<=off<len(d)): return None
    end=d.find(b'\x00',off)
    if end<0: end=len(d)
    s=d[off:end]
    try: return s.decode('latin1')
    except: return None
def parse_pprops_relaxed(d,pp):
    if not (0<pp<len(d)-4): return None
    out=[]
    for k in range(160):
        if pp+2*k+2>len(d): return None
        v=struct.unpack_from('<H',d,pp+2*k)[0]
        if v==0: return out if len(out)>=4 else None
        if v>=0xFF00:
            code=v-0x10000
            if code<-80: return None
            out.append((k,{ -1:'Name',-2:'Index',-10:'Enabled',-11:'Visible',-13:'Caption',-14:'FontName',-20:'TabIndex'}.get(code,f'common{code}')))
        elif v+2<=len(d):
            np=struct.unpack_from('<H',d,v)[0];name=cstr(d,np)
            if not name or not re.fullmatch(r"\(?[A-Za-z][\w ]*\)?",name): return None
            out.append((k,name))
        else: return None
    return None
def find_models_relaxed(path):
    data=open(path,'rb').read()
    try: ne=D.NEFile(data)
    except Exception: return []
    if not (1<=ne.autodata<=len(ne.segments)): return []
    d=ne.segment_bytes(ne.segments[ne.autodata-1]);strings=strings_in(d);models=[]
    for off in range(0,len(d)-10,2):
        defname_ptr,class_ptr,parent_ptr,pp,pe=struct.unpack_from('<5H',d,off)
        cls=strings.get(class_ptr)
        if not cls or not re.fullmatch(r"[A-Za-z][\w]*",cls): continue
        if defname_ptr and defname_ptr not in strings: continue
        if parent_ptr and parent_ptr not in strings: continue
        props=parse_pprops_relaxed(d,pp)
        if not props: continue
        # require Name/Index at 0/1 to avoid false positives
        if [n for _,n in props[:2]]!=['Name','Index']: continue
        models.append({'class':cls,'defname':strings.get(defname_ptr),'parent':strings.get(parent_ptr),'props':props,'off':off})
    best={}
    for m in models:
        if m['class'] not in best or len(m['props'])>len(best[m['class']]['props']): best[m['class']]=m
    return list(best.values())

vbx={}
for base,dirs,files in os.walk(ROOT):
    if 'work_v20' in base: continue
    for fn in files:
        if fn.lower().endswith('.vbx'):
            p=os.path.join(base,fn);h=hashlib.sha256(open(p,'rb').read()).hexdigest()
            vbx.setdefault(h,[]).append(os.path.relpath(p,ROOT))
print('unique VBX',len(vbx))
allm={}
for h,paths in sorted(vbx.items(),key=lambda kv:kv[1][0]):
    ms=find_models_relaxed(os.path.join(ROOT,paths[0]))
    old=find_models(os.path.join(ROOT,paths[0]))
    if len(ms)!=len(old):
        print('DIFF',paths[0],'old',[m['class'] for m in old],'relaxed',[m['class'] for m in ms])
    for m in ms:
        sig=tuple(n for _,n in m['props'])
        allm.setdefault(m['class'],collections.Counter())[sig]+=1
print('\nall MODEL classes',len(allm))
for cls in sorted(allm):
    for sig,n in allm[cls].most_common():
        ev={name:i for i,name in enumerate(sig) if name in ('Enabled','Visible','Caption','FontName','TabIndex')}
        print(f"{cls:20s} x{n} nprops={len(sig)} {ev} props={list(sig)}")
