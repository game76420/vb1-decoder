#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 回歸測試：以 pkg_after 模組預載跑主目錄 test_*.py（不改測試檔）。
用法 run_tests_v26.py <test_file>。GUI 測試需 Xvfb 外層。"""
import os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_after"))
import vb1_decoder  # noqa: E402,F401
import vb1_gui  # noqa: E402,F401
os.chdir(ROOT)
sys.argv = [sys.argv[1]]
runpy.run_path(os.path.join(ROOT, sys.argv[0]), run_name="__main__")
