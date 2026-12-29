# 第二十四輪 B 路報告：Declare 對應鍵／屬性定案／VBX Enabled·Visible

## 結論先行

1. **VB2/VB3 Declare 對應鍵破解（證實）**：ext 描述子 `w23 = 90 + (Declare 池記錄 offset − pool_start)`，即池符號的全域符號表偏移（90 = 0x5A 符號表基底）；`w20` = 其 DLL 池記錄的符號偏移。v23 用的 `link == w23` 是雜湊鏈下一符號，屬誤配鍵，已廢棄。修前普查（v23 census 147 支、75 支有 Declare 池）驗證：池函式對上 ext 1,476/1,484、ext 對上池函式 1,516/1,531、DLL（w20）全對上 1,476/1,476。未對上主因三項皆已修（DLL 名誤分類、池解析截斷、ext 變體 w27=0x0102）。修後數字見量化節。
2. **屬性真名**：SSRibbon PictureDn/PictureDisabled、Label3D PictureUp/Down 誤型 i32 改 pic（PictureDn=382 恰等 payload 長度；舊誤型使串流在 BMP payload 處走不完）；VB1 Timer prop6 打包 Left/Top 拆出具名匯出（推定）；Menu 旗標、容器結構標記、圖片哨兵逐類定案並分開計 `resolved_props`，分母 parsed_props 不變、真名率與定案率雙口徑並列，不靠刪分母灌高。
3. **VBX Enabled/Visible**：殘餘主因是屬性串流未走完（圖片槽誤型），SSRibbon（30）＋Label3D（7）預期由 pic 修正解掉；另加 Mh3dButn/MhCommand/Grid/GRAPH/MhTool 圖片槽 pic variant（主表走不完才試、整鏈走完才採）。TxtWnd／AniPushButton／vsViewPort 無新證據維持未解。

## 1. Declare 對應鍵

### 證據鏈

- Spades27：BitBlt 池記錄相對池起點 +8 → 真 ext `w23=98`（9 引數、frame 20B、64 呼叫點，與 Win32 BitBlt 9 引數吻合）；BitBlt 的 `link=298` 指向 GetWindowDC 符號，舊法誤配 1 引數 ext。CreatePen 真 ext `w23=156`；MoveTo 真 ext `w23=323`（3 引數、回傳 Long），舊 link 法誤配 SelectObject 型 ext。GPPI `w23=208`（4 引數）、GPPS `w23=232`（6 引數）、sndPlaySound `w23=470`（2 引數）、waveOutGetNumDevs `w23=499`（0 引數），皆與已知 API 引數數吻合。
- `w20` 給真 DLL：User 符號 259、Kernel 197、MMSYSTEM.DLL 416、mmsystem. 486、COMMDLG.DLL 520。
- 同符號多 ext＝同一 Declare 在多模組宣告，合併證據（WritePrivateProfileString 兩筆 `w23=333` 皆 4 引數/frame 16B）。
- ext `w2` 增量＝函式名長＋4，支持模組符號表偏移；依 w2 排序即模組內宣告順序。

### 未對上三根因與修正

1. `.exe`/`.drv` DLL 名誤分類為函式（BubbleChart `gdi.exe`、SimpleLauncher `PSCRIPT.DRV`、OuijaWin `user.exe`、StockQuest／CardsMore25 `gdi.exe`）→ `is_dll` 增加 `.exe`/`.drv`/`.vbx`/路徑形。
2. ViaPrint 池解析截斷：DLL 名 `c:\test\mhelp.vbx` 含反斜線/冒號被拒，後續 15 函式全漏 → 名稱允許 `\`、`:`。
3. WallpaperManager 3 函式 ext 為 `w27=0x0102` 變體，舊判準只收 `0x0100` → 收兩者；全 147 支放寬掃描僅新增該 6 筆，無其他假陽性。

### nargs 與簽名口徑（誠實分級）

- nargs 優先呼叫點證實；已知 716（VB2 301、VB3 415），衝突 2 例（Cloner CascadeChildWindows、TileChildWindows 各有 1/2 引數呼叫，明列不掩蓋）。
- 無呼叫點時以 ext `w12` 區塊大小推定：表頭依 DLL 名長 `{4:16,5:18,6:18,7:20,8:22,9:22,10:24,11:24,12:26}`＋8B/引數；呼叫點已知者驗證差恰等表頭 568/634，可整除推定精確率 568/(568+22)=96.3%，其餘 44 不可整除。w12 推定明標 `nargs_source`，不計證實。
- `signature_complete=True` 僅限核心簽名證實：名稱/Lib（符號鍵）＋kind/回傳（w6）＋nargs（呼叫點）。逐引數型別/ByVal/引數名未解，簽名以 `argN As Any` 呈現；與 VB1 含型別完整口徑分開揭露，不混算。
- Alias 未解，池名推定為匯出名。

## 2. 屬性真名逐類定案

v23 八支匯出口徑：parsed 5,244、named 4,849（92.47%）、comment 395、lost 0。殘餘逐類處置：

| 類別 | 數量（census 369 口徑） | 處置 | 分級 |
|---|---|---|---|
| Form/PictureBox prop66/98/64 值 0 | 198+20+1 | 容器串流結構標記（pid 超出 runtime propmap、值恆 0、僅容器、恆在列尾） | 推定 resolved |
| Form Icon 哨兵 len=-1 | 43 | 名稱已知未設定，FRM 省略正確 | 證實 resolved |
| Label3D PictureUp/Down =0 | 48 | 改 pic 型別，0 為無圖哨兵 | 證實 resolved |
| Menu prop7/prop6 =255 | 27+6 | has_children/separator 旗標，已由巢狀/Caption="-" 編碼 | 證實 structural |
| SSRibbon PictureDn=382 | 12 | 改 pic 型別，382=payload 長，具名匯出 FRX | 證實 named |
| SSCommand Picture 哨兵 | 9 | 無圖哨兵 | 證實 resolved |
| Timer prop6（VB1） | 2 | 打包 Left/Top（0x07F80078→120/2040；0x05280060→96/1320）具名匯出 | 推定 named |
| ClfFld100 prop2=0x8080 | 1 | 幾何前標記 | 推定 structural |
| Form prop44/45=2 | 2 | 語意未定 | 維持未解 |

統計作法：新增 `resolved_props`/`resolved_by_kind` 與定案率 `(named+resolved)/parsed`，分母不變；真名率、名稱已知率、定案率三口徑並列。另修 `_exp_vbx_prop_name` MODEL 圖片真名優先於泛稱 Picture（PictureUp/PictureDn），PictureDnChange 旗標具名匯出。
單支驗證：WordsearchMania parsed 1,439→1,489（串流走完揭示更多屬性）、named 率 93.61%→94.22%、pictures 62→82、PictureUp/PictureDn 皆匯出 FRX；rodent Timer Left=120/Top=2040 匯出。

## 3. VBX Enabled/Visible

v23 GUI 同腳本 126 支：VBX EV 未解 115（v22 報告 112 為舊口徑）。殘餘主因串流未走完：SSRibbon 30（parse error `prop 66`＝BMP 'B'，pic 誤型實錘）、Grid 12、Mh3dButn 11、Label3D 7 等。修後 79，見量化節。
修正：SSRibbon/Label3D 圖片槽 pic 型別（主表）；Mh3dButn(32-35,40-42,50)/MhCommand(23,24)/Grid(39)/GRAPH(48)/MhTool(32-34) pic variant。GUI 共用 `_fp_*` 副本已同步同改，整合時兩邊一起套。
維持未解：TxtWnd（無 VBX 檔）、AniPushButton（MODEL 不可定位）、vsViewPort（Visible 雙槽歧義）。

## 量化（同口徑修前/修後）

### Declare（147 支語料；VB2/VB3 99 支重跑，VB1 未受本路變更影響沿用 v23）

| 指標 | 修前（v23） | 修後（v24 B） |
|---|---|---|
| VB2 Declare 池函式 | 417（名稱對應誤配、不計完整） | 430，符號鍵對上 ext 430/430 |
| VB3 Declare 池函式 | 1,067（同上） | 1,064，符號鍵對上 ext 1,064/1,064 |
| ext 描述子 | 1,531 | 1,537（+6 w27=0x0102 變體），對上池函式 1,537/1,537 |
| DLL 名未知 | — | 0/1,494 |
| 核心簽名證實（名稱/Lib+kind/回傳+nargs 呼叫點） | 0 計入 | VB2 303/430=70.5%、VB3 416/1,064=39.1%、合計 719/1,494=48.1% |
| nargs w12 推定 | — | 693（VB2 94、VB3 599），明標推定不計證實 |
| nargs 未解 | — | 82（VB2 33、VB3 49） |
| VB1 完整簽名（含型別，沿用 v23） | 449/489=91.8%，Alias 36/36 | 不變 |

抽查 Spades27 簽名與已知 API 吻合：BitBlt 9 引數、MoveTo 3 引數回傳 Long、CreatePen 3、StretchBlt 11（w12 推定）、waveOutGetNumDevs 0、GPPI/GPPS 4/6。

### 屬性匯出（同八支）

| 指標 | 修前 v23 | 修後 v24 B |
|---|---|---|
| parsed_props | 5,244 | 5,294（+50，WordsearchMania 串流走完揭示） |
| exported_named | 4,849 | 4,905 |
| 真名率 named/parsed | 92.47% | 92.65% |
| resolved（結構/哨兵定案） | 未計 | 357（container_marker 219、picture_sentinel 104、menu_structural 33、vbx_geom_prefix 1） |
| 定案率 (named+resolved)/parsed | — | 99.40% |
| exported_comment | 395 | 389（其中未定案 32） |
| lost | 0 | 0 |
| pictures | — | 197（WordsearchMania 62→82） |

### VBX Enabled/Visible（126 支）

修前（v23 GUI、126 支同腳本）：全控制項 EV 未解 137，其中 VBX 115（v22 報告口徑 112、rows_v22.pkl 重算 127，屬舊版 GUI 差異，本路以 v23 同腳本為準）、非 VBX 22。修後以修前未解 38 支樣本子集同腳本重跑（其餘 88 支修前 EV 全解；逐控制項對齊驗證無退步）：VBX EV 未解 115→79（−36，−31.3%），全控制項 137→101。逐類：SSRibbon 30→4、Label3D 7→0、Grid 12→9；Mh3dButn 11 未降（pic variant 整鏈仍走不完，prop34 payload 格式待查，誠實列未解）。殘餘 79 逐類見 ev_after_subset.log。

## 未解清單

- Declare 逐引數型別/ByVal/引數名、Alias；nargs 衝突 2 例；w12 不可整除 44 筆。
- Form prop44/45=2 語意。
- TxtWnd/AniPushButton/vsViewPort EV；MMControl/Grid 等稀疏型別表類別串流未走完者。
- IDE 實開、真機未測；競品僅公開宣稱對照，不宣稱超越未實測者。

## 整合注意事項

- patch 對 `work_v24/backup_v23_decoder.py`；GUI `_fp_*` 需同步 pic 型別與 variant（本路 `vb1_gui.py` 已同步，可比對）。
- Declare 名稱/簽名變更可能使舊測試斷言需更新，整合者跑 test_decoder/test_samples/test_gui 後明列。
