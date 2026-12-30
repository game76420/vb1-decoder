#!/usr/bin/env python3
"""驗 patch 套回 v28 基線與副本逐位相同。"""
import os,shutil,subprocess,tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as td:
 shutil.copy(os.path.join(HERE,'backup_v28_decoder.py'),os.path.join(td,'vb1_decoder.py'))
 subprocess.run(['patch','-p1','-i',os.path.join(HERE,'vb_decoder_v29_e.patch')],cwd=td,check=True,capture_output=True,text=True)
 a=open(os.path.join(td,'vb1_decoder.py'),'rb').read(); b=open(os.path.join(HERE,'vb1_decoder.py'),'rb').read()
 print('PATCH_REPRO_OK' if a==b else 'PATCH_REPRO_MISMATCH',len(a),len(b))
