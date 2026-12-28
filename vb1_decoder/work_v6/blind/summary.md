# VB2/VB3 真樣本盲測報告（任務A，2026-12-28）

解碼器：現版 `vb1_decoder.py`（未修改）。樣本與 runtime 只靜態分析、絕不執行。
版本證據一律 NE import 表實測（`work_v6/ne_import.py`，以 Rodent/Rattler 的 VBRUN100 驗證過解析正確），文件宣稱不算。


摘要：VB2 8 支、VB3 8 支全 NE import 實測驗證；現版解碼器盲測 16 支全 0.0%（模組辨識 0、未進入 token 解碼、正確警告非 VB1）；主因容器佈局改變（表單 RCDATA 魔數 FF CC 2B/2C、程式碼搬 NE code segment、符號池/程序鏈消失）。詳見 report.md。
