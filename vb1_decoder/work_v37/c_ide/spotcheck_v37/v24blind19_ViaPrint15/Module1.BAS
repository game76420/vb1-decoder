' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 4/None)

' [declare unresolved] Declare Sub clienttoscreen Lib "user." (ByVal arg1 As Integer, ByRef arg2 As POINTAPI)
Declare Sub ClipCursor Lib "user." (ByRef arg1 As Any)
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Any[推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；逐引數型別轉移推定（來源層 D、donor 0 支，本樣本未獨立證實）；frame=4B；描述子 2 筆合併
' [declare unresolved] Declare Function closemetafile Lib "GDI." (ByVal arg1 As Integer) As Integer
Declare Function CreateCompatibleDC Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
' [declare unresolved] Declare Function CreateFont Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Integer, ByVal arg5 As Integer, ByVal arg6 As Integer, ByVal arg7 As Integer, ByVal arg8 As Integer, ByVal arg9 As Integer, ByVal arg10 As Integer, ByVal arg11 As Integer, ByVal arg12 As Integer, ByVal arg13 As Integer, ByVal arg14 As String) As Integer
Declare Function createfontindirect Lib "GDI." (ByRef arg1 As Any) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Any[推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；逐引數型別轉移推定（來源層 D、donor 0 支，本樣本未獨立證實）；frame=4B
' [declare unresolved] Declare Function createmetafile Lib "GDI." (ByVal arg1 As String) As Integer
Declare Function DeleteDC Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
Declare Function DeleteMetaFile Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
' [declare unresolved] Declare Sub deleteobject Lib "GDI." (ByVal arg1 As Integer)
Declare Function Escape Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByRef arg4 As Any, ByRef arg5 As Any) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；arg3=Integer[強推定]；arg4=Any[推定]；arg5=Any[推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；逐引數型別轉移推定（來源層 A、donor 2 支，本樣本未獨立證實）；frame=14B
' [declare unresolved] Declare Sub GetClipCursor Lib "user." (arg1 As Any, arg2 As Any, arg3 As Any, arg4 As Any, arg5 As Any, arg6 As Any, arg7 As Any, arg8 As Any)
Declare Function getdevicecaps Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B
Declare Function GetObject Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByRef arg3 As Any) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：無寬度唯一解呼叫點，逐引數型別未解；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；逐引數型別轉移推定（來源層 D、donor 0 支，本樣本未獨立證實）；frame=8B
' [declare unresolved] Declare Function GetOpenFileName Lib "commdlg.dll" (ByRef arg1 As OPENFILENAME) As Integer
' [declare unresolved] Declare Function gettextface Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As String) As Integer
Declare Function GetTextMetrics Lib "GDI." (ByVal arg1 As Integer, ByRef arg2 As Any) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 3 處、寬度唯一解 3 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Any[推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；逐引數型別轉移推定（來源層 D、donor 0 支，本樣本未獨立證實）；frame=6B
' [declare unresolved] Declare Sub GetWindowRect Lib "user." (ByVal arg1 As Integer, ByRef arg2 As RECT)
Declare Function GlobalAlloc Lib "Kernel." (ByVal arg1 As Integer, ByVal arg2 As Long) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Long[推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=6B
Declare Function GlobalFree Lib "Kernel." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
Declare Function GlobalLock Lib "Kernel." (ByVal arg1 As Integer) As Long
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
Declare Function GlobalUnlock Lib "Kernel." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
Declare Function _hread Lib "Kernel." (ByVal arg1 As Integer, ByVal arg2 As Long, ByVal arg3 As Long) As Long
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Long[推定]；arg3=Long[推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=10B
' [declare unresolved] Declare Function Inp Lib "c:\test\mhelp.vbx" (ByVal arg1 As Integer) As Integer
Declare Function _llseek Lib "Kernel." (ByVal arg1 As Integer, ByVal arg2 As Long, ByVal arg3 As Integer) As Long
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Long[證實]；arg3=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=8B
' [declare unresolved] Declare Sub MapWindowPoints Lib "user." (arg1 As Any, arg2 As Any, arg3 As Any, arg4 As Any, arg5 As Any, arg6 As Any, arg7 As Any)
' [declare unresolved] Declare Function MhCtrlHwnd Lib "c:\test\mhelp.vbx" (ByRef arg1 As ctl) As Integer
' [declare unresolved] Declare Function MhPeekByte Lib "c:\test\mhelp.vbx" (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare unresolved] Declare Sub MhPokeByte Lib "c:\test\mhelp.vbx" (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer)
' [declare unresolved] Declare Sub Out Lib "c:\test\mhelp.vbx" (ByVal arg1 As Integer, ByVal arg2 As Integer)
Declare Function PlayMetaFile Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B
Declare Function RestoreDC Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B
' [declare unresolved] Declare Function SAdd Lib "c:\test\mhelp.vbx" (ByRef arg1 As String) As Integer
Declare Function SaveDC Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
' [declare unresolved] Declare Sub ScreenToClient Lib "user." (ByVal arg1 As Integer, ByRef arg2 As POINTAPI)
Declare Function selectobject Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 6 處、寬度唯一解 6 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B
Declare Function SetMapMode Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=4B
Declare Function SetMetafileBits Lib "GDI." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=2B
Declare Function SetViewPortExt Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer) As Long
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；arg3=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=6B
' [declare unresolved] Declare Function setviewportExtEx Lib "GDI." (arg1 As Any, arg2 As Any, arg3 As Any, arg4 As Any) As Integer
Declare Function setviewportorg Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer) As Long
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；arg3=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=6B
' [declare unresolved] Declare Function SetWindowExt Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer) As Long
' [declare unresolved] Declare Function SSeg Lib "c:\test\mhelp.vbx" (ByRef arg1 As String) As Integer
' [declare unresolved] Declare Function SSegAdd Lib "c:\test\mhelp.vbx" (ByRef arg1 As String) As Long
Declare Function StretchBlt Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As Integer, ByVal arg5 As Integer, ByVal arg6 As Integer, ByVal arg7 As Integer, ByVal arg8 As Integer, ByVal arg9 As Integer, ByVal arg10 As Integer, ByVal arg11 As Long) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 2 處、寬度唯一解 2 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；arg2=Integer[強推定]；arg3=Integer[強推定]；arg4=Integer[強推定]；arg5=Integer[強推定]；arg6=Integer[強推定]；arg7=Integer[強推定]；arg8=Integer[強推定]；arg9=Integer[強推定]；arg10=Integer[強推定]；arg11=Long[證實]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）；frame=24B
' [declare unresolved] Declare Function textout Lib "GDI." (ByVal arg1 As Integer, ByVal arg2 As Integer, ByVal arg3 As Integer, ByVal arg4 As String, ByVal arg5 As Integer) As Integer
' [declare unresolved] Declare Function VarPtr Lib "c:\test\mhelp.vbx" (ByRef arg1 As Any) As Integer
' [declare unresolved] Declare Function VarSeg Lib "c:\test\mhelp.vbx" (ByRef arg1 As Any) As Integer
' [declare unresolved] Declare Function VarSegPtr Lib "c:\test\mhelp.vbx" (ByRef arg1 As Any) As Long
' [declare unresolved] Declare Function WinHelp Lib "user." (ByVal arg1 As Integer, ByVal arg2 As String, ByVal arg3 As Integer, ByVal arg4 As Long) As Integer

Function seg4_Proc0(arg1 As Object, arg2 As Object) As Integer  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (local_000e.prop_1a) Then  ' @0x2
        GoTo Label_0028  ' 空 Then 本體（原 GoTo join）
    Else
        local_000a = 0  ' @0x16
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1e
    End If
    Label_0028:  ' 保留標籤（結構化證據不足）
    If (local_0012.prop_1a) Then  ' @0x28
        GoTo Label_004e  ' 空 Then 本體（原 GoTo join）
    Else
        local_000a = 0  ' @0x3c
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x44
    End If
    Label_004e:  ' 保留標籤（結構化證據不足）
    global_001a.prop_08 = 11  ' @0x4e
    local_0012 = var_seg4_001c  ' @0x5e
    local_000e = var_seg4_001c  ' @0x6e
    local_0020 = CreateCompatibleDC(local_0012.prop_02)  ' @0x7e；間接呼叫 id2 模板命中 desc=0x220
    local_0024 = selectobject(local_0020, local_0012.prop_03)  ' @0x9a；間接呼叫 id2 模板命中 desc=0x258
    local_0028 = GetObject(local_0012.prop_03, local_0016, local_0016)  ' @0xba；間接呼叫 id2 模板命中 desc=0x300
    local_000a = StretchBlt(local_000e.prop_02, 0, 0, local_000e.prop_04, local_000e.prop_05, local_0020, 0, 0, local_0016.field_1710, local_0016.field_1718, var_seg4_002a)  ' @0xe4；間接呼叫 id2 模板命中 desc=0x290
    local_0024 = selectobject(local_0020, local_0024)  ' @0x134；間接呼叫 id2 模板命中 desc=0x258
    local_0028 = DeleteDC(local_0020)  ' @0x14e；間接呼叫 id2 模板命中 desc=0x2c8
    global_001a.prop_08 = (0)  ' @0x164
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Function seg4_Proc1(arg1 As Object, arg2 As Variant, arg3 As Variant, arg4 As Variant, arg5 As Variant) As Integer  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    If (local_0036.prop_1a) Then  ' @0x17a
        GoTo Label_01a0  ' 空 Then 本體（原 GoTo join）
    Else
        local_0032 = 0  ' @0x18e
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x196
    End If
    Label_01a0:  ' 保留標籤（結構化證據不足）
    global_001a.prop_08 = 11  ' @0x1a0
    global_0050.prop_12 = var_seg4_004c  ' @0x1b0
    local_0052 = global_0050.prop_10  ' @0x1c0
    local_0056 = global_0050.prop_11  ' @0x1ce
    global_0050.prop_12 = var_seg4_001c  ' @0x1dc
    local_005a = global_0050.prop_10  ' @0x1ec
    local_005e = global_0050.prop_11  ' @0x1fa
    local_0062 = (local_005a / local_0052)  ' @0x208
    local_0066 = (local_005e / local_0056)  ' @0x218
    local_006a = (local_0038 * local_0062)  ' @0x228
    local_006e = (local_003c * local_0066)  ' @0x238
    local_0072 = (local_0040 * local_0062)  ' @0x248
    local_0076 = (local_0044 * local_0066)  ' @0x258
    local_0036 = var_seg4_001c  ' @0x268
    global_0050.prop_12 = var_seg4_001c  ' @0x278
    local_007a = CreateCompatibleDC(local_0036.prop_02)  ' @0x288；間接呼叫 id2 模板命中 desc=0x220
    local_007c = selectobject(local_007a, local_0036.prop_03)  ' @0x2a4；間接呼叫 id2 模板命中 desc=0x258
    local_007e = GetObject(local_0036.prop_03, local_004a, local_004a)  ' @0x2c4；間接呼叫 id2 模板命中 desc=0x300
    local_0032 = StretchBlt(global_0050.prop_0b, local_006a, local_006e, local_0072, local_0076, local_007a, 0, 0, local_004a.field_1710, local_004a.field_1718, var_seg4_002a)  ' @0x2ee；間接呼叫 id2 模板命中 desc=0x290
    local_007c = selectobject(local_007a, local_007c)  ' @0x33e；間接呼叫 id2 模板命中 desc=0x258
    local_007e = DeleteDC(local_007a)  ' @0x358；間接呼叫 id2 模板命中 desc=0x2c8
    global_001a.prop_08 = (0)  ' @0x36e
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

