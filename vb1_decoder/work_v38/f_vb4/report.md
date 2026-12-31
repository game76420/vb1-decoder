# 第三十八輪 F 路報告：VB4 16-bit（NE / VB40016.DLL）支援

## 結論
新增 VB4 16-bit **容器/表單/控制項解析（partial）**：辨識、表單/控制項
（名稱/類別/caption/幾何/選單階層）、TYPELIB 公開成員、字串字面值、
Declare 候選、偽 Basic 骨架、VERSION 4.00 專案匯出、GUI 表單預覽。
**p-code 敘述解碼未解（0%）明標**，不與 VB1–VB3 敘述嚴格口徑混算。
完成度估計 15.5%（容器/表單口徑，非敘述解讀率）。

## 樣本（11 支，NE import VB40016 證實，只靜態分析不打包）
詳 sources.json。QUOTEDAY/WORDADAY/APHVB423/RUMMY516/GINRUM16/
TDEMO40/T1VB416/T2VB416（近乎重複）/fishoot/ctltk16/SETUP1
（VB4 Setup Wizard 本身）。排除 VB4 32-bit 候選 8 支。
Runtime：VB40016.DLL 935,632 B SHA-256 c4f54f9e…b1d0（XASTRO ISO
靜態抽出，resident VB40016）；公開包不放，個人整合包本地放入。

## 盲測（v37 本體）
11/11：detect=None、supported=False、completion=0、forms=0。
C 路 patch 只補 scan 標示，不解析。

## Patch 後量化（quantify_vb4.json/log）
- 辨識 11/11（scan vb_version=4, p-code）；SZDD .EX_ 直掃亦辨識。
- 表單 56 張 vs _IID_ 57（ctltk16 含類別模組 CControls 無表單，
  56/56 表單名對上 IID）。
- 控制項 1,260/1,260 全命名；幾何 1,098（Menu/Timer 無幾何為
  正常缺漏）；caption 935；選單 148；表單 caption 49/56
  （無 caption 型表單不存）、表單幾何 56/56。
- 記錄鏈 anomalies=0（desync：表單層 0；p-code token desync/
  unknown/family 因敘述解碼未實作＝未解/不適用，不填 0 冒充）。
- p-code segment 84 個 1,210,000 B、字串字面值 11,153、
  公開成員 28、Declare 候選 16（推定）。
- 匯出 11/11 成功（.frm VERSION 4.00 + .vbp + Module1.bas 骨架
  + 復原報告，IDE 實開未測）。

## 連帶修正：SZDD LZSS 起始位置 bug
舊 _ms_lzss cur=0xFEE 對 SZDD 差 2 byte，match 全錯位（舊驗證只
驗長度）。以 VB4CONST.BAS 純文字定案 SZDD cur0=0xFF0、KWAJ 維持
0xFEE（合成串流驗證 kwaj_synthetic.log；KWAJ 真樣本未取得，
分流依舊文字驗證推定）。

## 證據分級
- 證實：NE import VB40016、THUN header、ffcc2d 表單記錄鏈、
  表單/控制項名稱與 class code、form caption/幾何、控制項
  caption/幾何（循序 prop）、Menu caption、_IID_ 對照、
  TYPELIB 名稱表（ffff…kind+name）、SZDD cur0、runtime hash。
- 推定：segment flags 角色、專案名/公開成員歸屬、Declare 候選、
  menu has_children、p-code segment 分類、完成度組件值。
- 未解：p-code 敘述/token/handler 表格（runtime 無 VB3 NEXT
  pattern、token 空間全異）、proc 切分/事件綁定/簽名、完整屬性
  propmap（font/color/visible 等）、OCX class 255、圖片 FRX
  匯出（pictures 計數 0）、IDE 實開、Windows 真機 GUI。

## 回歸
test_decoder 255 PASS ALL、test_gui 72 PASS/0 FAIL（副本模組，
regression*.log）。VB1/VB2/VB3 不退步（抽測既有套件，非全語料）。

## Patch 與套用
- patch_decoder.diff（770 行）、patch_gui.diff（130 行），
  apply_v38_f.py 驗證備份+patch byte-identical 於副本。
- 順序：C 路先、F 路後；F detect 回 (4,VB40016) 後 C scan vb4
  轉介分支 dead code 無害；只套 F 亦可辨識 VB4 16-bit。
- 主程式未直接修改。

## 競品對照 VB4 項建議寫法
「新增 VB4 16-bit 容器/表單/控制項解析（partial，p-code 敘述
未解）；競品 VB4 支援宣稱未實測，不宣稱超越；VB1–VB3 敘述
口徑不含 VB4，VB4 另列分母（11 支）。」

## 截圖建議（整合者）
1. 表單預覽：QUOTEDAY frmAbout（caption/Frame/Label/Button 齊）
   或 frmMain（選單階層 10）；路徑
   work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE
2. 次選 APHVB423 frmMain（Dir/Drive/File/List/Image）：
   work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE
3. 偽 Basic：QUOTEDAY 骨架，明標 p-code 程序體未解。
逐張分開截圖。
