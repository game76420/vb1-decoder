Attribute VB_Name = "Module7"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/8)

' [declare unresolved] Declare Sub GetWindowRect Lib "User" (ByVal hWnd As Integer, ByRef lpRect As UDT_970（型別名未解）)
Declare Function GetDC Lib "User" (ByVal hWnd As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function ReleaseDC Lib "User" (ByVal hWnd As Integer, ByVal hDC As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Sub SetBkColor Lib "GDI" (ByVal hDC As Integer, ByVal crColor As Long)
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Sub Rectangle Lib "GDI" (ByVal hDC As Integer, ByVal X1 As Integer, ByVal Y1 As Integer, ByVal X2 As Integer, ByVal Y2 As Integer)
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function CreateSolidBrush Lib "GDI" (ByVal crColor As Long) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function SelectObject Lib "GDI" (ByVal hDC As Integer, ByVal hObject As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Sub DeleteObject Lib "GDI" (ByVal hObject As Integer)
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（GLB） ===
    ' Declare 記錄（見 Declare 清單）  ' @02d7
    ' Declare 記錄（見 Declare 清單）  ' @02f9
    ' Declare 記錄（見 Declare 清單）  ' @0313
    ' Declare 記錄（見 Declare 清單）  ' @0335
    ' Declare 記錄（見 Declare 清單）  ' @0355
    ' Declare 記錄（見 Declare 清單）  ' @038d
    ' Declare 記錄（見 Declare 清單）  ' @03a5
    ' Declare 記錄（見 Declare 清單）  ' @03c5
    ' ENDPROC  ' @03dd

Sub ExplodeForm(F, CenterFlag)  ' desc=2880
    ' PROCENTRY 參數描述子  ' @03f0
    Const STEPS = 25  ' @040c
    Const TRUE = -1  ' @0418
    Dim FRect As Static/Currency  ' @0424
    Dim FullWidth As Integer: Dim FullHeight As Integer  ' @0434
    Dim I As Integer  ' @044e
    Dim X As Integer: Dim Y As Integer: Dim Cx As Integer: Dim Cy As Integer  ' @045e
    Dim hDCScreen As Integer: Dim hBrush As Integer: Dim hOldBrush As Integer  ' @048c
    GetWindowRect(F.hWnd, FRect)  ' @04b8
    FullWidth = (FRect.field_3e2 - FRect.field_3d2)  ' @04d2
    FullHeight = (FRect.field_3ea - FRect.field_3da)  ' @04ec
    hDCScreen = GetDC(0)  ' @050e
    hBrush = CreateSolidBrush(F.BackColor)  ' @0522
    hOldBrush = SelectObject(hDCScreen, hBrush)  ' @053e
    For I = 1 To STEPS  ' @0560
        Cx = (FullWidth * (I / STEPS))  ' @0572
        Cy = (FullHeight * (I / STEPS))  ' @0592
        If CenterFlag Then  ' @05b2
            X = (FRect.field_3d2 + ((FullWidth - Cx) / 2#))  ' @05bc
            Y = (FRect.field_3da + ((FullHeight - Cy) / 2#))  ' @05e2
            GoTo @062e  ' @0608
    Else
        X = FRect.field_3d2  ' @060e
        Y = FRect.field_3da  ' @061c
        ' End If/Else 標記（kind35）  ' @062a
        Rectangle(hDCScreen, X, Y, (X + Cx), (Y + Cy))  ' @0630
    Next ' 本體跳回 @0572  ' @065e
    If (ReleaseDC(0, hDCScreen) = 0) Then  ' @0670
        MsgBox("Unable to Release Device Context", 16)  ' @068c
        ' End If/Else 標記（kind35）  ' @06c6
    DeleteObject(hBrush)  ' @06ca
    F.Visible = TRUE  ' @06dc
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @06ee
End Sub

