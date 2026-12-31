Attribute VB_Name = "Module15"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/16)

Declare Function GetWindowsDirectory Lib "Kernel" (ByVal Buff As String, ByVal sizeBuf As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function GetSystemDirectory Lib "Kernel" (ByVal Buff As String, ByVal sizeBuf As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function GetClassWord Lib "User" (ByVal hWnd As Integer, ByVal nIndex As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function GetModuleFileName Lib "Kernel" (ByVal hModule As Integer, ByVal Buff As String, ByVal sizeBuf As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function GetVersion Lib "Kernel" () As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function GetFreeSpace Lib "Kernel" (ByVal Command3_Click As Integer) As Long
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function GetWinFlags Lib "Kernel" () As Long
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function GetKeyBoardType Lib "Keyboard" (ByVal nFlag As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（GLB） ===
    ' PROCINIT 模組初始化標記  ' @06d3
    ' Declare 記錄（見 Declare 清單）  ' @06dd
    ' Declare 記錄（見 Declare 清單）  ' @0701
    ' Declare 記錄（見 Declare 清單）  ' @0725
    ' Declare 記錄（見 Declare 清單）  ' @0747
    ' Declare 記錄（見 Declare 清單）  ' @0773
    ' Declare 記錄（見 Declare 清單）  ' @0787
    ' Declare 記錄（見 Declare 清單）  ' @07a3
    ' Declare 記錄（見 Declare 清單）  ' @07b7
    Const GCW_HMODULE = -16  ' @07df
    Const WF_CPU286 = 2  ' @07ef
    Const WF_CPU386 = 4  ' @07fb
    Const WF_CPU486 = 8  ' @0807
    Const WF_STANDARD = 16  ' @0813
    Const WF_ENHANCED = 32  ' @081f
    Const WF_8087 = 1024  ' @082b
    Const TRUE = -1  ' @083b
    Const FALSE = 0  ' @0847

Function EXEName()  ' desc=6388
    ' PROCENTRY 參數描述子  ' @0862
    Wnd = Screen.ActiveForm.hWnd  ' @086e
    hModule = GetClassWord(Wnd, GCW_HMODULE)  ' @0882
    Buff = 255  ' @089c
    TChars = GetModuleFileName(hModule, Buff, 255)  ' @08aa
    EXEName = Left$(Buff, TChars)  ' @08ce
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @08e0
End Function

Function WinDir()  ' desc=6434
    ' PROCENTRY 參數描述子  ' @08f5
    Buff = 255  ' @0901
    TChars = GetWindowsDirectory(Buff, 255)  ' @090f
    WinDir = Left$(Buff, TChars)  ' @092f
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0941
End Function

Function SysDir()  ' desc=6480
    ' PROCENTRY 參數描述子  ' @0956
    Buff = 255  ' @0962
    TChars = GetSystemDirectory(Buff, 255)  ' @0970
    SysDir = Left$(Buff, TChars)  ' @0990
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @09a2
End Function

Function WinVer()  ' desc=6526
    ' PROCENTRY 參數描述子  ' @09b7
    Version = GetVersion()  ' @09c3
    WinVer = (((Version Mod 256) * 100) + (Version \ 256))  ' @09d5
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @09fb
End Function

Function FreeMem()  ' desc=6572
    ' PROCENTRY 參數描述子  ' @0a10
    FreeMem = GetFreeSpace(0)  ' @0a1c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0a30
End Function

Function CPU()  ' desc=6618
    ' PROCENTRY 參數描述子  ' @0a45
    Flags = GetWinFlags()  ' @0a51
    Match = 1  ' @0a63
    Select Case Match  ' @0a6b
        Case ((Flags And WF_CPU486) \ WF_CPU486)  ' @0a75
            CPU = 486  ' @0a9b
        Case ((Flags And WF_CPU386) \ WF_CPU386)  ' @0aa5
            CPU = 386  ' @0acb
        Case Else  ' @0ad5
            CPU = 286  ' @0add
    End Select  ' @0ae7
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0aef
End Function

Function Mode()  ' desc=6664
    ' PROCENTRY 參數描述子  ' @0b04
    Flags = GetWinFlags()  ' @0b10
    If (Flags And WF_ENHANCED) Then  ' @0b20
        Mode = WF_ENHANCED  ' @0b32
        GoTo @0b50  ' @0b3c
    Else
    Mode = WF_STANDARD  ' @0b42
    ' End If/Else 標記（kind35）  ' @0b4c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0b50
End Function

Function MathChip()  ' desc=6710
    ' PROCENTRY 參數描述子  ' @0b65
    Flags = GetWinFlags()  ' @0b71
    If (Flags And WF_8087) Then  ' @0b81
        MathChip = TRUE  ' @0b93
        GoTo @0bb1  ' @0b9d
    Else
    MathChip = FALSE  ' @0ba3
    ' End If/Else 標記（kind35）  ' @0bad
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0bb1
End Function

Function FKeys()  ' desc=6756
    ' PROCENTRY 參數描述子  ' @0bc6
    FKeys = GetKeyBoardType(2)  ' @0bd2
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0be6
End Function

Function KBType()  ' desc=6802
    ' PROCENTRY 參數描述子  ' @0bfb
    KBType = GetKeyBoardType(0)  ' @0c07
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0c1b
End Function

Function KBSubType()  ' desc=6848
    ' PROCENTRY 參數描述子  ' @0c30
    KBSubType = GetKeyBoardType(1)  ' @0c3c
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0c50
End Function

