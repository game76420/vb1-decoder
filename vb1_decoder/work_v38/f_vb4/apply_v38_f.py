#!/usr/bin/env python3
"""v38 F路 patch 套用驗證：備份+patch 應 byte-identical 於副本。
整合順序建議：C 路 patch 先、F 路後。F 的 detect_vb_version 回
(4,'VB40016') 後，C 路 scan 的 vb4 轉介分支變 dead code（無害）；
只套 F 不套 C，scan 仍辨識 VB4 16-bit。"""
import subprocess,os,shutil,sys
HERE=os.path.dirname(os.path.abspath(__file__))
ok=True
for base,patch,copy in [("backup_v37_decoder.py","patch_decoder.diff","vb1_decoder.py"),
                        ("backup_v37_gui.py","patch_gui.diff","vb1_gui.py")]:
 d=os.path.join(HERE,"verify"); os.makedirs(d,exist_ok=True)
 tgt=os.path.join(d,copy); shutil.copy(os.path.join(HERE,base),tgt)
 r=subprocess.run(["patch","-s",tgt,os.path.join(HERE,patch)])
 same=open(tgt,'rb').read()==open(os.path.join(HERE,copy),'rb').read()
 print(copy,"patch rc",r.returncode,"byte-identical",same); ok&=same
sys.exit(0 if ok else 1)
