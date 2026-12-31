#!/usr/bin/env python3
"""v38 F路 VB4 16-bit 測試（只靜態分析）。"""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..","..")); sys.path.insert(0,HERE)
import vb1_decoder as D
fails=[]
def check(n,c,d=""):
 print(("PASS " if c else "FAIL ")+n+(f"  {d}" if d else ""))
 if not c: fails.append(n)
p=os.path.join(ROOT,"work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE")
rep=D.analyze(p)
check("辨識 VB4",rep["vb_version"]==4)
check("表單 4/IID 4",rep["totals"]["forms"]==4 and rep["totals"]["iid_forms"]==4)
check("控制項全命名",rep["totals"]["controls_named"]==rep["totals"]["controls_total"]==65)
check("專案名 Project1",rep["project"]["name"]=="Project1")
check("公開成員 ChangeWord",rep["public_members"]==["ChangeWord"])
check("p-code 敘述未解明標",rep["totals"]["pseudo_restored"]==0)
check("scan VB4 p-code",D.scan_format(p).get("vb_version")==4)
sz=os.path.join(ROOT,"work_v38/f_vb4/samples/QUOTE10_ZIP/extracted/QUOTEDAY.EX_")
check("SZDD .EX_ 直掃 VB4",D.scan_format(sz).get("vb_version")==4)
ba=os.path.join(ROOT,"work_v38/f_vb4/samples/APHVB423_ZIP/extracted/VB4CONST.BA_")
txt,_=D.decompress_mscompress(open(ba,'rb').read())
check("SZDD cur0 修正文字正確",b"VISUAL BASIC 4.0" in txt and txt.count(b"Global Const")==848)
check("KWAJ cur0 合成",D._ms_lzss(bytes([7])+b"ABC"+bytes([0xEE,0xF0]),6,cur0=0xFEE)==b"ABCABC")
print("FAIL",fails) if fails else print("ALL PASS")
sys.exit(1 if fails else 0)
