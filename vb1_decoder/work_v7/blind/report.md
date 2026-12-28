# 第七輪新樣本盲測（VB2/VB3 各至少 1 支）

日期：2026-12-28。樣本只靜態分析、絕不執行；版本一律 NE import 實測。
樣本 exe/runtime 不打包、不上傳 GitHub；本目錄僅本機留存，
報告記錄來源與 SHA-256 供重現。

## 樣本

| 樣本 | 版（NE 實測） | exe 大小 | exe SHA-256 | 來源 |
|---|---|---:|---|---|
| GOLF.EXE（slgolf10） | VB2 VBRUN200 | 69,732 | `5fde911e75fbccfdc4378633c65b77b5954a9d22386bd441d8e4e203abfb3879` | https://archive.org/download/win3_slgolf10/slgolf10.zip （zip 51,057 B，SHA-256 `946ec57275de3a19f0a832f068dd83f89e42d4cfcafce7dc619e7fe1be509305`） |
| CARDWAR2.EXE（BENWARE Card War） | VB3 VBRUN300 | 332,191 | `6cb089c8eec00f8ea3bd53d962071b53fd230fe8126c95804df0841094a22123` | https://archive.org/download/benware-kid-games-windows/benware-kid-games-windows.zip （zip 163,535 B，SHA-256 `7271e8d0dfd46c26e1a4ac83a12715d4c220308d24d66c091d289912ea81fac0`） |
| CLOCKSOL.EXE（BENWARE Clock Solitaire） | VB3 VBRUN300 | 688,045 | `b77e1771c524a60ccf514812f363057a8162416e78385c0f18926c35e14cbab8` | 同上 |
| TTT.EXE（BENWARE Tic-Tac-Toe） | VB3 VBRUN300 | 347,822 | `9e99329e908c8fe7601fddaee917809f66ab314fc9404b2ed8cb1455ac629023` | 同上 |

排除候選（NE 實測非 VB，不冒充）：COOKIE.EXE（win3_COOKIE）、
HEARTS.EXE（win3_HEARTS）、YABWEYE.EXE（win3_YABWEYE）、
ATOMS.EXE（win3_atoms20）皆未匯入 VBRUN100/200/300。

## 結果（第七輪解碼器，runtime 用 work_v6/runtime 對應版）

| 樣本 | 完成度 | 程序 | token（精確語意） | 描述子身分/真名 | 真呼叫 | 陣列 | 偽 Basic | 事件真名 | 失步 |
|---|---:|---|---|---|---|---|---|---:|---:|
| GOLF (VB2) | 96.5% | 26/26 | 971（926 精確+39 家族） | 269/270、真名 12 | 19/19 直 | 8 | 118/150 | 1/8 | 0 |
| CARDWAR2 (VB3) | 88.2% | 29/29 | 3,392（2,869 精確） | 494/494、真名 0 | 39/39 直 | 127 | 192/519 | 8/13 | 0 |
| CLOCKSOL (VB3) | 87.8% | 39/39 | 3,333（2,871 精確） | 511/511、真名 0 | 38/38 直 | 107 | 161/490 | 6/11 | 0 |
| TTT (VB3) | 91.1% | 38/38 | 4,652（4,199 精確） | 435/435、真名 0 | 84/84 直 | 254 | 297/591 | 15/25 | 0 |

結論：新樣本程序切分/token 對齊/描述子身分/直呼叫對應皆成立，
無失步；VB3 盲測偽 Basic 較低（未知 token 較多，精確語意
84.6–90.3%），與 16 支已知樣本的落差誠實列出，不宣稱泛化無落差。
明細 `results.json`。
