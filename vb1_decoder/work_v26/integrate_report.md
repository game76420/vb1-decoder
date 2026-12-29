# VB 解碼器第二十六輪整合報告（繼續提升）

日期：2026-12-30。五路研究（a_stmt、b_declare、c_form、d_pack、
e_blind）patch 整合進主程式（GUI 共用段同步 B/C/E）。樣本/
runtime/VBX 只靜態分析、未執行、未打包、未上傳（個人整合包
含 runtime 只本地交付）。競品只學公開宣稱功能面，未拆核心、
未找破解，不宣稱超越未實測。

## 量化（整合後 quant_v26，227 支 desync 0）

| 組 | v25 | v26 |
|---|---|---|
| 全 206 支 restored | 365,901/394,002＝92.87% | 368,076/394,011＝**93.42%**（+2,175） |
| 主 31 VB2/VB3 | 99.09% / 99.66% | **99.34% / 99.67%** |
| 新盲測 21 支（VB1/VB2/VB3 各 7） | 93.39%（v25 本體，desync 1、parse_error 21） | 21,364/22,690＝**94.16%**，desync 0、parse_error 0 |
| 全 227 支 | — | 389,440/416,701＝**93.46%**，desync 0 |

測試：test_decoder 254 PASS、test_samples 215 PASS、
test_gui Xvfb 86 PASS。截圖 Xvfb 非真機，Windows 真機未測。

## 五路成果

- **A 敘述長尾**：VB2 數學 dispatch、SQR/Long Mod-Div-Mul/
  Currency 比較方向 handler 定案、field_string 兩形、seg3
  描述子模組歸屬；call_unresolved 661→0、family 379→189；
  完整簽名 80.35→**81.01%**（3,425/4,228）。
- **B Declare/屬性/VBX**：呼叫點寬度唯一解 85.1→**98.4%**
  （3,451/3,507）；型別完整含推定 35.1→**38.6%**、嚴格
  21.7%、跨樣本轉移（推定分開計）45.8%；Alias 未存明標；
  VBX EV 未解 43→**27**。
- **C 表單**：caption 缺存空字串、Image 透明底、THREED
  Font3D/Flood/ShadowColor、mnemonic 底線。九維度：v25
  口徑修前 57.82%、真證據修正保守 composite **60.45%**；
  本輪鏡像分級子帶（parsed font/border chrome/z 無重疊/
  menu 列）計入為 71.82%，兩口徑並列不擇高。溢出同模型
  5.36→4.99%；重疊 2,062 分類維持。
- **D 封裝/匯出**：**NE packer 真樣本**——OPTLOADER
  （SLR）真樣本解包 2/2 新增、PKLite NE 偵測證實 3/3、
  Shrinker NE 偵測 1/1（格式未解明標）；匯出檢查擴充，
  獨立嚴格檢查 **145,925/145,925**（v25：141,334）；
  IDE 實開未測。
- **E 盲測**：新 21 支（見上）；VB3 IF_FALSE_INT_C operand
  根因、ASSIGN_REF_MODE4、VBTOOLS/ImageMan 型別表。

## 競品對照（宣稱未實測）

做到：UPX/DOS/OPTLOADER 解包、DLL/OCX、散裝 .FRM、掃描/
復原報告。接近：事件簽名（完整 81.01%）、Declare、VB1
真名。部分：IDE 可開（未實測）、屬性。差距：敘述全語料
93.46% vs 宣稱 98.1%（口徑不同）。領先：免費開源 MIT、
繁中 GUI＋表單預覽、227 支量化、AI 說明、證據分級。

## 仍未解

IDE 實開、完整簽名非事件參數、Declare Alias、PKLite/
Shrinker/WinLite NE segment 格式、Tier B 長尾、z-order
有重疊推定、VB2/VB3 真名不在 exe、Windows 真機 GUI 未測。
