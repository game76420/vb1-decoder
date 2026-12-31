Attribute VB_Name = "Module1"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/2)

Declare Function GetPrivateProfileInt Lib "Kernel" (ByVal lpAppName As String, ByVal lpKeyName As String, ByVal nDefault As Integer, ByVal lpFileName As String) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function GetPrivateProfileString Lib "Kernel" (ByVal lpAppName As String, ByVal lpKeyName As String, ByVal lpDefault As String, ByVal lpReturnedString As String, ByVal nSize As Integer, ByVal lpFileName As String) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function WritePrivateProfileString Lib "Kernel" (ByVal lpAppName As String, ByVal lpKeyName As String, ByVal lpString As String, ByVal lplFileName As String) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
' [declare unresolved] Declare Sub GetWindowRect Lib "User" (ByVal hwnd As Integer, ByRef lpRect As UDT_970（型別名未解）)
Declare Function GetDC Lib "User" (ByVal hwnd As Integer) As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
Declare Function ReleaseDC Lib "User" (ByVal hwnd As Integer, ByVal hDC As Integer) As Integer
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
    ' Declare 記錄（見 Declare 清單）  ' @3194
    ' Declare 記錄（見 Declare 清單）  ' @31c8
    ' Declare 記錄（見 Declare 清單）  ' @320c
    Dim Font As String  ' @3242
    Dim Fontsize As Single  ' @3252
    Dim Zoom As String  ' @3262
    Dim DataFile As String  ' @3272
    Dim NumMonth As Integer  ' @3282
    Dim Daynum As Integer  ' @3292
    Dim Yr As Integer  ' @32a2
    Dim Monthar(200) As Integer  ' @32b2
    Dim Dayar(200) As Integer  ' @32ca
    Dim Yrar(200) As Integer  ' @32e2
    Dim Months(13) As String  ' @32fa
    Dim Days(31) As Integer  ' @3312
    Dim Years(100) As Integer  ' @332a
    Dim EditFlag As Integer  ' @3342
    Dim RegNum As Currency  ' @3352
    Dim TestNum As Currency  ' @3362
    Dim BondNum(800) As Integer  ' @3372
    Dim MM(800) As String  ' @338a
    Dim YY(800) As Integer  ' @33a2
    Dim Serial(800) As String  ' @33ba
    Dim Value(800) As Currency  ' @33d2
    Dim TR As Integer  ' @33ea
    Dim RecordNum As Integer  ' @33fa
    Dim CashedRecord As Integer  ' @340c
    Dim CR As Integer  ' @341c
    Dim CashMM(800) As String  ' @342c
    Dim CashYY(800) As Integer  ' @3444
    Dim CashCost(800) As Currency  ' @345c
    Dim CashSerial(800) As String  ' @3474
    Dim CashValue(800) As Currency  ' @348c
    Dim CashDate(800) As String  ' @34a4
    Dim tempMM(800) As String  ' @34be
    Dim tempDD(800) As Integer  ' @34d6
    Dim tempYY(800) As Integer  ' @34ee
    Dim tempNotice(800) As String  ' @3506
    Dim tempComment(800) As String  ' @351e
    Dim Max As Integer  ' @3538
    Dim xyData() As Single  ' @354a
    Dim Datalen As Single  ' @3566
    Dim Xmin As Single: Dim Xmax As Single  ' @3576
    Dim Ymin As Single: Dim Ymax As Single  ' @3590
    Const True = 0  ' @35aa
    Const Modal = 1  ' @35bc
    Dim DeleteFlag As Single  ' @35c8
    Dim ScreenLimit As Single  ' @35d8
    Dim CurrentCt As Single  ' @35e8
    Dim StartCt As Single  ' @35f8
    Dim Ct As Single  ' @3608
    Const CTLRECESSED = 0  ' @361a
    Const CTLRAISED = -1  ' @3624
    Const BKGNDGRAY = 192  ' @3630
    Const DARKGRAY = 64  ' @363c
    Const LIGHTGRAY = 255  ' @3648
    Const DEFAULTWIDTH = 3  ' @3654
    Dim FrameWidth As Integer  ' @365e
    ' 陣列描述子引用 [[1312, 969]]（Dim 陣列宣告段）  ' @3670
    Dim slot_03d1(9)  ' @3678
    Dim slot_03d9(8)  ' @3684
    Dim slot_03e0(10)  ' @3690
    Dim slot_03e9(11)  ' @369c
    ' 陣列描述子引用 [[65535]]（Dim 陣列宣告段）  ' @36a8
    ' Declare 記錄（見 Declare 清單）  ' @36b2
    ' Declare 記錄（見 Declare 清單）  ' @36d4
    ' Declare 記錄（見 Declare 清單）  ' @36ee
    ' Declare 記錄（見 Declare 清單）  ' @3710
    ' Declare 記錄（見 Declare 清單）  ' @3730
    ' Declare 記錄（見 Declare 清單）  ' @3768
    ' Declare 記錄（見 Declare 清單）  ' @3780
    ' Declare 記錄（見 Declare 清單）  ' @37a0
    Dim Interest As Double  ' @37ba
    Dim Interesttmp As Double  ' @37ca
    ' ENDPROC  ' @37da

