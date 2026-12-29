#!/usr/bin/env python3
"""靜態抽 VBX MODEL pevents：[defname][classname][parent][pprops][pevents]
pevents = u16 陣列 0 結尾；負值=共通事件代碼，正值=EVENTINFO 指標
（[name][nparam][bytes][param_types_ptr]... 同 runtime 事件描述子）。"""
import collections,hashlib,json,os,re,struct,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.dirname(__file__));import original as D
COMMON_EV={-1:"Click",-2:"DblClick",-3:"DragDrop",-4:"DragOver",-5:"GotFocus",-6:"KeyDown",-7:"KeyPress",-8:"KeyUp",-9:"LostFocus",-10:"MouseDown",-11:"MouseMove",-12:"MouseUp",-13:"LinkError",-14:"LinkOpen",-15:"LinkClose",-16:"LinkNotify",-17:"Change"}
def strings_in(d):
 out={}
 for m in re.finditer(rb"[\x20-\x7e]{2,}",d): out[m.start()]=m.group().decode("latin1")
 return out
def parse_events(d,pe,strings):
 if not (0<pe<len(d)-2):return None
 out=[]
 for k in range(80):
  if pe+2*k+2>len(d):return None
  v=struct.unpack_from("<H",d,pe+2*k)[0]
  if v==0:return out
  if v>=0xFF00:
   code=v-0x10000
   if code not in COMMON_EV:return None
   out.append(dict(name=COMMON_EV[code],common=code))
  elif v+8<=len(d):
   np,nparam,pbytes,ptypes=struct.unpack_from("<4H",d,v)
   name=strings.get(np)
   if not name or not re.fullmatch(r"[A-Za-z][\w]*",name):return None
   if nparam>8 or pbytes>32:return None
   types=[]
   if nparam and 0<ptypes<len(d)-2*nparam:
    types=[struct.unpack_from("<H",d,ptypes+2*i)[0] for i in range(nparam)]
   out.append(dict(name=name,nparam=nparam,bytes=pbytes,types=types,desc=v))
  else:return None
 return None
def parse_props_len(d,pp,strings):
 if not(0<pp<len(d)-4):return None
 n=0
 for k in range(200):
  if pp+2*k+2>len(d):return None
  v=struct.unpack_from("<H",d,pp+2*k)[0]
  if v==0:return n if n>=3 else None
  if v>=0xFF00:
   if v-0x10000<-80:return None
  elif v+2<=len(d):
   name=strings.get(struct.unpack_from("<H",d,v)[0])
   if not name or not re.fullmatch(r"\(?[A-Za-z][\w ]*\)?",name):return None
  else:return None
  n+=1
 return None
def find_models(path):
 data=open(path,"rb").read()
 try:ne=D.NEFile(data)
 except Exception:return []
 if not(1<=ne.autodata<=len(ne.segments)):return []
 d=ne.segment_bytes(ne.segments[ne.autodata-1]);strings=strings_in(d);models=[]
 for off in range(0,len(d)-10,2):
  defname,cls_p,parent,pp,pe=struct.unpack_from("<5H",d,off)
  cls=strings.get(cls_p)
  if not cls or not re.fullmatch(r"[A-Za-z][\w]*",cls):continue
  if defname and defname not in strings:continue
  if parent and parent not in strings:continue
  if parse_props_len(d,pp,strings) is None:continue
  ev=parse_events(d,pe,strings) if pe else []
  if ev is None:continue
  models.append(dict(cls=cls,defname=strings.get(defname),parent=strings.get(parent),events=ev,off=off))
 best={}
 for m in models:
  if m["cls"] not in best or len(m["events"])>len(best[m["cls"]]["events"]):best[m["cls"]]=m
 return list(best.values())
if __name__=="__main__":
 files={}
 for base,dirs,fs in os.walk(ROOT):
  if "work_v23" in base:continue
  for fn in fs:
   if fn.lower().endswith(".vbx"):
    p=os.path.join(base,fn);h=hashlib.sha256(open(p,"rb").read()).hexdigest()
    files.setdefault(h,[]).append(os.path.relpath(p,ROOT))
 print("unique VBX",len(files))
 allm={}
 for h,paths in sorted(files.items(),key=lambda kv:kv[1][0]):
  models=find_models(os.path.join(ROOT,paths[0]))
  for m in models:
   sig=tuple((e["name"],tuple(e.get("types") or ())) for e in m["events"])
   allm.setdefault(m["cls"],collections.Counter())[sig]+=1
   print(paths[0],m["cls"],"def",m["defname"],"parent",m["parent"],"events",[(e["name"],e.get("types")) for e in m["events"]])
 print("\n=== class variants ===")
 out={}
 for cls in sorted(allm):
  for sig,n in allm[cls].most_common():
   print(cls,"x",n,"nev",len(sig),[s[0] for s in sig])
   out.setdefault(cls,[]).append(dict(count=n,events=[dict(name=s[0],types=list(s[1])) for s in sig]))
 json.dump(out,open(os.path.join(os.path.dirname(__file__),"vbx_events.json"),"w"),ensure_ascii=False,indent=1)
