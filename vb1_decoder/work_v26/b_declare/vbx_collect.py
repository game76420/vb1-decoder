import importlib.util, os, sys, json, struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
sys.path.insert(0,os.path.join(ROOT,'work_v21')); sys.path.insert(0,os.path.join(ROOT,'work_v19','b'))
from collect126 import plan126
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(os.path.abspath(__file__)),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
def cls_of(stream):
    if stream[:2] in (b'\xff\x09',b'\xff\x04') and len(stream)>2:
        end=stream.find(b'\xff',2)
        if end>2 and D._fp_printable(stream[2:end]):
            return 'VBX:'+stream[2:end].decode('latin1')
    if stream and stream[0]==0xFF and len(stream)>2:
        ln=stream[1]; name=stream[2:2+ln]
        if 2<=ln<=32 and len(name)==ln and D._fp_printable(name):
            return 'VBX:'+name.decode('latin1')
    return None
bad=json.load(open(os.path.join(ROOT,'work_v24/b_declare/ev_bad_samples.json')))
plan={n:(rel,ver) for n,rel,ver,g in plan126()}
streams=[]
for name in bad:
    rel,ver=plan[name]; exe=os.path.join(ROOT,rel)
    ne=D.NEFile(open(exe,'rb').read())
    for res in ne.resources:
        if res['type']!='RCDATA' or res['length']==0: continue
        blob=ne.resource_bytes(res)
        cand=[]
        if ver in (2,3):
            magic=b'\xff\xcc\x2b\x00' if ver==2 else b'\xff\xcc\x2c\x00'
            if blob[:4]!=magic: continue
            recs,anoms,*_=D._fp_parse_vb23_record_list(blob)
            cand=[r['stream'] for r in recs if r['stream']]
        else:
            if blob[:2]!=b'\x23\xcc': continue
            ln=blob[14] if len(blob)>14 else 0
            area_end=struct.unpack_from('<I',blob,5)[0]+9 if len(blob)>9 else len(blob)
            if not (0<area_end<=len(blob)): area_end=len(blob)
            caption,geometry=D._fp_parse_form_head(blob[15+ln:])
            records,end,complete=D._fp_vb1_seq_records(blob,area_end,geometry,15+ln)
            for rec in records:
                i=rec['off']; j=i+1
                while blob[j] in (1,2,3,5): j+=1
                payload=blob[j+4:i+rec['total']]
                for c in (1,3):
                    if c<len(payload):
                        nl=payload[c]
                        if 1<=nl<=40 and c+1+nl<=len(payload) and D._fp_printable(payload[c+1:c+1+nl]):
                            cand.append(payload[c+1+nl:]); break
        for stream in cand:
            cls=cls_of(stream)
            if not cls: continue
            props,ok,err=D._fp_parse_props(stream,cls)
            streams.append(dict(sample=name,ver=ver,cls=cls,stream=stream.hex(),parse_ok=ok,err=err))
    print(name,len(streams),flush=True)
print('vbx streams',len(streams),'unresolved',sum(1 for s in streams if not s['parse_ok']))
json.dump(streams,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vbx_streams.json'),'w'))
