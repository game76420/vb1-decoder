#!/usr/bin/env python3
import json, collections, os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
WIDTH={"Integer":2,"Long":4,"Single":4,"Double":8,"Currency":8,"String":4,"Any":4}
CODE={"Integer":"I","Long":"L","String":"S","Any":"A","Single":"F","Double":"D","Currency":"C"}
def normdll(d):
    d=(d or "").lower()
    for suf in (".exe",".dll",".drv",".vbx","."):
        if d.endswith(suf): d=d[:-len(suf)];break
    return d.rsplit("\\",1)[-1]
def encode(sig):
    out=[]
    for t,bv in sig:
        if t not in CODE: return None
        c=CODE[t]
        if not bv and c!="A": c=c.lower()
        out.append(f"{c}{WIDTH[t]}")
    return ",".join(out)
D=json.load(open(os.path.join(os.path.dirname(__file__),'census_donors.json')))
tr=json.load(open(os.path.join(ROOT,'work_v28/b_declare/transfer_table_v28.json')))
alias0=json.load(open(os.path.join(ROOT,'work_v28/b_declare/alias_table_v28.json')))
arg0=json.load(open(os.path.join(ROOT,'work_v28/b_declare/argnames_table_v28.json')))
# VB2/3 typed donors
donors=collections.defaultdict(set); dsamp=collections.defaultdict(set)
for r in D:
    if r['ver']==1: continue
    for d in r['declares']:
        if d.get('signature_typed_complete') and d.get('nargs') is not None:
            k=f"{normdll(d.get('dll'))}|{(d.get('name') or '').lower()}|{d['nargs']}"
            spec=encode([(a['type'],a['byval']) for a in d['arg_types']])
            if spec is not None:
                donors[k].add(spec); dsamp[k].add(r['name'])
new_ab={}; conflict_ab=[]; same_ab=0; diff_ab=[]
for k,sigs in sorted(donors.items()):
    if len(sigs)!=1: conflict_ab.append((k,sigs,dsamp[k])); continue
    spec=next(iter(sigs))
    if k in tr:
        if tr[k][0]==spec: same_ab+=1
        else: diff_ab.append((k,tr[k],spec,sorted(dsamp[k])))
    else:
        src='A' if len(dsamp[k])>=2 else 'B'
        new_ab[k]=(spec,len(dsamp[k]),src,sorted(dsamp[k]))
print('extra VB23 typed keys',len(donors),'new',len(new_ab),collections.Counter(v[2] for v in new_ab.values()),
      'same existing',same_ab,'diff existing',len(diff_ab),'internal conflict',len(conflict_ab))
for k,v in new_ab.items(): print(' NEWAB',k,v)
for x in diff_ab: print(' DIFFAB',x)
for x in conflict_ab: print(' CONFLICTAB',x)
# VB1 C donors
cdon=collections.defaultdict(set); csamp=collections.defaultdict(set)
alias=collections.defaultdict(set); argnames=collections.defaultdict(set)
for r in D:
    if r['ver']!=1: continue
    for d in r['declares']:
        dll=normdll(d.get('dll'))
        export=(d.get('alias') or d.get('name') or '').lower()
        if export and d.get('nargs') is not None and len(d.get('args') or [])==d['nargs']:
            spec=encode([(a['type'],a['byval']) for a in d['args']])
            if spec is not None:
                k=f"{dll}|{export}|{d['nargs']}"
                cdon[k].add(spec); csamp[k].add(r['name'])
        if d.get('alias') and d['alias'].lower()!=(d.get('name') or '').lower():
            alias[f"{dll}|{d['alias'].lower()}"].add(d['name'])
        names=tuple(a.get('name') for a in d.get('args') or [])
        if export and names and all(names) and d.get('nargs')==len(names):
            argnames[f"{dll}|{export}|{len(names)}"].add(names)
new_c={}; same_c=0; diff_c=[]; conflict_c=[]
for k,sigs in sorted(cdon.items()):
    if len(sigs)!=1: conflict_c.append((k,sigs,sorted(csamp[k]))); continue
    spec=next(iter(sigs))
    if k in tr or k in new_ab:
        ex=tr.get(k,new_ab.get(k))
        if ex[0]==spec: same_c+=1
        else: diff_c.append((k,ex,spec,sorted(csamp[k])))
    else:
        new_c[k]=(spec,len(csamp[k]),'C',sorted(csamp[k]))
print('extra VB1 C keys',len(cdon),'new',len(new_c),'same existing/newab',same_c,'diff',len(diff_c),'internal conflict',len(conflict_c))
for k,v in new_c.items(): print(' NEWC',k,v)
for x in diff_c: print(' DIFFC',x)
for x in conflict_c: print(' CONFLICTC',x)
# alias / argnames
new_alias={}; diff_alias=[]
for k,v in sorted(alias.items()):
    if len(v)!=1: print(' ALIASCONFLICT',k,v); continue
    val=next(iter(v))
    if k in alias0:
        if alias0[k]!=val: diff_alias.append((k,alias0[k],val))
    else: new_alias[k]=val
print('alias extra keys',len(alias),'new',len(new_alias),'diff existing',diff_alias)
for k,v in new_alias.items(): print(' NEWALIAS',k,v)
new_arg={}; diff_arg=[]
for k,v in sorted(argnames.items()):
    if len(v)!=1: continue
    val=list(next(iter(v)))
    if k in arg0:
        if arg0[k]!=val: diff_arg.append((k,arg0[k],val))
    else: new_arg[k]=val
print('argnames extra keys',len(argnames),'unique',sum(1 for v in argnames.values() if len(v)==1),
      'new',len(new_arg),'diff existing',len(diff_arg))
for k,v in new_arg.items(): print(' NEWARG',k,v)
for x in diff_arg: print(' DIFFARG',x)
json.dump({'new_ab':new_ab,'new_c':new_c,'new_alias':new_alias,'new_argnames':new_arg},
          open(os.path.join(os.path.dirname(__file__),'donor_new.json'),'w'),ensure_ascii=False,indent=1)
