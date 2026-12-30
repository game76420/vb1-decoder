#!/usr/bin/env python3
"""v29 B: apply edits to work copy vb1_decoder.py (not main)."""
import json, os, re
D=os.path.dirname(__file__)
path=os.path.join(D,'vb1_decoder.py')
src=open(path,encoding='utf-8').read()
new=json.load(open(os.path.join(D,'donor_new.json')))

def fmt_transfer(items):
    lines=[]
    items=sorted(items)
    for i in range(0,len(items),3):
        lines.append('    '+' '.join(f"{k!r}: {v!r}," for k,v in items[i:i+3]))
    return '\n'.join(lines)+'\n'

# --- transfer additions: B47 + C254 (donor expansion, extra corpus) ---
add=[]
for k,v in new['new_ab'].items():
    add.append((k,(v[0],v[1],v[2])))
for k,v in new['new_c'].items():
    add.append((k,(v[0],v[1],v[2])))
# E layer: published third-party declarations (inferred only)
E={
 # qcard.dll GLOBAL.BAS 1994-02-05 (qcard2 sample)
 'qcard|blockdrag|5':('I2,i2,I2,I2,I2',0,'E'),
 'qcard|endblockdrag|5':('I2,i2,I2,I2,I2',0,'E'),
 'qcard|returnblockdrag|5':('I2,i2,I2,I2,I2',0,'E'),
 'qcard|getfreedestination|1':('I2',0,'E'),
 'qcard|pointincardtop|2':('I2,I2',0,'E'),
 'qcard|setactivecard|1':('I2',0,'E'),
 # MicroHelp: VB1 donor JOURNAL muscle.vbx same Mh* function set
 # as recipient mhelp.vbx (cross-library, inferred)
 'mhelp|inp|1':('I2',1,'E'),
 'mhelp|out|2':('I2,I2',1,'E'),
 'mhelp|sadd|1':('s4',1,'E'),
 'mhelp|sseg|1':('s4',1,'E'),
 'mhelp|ssegadd|1':('s4',1,'E'),
 'mhelp|varptr|1':('A4',1,'E'),
 'mhelp|varseg|1':('A4',1,'E'),
 'mhelp|varsegptr|1':('A4',1,'E'),
}
add += list(E.items())
# D: GetTempDrive WIN31API.TXT
add.append(('kernel|gettempdrive|1',('I2',0,'D')))
# sanity: no existing key
existing=set(re.findall(r"'([a-z0-9_|\\.:-]+)': \('",src))
dup=[k for k,v in add if k in existing]
assert not dup, dup
anchor="    'winsock|closesocket|1': ('I2', 1, 'B'), 'winsock|wsacancelblockingcall|0': ('', 1, 'B'), 'winsock|wsaisblocking|0': ('', 1, 'B'),\n}\n"
assert anchor in src
comment=(
"    # 第二十九輪 B donor 擴池（plan269 中 plan147 外 122 支；\n"
"    # B=VB2/VB3 單 donor 呼叫端證據 47 條，C=VB1 Declare\n"
"    # 記錄真型別 254 條，衝突鍵不入）+ E 層公開第三方宣告\n"
"    # （qcard GLOBAL.BAS、MicroHelp muscle.vbx donor 同函數\n"
"    # 集對 mhelp.vbx，皆推定）+ D GetTempDrive\n"
"    # （WIN31API.TXT）。\n")
src=src.replace(anchor,anchor[:-2]+comment+fmt_transfer(add)+'}\n',1)

# --- alias: remove setfocus (expanded corpus conflict PutFocus/APISetFocus) ---
src=src.replace("    'user|loadcursor': 'LoadCursorByname', 'user|setfocus': 'PutFocus',\n",
                "    'user|loadcursor': 'LoadCursorByname',\n    # 第二十九輪 B：user|setfocus 擴池 donor 衝突\n    # （PutFocus/APISetFocus）不唯一，移除推定候選。\n",1)

# --- argnames additions + conflict removals ---
arg_add={k:v for k,v in new['new_argnames'].items() if not k.startswith('muscle|')}
arg_add.update({
 'qcard|blockdrag|5':['hWnd','nFirst','nNumCards','x','y'],
 'qcard|endblockdrag|5':['hWnd','nFirst','nNumCards','x','y'],
 'qcard|returnblockdrag|5':['hWnd','nFirst','nNumCards','x','y'],
 'qcard|getfreedestination|1':['nSource'],
 'qcard|setactivecard|1':['nCard'],
 'kernel|gettempdrive|1':['cDriveLetter'],
})
# remove conflict keys (expanded VB1 corpus, non-case diff)
for k in ('kernel|getsystemdirectory|2','kernel|getwindowsdirectory|2',
          'kernel|openfile|3','toolhelp|modulefirst|1',
          'toolhelp|modulenext|1','user|findwindow|2'):
    src2=re.sub(r" *'"+re.escape(k)+r"': \[[^\]]*\],",'',src,count=1)
    assert src2!=src,k
    src=src2
lines=[]
items=sorted(arg_add.items())
for i in range(0,len(items),2):
    lines.append('    '+' '.join(f"{k!r}: {v!r}," for k,v in items[i:i+2]))
anchor2="    'weputil|wepfame|2': ['hwnd', 'szApp'], 'weputil|wepscore|3': ['hwnd', 'szApp', 'score'],\n}\n"
assert anchor2 in src
src=src.replace(anchor2,anchor2[:-2]+
 "    # 第二十九輪 B：擴池 VB1 donor 引數名新增（唯一者；\n"
 "    # muscle 8 條名解析異常不入）+ qcard/GetTempDrive\n"
 "    # 公開宣告引數名（推定）；衝突鍵 6 條已移除。\n"+
 '\n'.join(lines)+'\n}\n',1)

# --- E source description ---
src=src.replace(
 '    "D": "Win16 API 標準 VB 宣告對照（API Viewer 慣例，未實測）",\n}',
 '    "D": "Win16 API 標準 VB 宣告對照（API Viewer 慣例，未實測）",\n'
 '    "E": "公開第三方宣告對照（廠商/範例宣告檔，推定）",\n}',1)

# --- norm dll basename (c:\\test\\mhelp.vbx -> mhelp) ---
src=src.replace(
 '''def _vb23_declare_norm_dll(dll):
    d = (dll or "").lower()''',
 '''def _vb23_declare_norm_dll(dll):
    # 第二十九輪 B：Lib 路徑取檔名（c:\\\\test\\\\mhelp.vbx
    # -> mhelp），與轉移表鍵口徑一致。
    d = (dll or "").lower().rsplit("\\\\", 1)[-1].rsplit("/", 1)[-1]''',1)

# --- transfer priority include E ---
src=src.replace('for _prio in ("D", "A", "C", "B"):',
                'for _prio in ("D", "E", "A", "C", "B"):',1)
src=src.replace('# B（單 donor 變體）唯一優先者推定 nargs',
                '# B（單 donor 變體）唯一優先者推定 nargs\n            # （第二十九輪 B 優先序 D>E>A>C>B）',1)

# --- totals transfer e ---
src=src.replace('for _src in ("a", "b", "c", "d"):',
                'for _src in ("a", "b", "c", "d", "e"):',1)

open(path,'w',encoding='utf-8').write(src)
print('transfer add',len(add),'argnames add',len(arg_add))
