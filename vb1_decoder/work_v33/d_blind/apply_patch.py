#!/usr/bin/env python3
"""驗 patch_decoder.diff 套回 v32 基線與副本逐位相同。"""
import os,shutil,subprocess,tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as td:
 shutil.copy(os.path.join(HERE,'backup_v32_decoder.py'),os.path.join(td,'vb1_decoder.py'))
 subprocess.run(['patch','vb1_decoder.py','-i',os.path.join(HERE,'patch_decoder.diff')],cwd=td,check=True,capture_output=True,text=True)
 a=open(os.path.join(td,'vb1_decoder.py'),'rb').read(); b=open(os.path.join(HERE,'vb1_decoder.py'),'rb').read()
 print('PATCH_REPRO_OK' if a==b else 'PATCH_REPRO_MISMATCH',len(a),len(b))
