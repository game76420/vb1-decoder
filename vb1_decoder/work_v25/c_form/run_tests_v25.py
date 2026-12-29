#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""以 pkg_after 副本模組預載後執行主目錄測試檔（測試檔本身不改）。"""
import os,sys,runpy
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.abspath(os.path.join(HERE,'..','..')))
sys.path.insert(0,os.path.join(HERE,'pkg_after'))
import vb1_decoder,vb1_gui  # noqa
print('decoder module',vb1_decoder.__file__)
print('gui module',vb1_gui.__file__)
test=sys.argv[1]
sys.argv=[test]
runpy.run_path(os.path.join(ROOT,test),run_name='__main__')
