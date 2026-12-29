#!/usr/bin/env python3
import json,collections
raw=json.load(open("eventmap_raw.json"))
COMMON={-1:"Click",-2:"DblClick",-3:"DragDrop",-4:"DragOver",-5:"GotFocus",-6:"KeyDown",-7:"KeyPress",-8:"KeyUp",-9:"LostFocus",-10:"MouseDown",-11:"MouseMove",-12:"MouseUp",-13:"LinkError",-14:"LinkOpen",-15:"LinkClose",-16:"LinkNotify",-17:"Change"}
def evname(s):
 if s.startswith("common "):return COMMON[int(s.split()[1])]
 return s.split("'")[1]
out={}
for ver,label in ((2,"VB2"),(3,"VB3")):
 out[ver]={}
 for cls,maps in raw[label].items():
  ev=[evname(r[1]) for r in maps.get("event",[]) if r[1]!="END"]
  if ev:out[ver][cls]=ev
print("_VB23_STD_EVENTS = {")
for ver in (2,3):
 print(f" {ver}: {{")
 for cls,ev in out[ver].items():print(f"  {cls!r}: {ev!r},")
 print(" },")
print("}")
vbx=json.load(open("vbx_events.json"))
print("_VB23_VBX_EVENTS = {")
for cls,variants in sorted(vbx.items()):
 # dedupe by event name tuple, keep types from variant with most typed
 seen={}
 for v in variants:
  names=tuple(e["name"] for e in v["events"])
  typed=sum(1 for e in v["events"] if e["types"])
  if names not in seen or typed>seen[names][0]:seen[names]=(typed,v["events"])
 lst=[]
 for names,(typed,evs) in seen.items():
  lst.append([(e["name"],e["types"]) if e["types"] else e["name"] for e in evs])
 print(f" {cls!r}: {lst!r},")
print("}")
