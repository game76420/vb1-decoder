#!/usr/bin/env python3
import collections, os, struct, sys, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
rt=open(RT,"rb").read(); ne=D.NEFile(rt,"VB40016")
seg=[s for s in ne.segments if s["index"]==50][0]; bb=ne.segment_bytes(seg)
def cstr(o):
    e=bb.find(b'\0',o); return bb[o:e].decode('latin1','replace')
# event descriptors
evdesc={}
for base in range(0x39e,0x5a4,14):
    flag,z,name,nparam,pbytes,types,z2=[struct.unpack_from("<H",bb,base+2*i)[0] for i in range(7)]
    evdesc[base+4]=(cstr(name),nparam,pbytes,types,flag)
    print(hex(base),cstr(name),"nparam",nparam,"pbytes",pbytes,"types@",hex(types),[bb[types+i] for i in range(nparam)] if types else [],"flag",flag)
print()
# scan arrays of evdesc pointers
i=0x5a4
while i<len(bb)-2:
    w=struct.unpack_from("<H",bb,i)[0]
    if w in evdesc or w==0:
        # collect run
        j=i; arr=[]
        while j<len(bb)-2:
            w=struct.unpack_from("<H",bb,j)[0]
            if w in evdesc: arr.append(evdesc[w][0]); j+=2
            elif w==0 and arr: break
            else: break
        if len(arr)>=1:
            print(hex(i),arr)
            i=j+2; continue
    i+=2
    if i>0x2000: break
