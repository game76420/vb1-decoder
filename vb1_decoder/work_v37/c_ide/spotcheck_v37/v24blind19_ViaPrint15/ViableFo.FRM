VERSION 2.00
Begin Form ViableForm
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "ViaPrint Documentation Files"
   ClientHeight    =   6750
   ClientLeft      =   1905
   ClientTop       =   585
   ClientWidth     =   9405
   ControlBox      =   0   'False
   Height          =   6750
   Left            =   1905
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   585
   Width           =   9405
   Begin PictureBox Picture1
      AutoSize        =   -1   'True
      Height          =   1290
      Left            =   0
      Picture         =   ViableFo.FRX:0000
      ScaleMode       =   1
      TabIndex        =   9
      Top             =   5130
      Width           =   9420
   End
   Begin CommandButton Command2
      Caption         =   "&Manual"
      Height          =   345
      Left            =   6510
      TabIndex        =   7
      Top             =   0
      Width           =   2745
   End
   Begin CommandButton Command5
      Caption         =   "&Catalog"
      Height          =   345
      Left            =   150
      TabIndex        =   6
      Top             =   720
      Width           =   2355
   End
   Begin CommandButton Command4
      Caption         =   "&Order Form"
      Height          =   345
      Left            =   150
      TabIndex        =   5
      Top             =   360
      Width           =   2355
   End
   Begin CommandButton Command3
      Caption         =   "&Read Me"
      Height          =   345
      Left            =   6510
      TabIndex        =   4
      Top             =   360
      Width           =   2745
   End
   Begin CommandButton Command1
      Caption         =   "&Done"
      Height          =   345
      Left            =   6510
      TabIndex        =   2
      Top             =   720
      Width           =   2745
   End
   Begin TextBox Text1
      BackColor       =   &H00E0FFFF&
      ForeColor       =   &H00000000&
      Height          =   4005
      HideSelection   =   0   'False
      Left            =   90
      MultiLine       =   -1   'True
      ScrollBars      =   2
      TabIndex        =   1
      Top             =   1110
      Width           =   9225
   End
   Begin Label Label3
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Avery Product Code Numbers are Trade Marks of the Avery Dennison Corporation."
      Height          =   285
      Left            =   960
      TabIndex        =   8
      Top             =   6450
      Width           =   7275
   End
   Begin Label Label2
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Viable Software Alternatives'"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   285
      Left            =   2610
      TabIndex        =   3
      Top             =   120
      Width           =   3795
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H00808080&
      BorderStyle     =   1
      Caption         =   "ViaPrint v1.5"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "TimesNewRomanPS"
      FontSize        =   24
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00E0FFFF&
      Height          =   615
      Left            =   2700
      TabIndex        =   0
      Top             =   450
      Width           =   3585
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ViableForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ViableForm] [event-tail] ff23 000000000000000000000000b9410000000000008141000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ViableForm] [no-picture] Icon sentinel len=-1 (not set at design time)
' [ViableForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command2] [event-tail] ff11 69400000000000000000000000000000000000000000 (raw, not a design property)
' [Command5] [event-tail] ff11 49410000000000000000000000000000000000000000 (raw, not a design property)
' [Command4] [event-tail] ff11 11410000000000000000000000000000000000000000 (raw, not a design property)
' [Command3] [event-tail] ff11 a1400000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 31400000000000000000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff17 f1410000000000002942614200000000000000000000000000000000000000000000 (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg15_001e = 1)) Then  ' @0x2
        var_seg15_0026.prop_07 = (var_seg15_0026.prop_07 / 2)  ' @0x10
        var_seg15_0026.prop_05 = (var_seg15_0026.prop_05 + var_seg15_0026.prop_07)  ' @0x28
    End If
    var_seg15_001e = 0  ' @0x48
    var_seg15_0026.prop_00 = "Order Form"  ' @0x50
    var_seg15_002c.prop_0c = var_seg15_0020  ' @0x70
    global_0032.method_vt30()  ' @0x80；vtable offset 0x30 method，名稱未定
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc17()  ' @0x90
End Sub

Sub Command3_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg15_001e = 1)) Then  ' @0xa0
        var_seg15_0026.prop_07 = (var_seg15_0026.prop_07 / 2)  ' @0xae
        var_seg15_0026.prop_05 = (var_seg15_0026.prop_05 + var_seg15_0026.prop_07)  ' @0xc6
    End If
    var_seg15_001e = 0  ' @0xe6
    var_seg15_002c.prop_03 = var_seg15_0034  ' @0xee
    var_seg15_0026.prop_00 = "Order Form"  ' @0xfe
    var_seg15_002c.prop_0c = var_seg15_0020  ' @0x11e
    Call ViableForm_Proc7("readme.txt")  ' @0x12e
    var_seg15_002c.prop_03 = QBColor(0)  ' @0x154
End Sub

Sub Command4_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg15_002c.prop_03 = var_seg15_0034  ' @0x16c
    var_seg15_002c.prop_0c = var_seg15_0020  ' @0x17c
    On Error GoTo @0xfffe  ' @0x18c
    If ((var_seg15_001e = 0)) Then  ' @0x192
        var_seg15_001e = 1  ' @0x1a0
        Call ViableForm_Proc7("Orderfrm.txt")  ' @0x1a8
        var_seg15_0026.prop_07 = (var_seg15_0026.prop_07 * 2)  ' @0x1d0
        var_seg15_0026.prop_05 = (var_seg15_0026.prop_05 - (var_seg15_0026.prop_07 / 2))  ' @0x1e8
        var_seg15_0026.prop_00 = "Print Form"  ' @0x20c
        var_seg15_002c.prop_03 = QBColor(0)  ' @0x22c
    Else
        local_0036 = FreeFile()  ' @0x242
        Open (var_seg15_0038 & "\Orderfrm.txt") For mode_1 As #local_0036  ' @0x24a
        Do Until (file_eof_id91(local_0036))  ' @0x270；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
            Input #local_0036, var_seg15_003a  ' @0x27c
            global_003e.Print var_seg15_003a  ' @0x28e
        Loop  ' @0x29e
        Close  ' @0x2a4
        global_003e.method_18()  ' @0x2aa
        global_003e.method_17()  ' @0x2c8；method_17 推定 PrintForm（Tier B 名稱）
        var_seg15_001e = 0  ' @0x2e6
        var_seg15_002c.prop_03 = var_seg15_0034  ' @0x2ee
        var_seg15_0026.prop_07 = (var_seg15_0026.prop_07 / 2)  ' @0x2fe
        var_seg15_0026.prop_05 = (var_seg15_0026.prop_05 + var_seg15_0026.prop_07)  ' @0x316
        var_seg15_0026.prop_00 = "Order Form"  ' @0x334
        Call ViableForm_Proc7("Help.txt")  ' @0x354
        var_seg15_002c.prop_03 = QBColor(0)  ' @0x378
    End If
End Sub

Sub Command5_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg15_001e = 1)) Then  ' @0x394
        var_seg15_0026.prop_07 = (var_seg15_0026.prop_07 / 2)  ' @0x3a2
        var_seg15_0026.prop_05 = (var_seg15_0026.prop_05 + var_seg15_0026.prop_07)  ' @0x3ba
    End If
    var_seg15_001e = 0  ' @0x3da
    var_seg15_002c.prop_03 = var_seg15_0034  ' @0x3e2
    var_seg15_0026.prop_00 = "Order Form"  ' @0x3f2
    var_seg15_002c.prop_0c = "Terminal"  ' @0x412
    Call ViableForm_Proc7("cat.txt")  ' @0x430
    var_seg15_002c.prop_03 = QBColor(0)  ' @0x452
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0042.prop_08 = (0)  ' @0x46a
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0032.prop_05 = ((global_0042.prop_02 - global_0032.prop_07) / 2)  ' @0x480
    global_0032.prop_06 = 20  ' @0x4a4
    var_seg15_0020 = var_seg15_002c.prop_0c  ' @0x4b4
    If ((global_0044 = 21953)) Then  ' @0x4c4
        var_seg15_0048.prop_0a = (0)  ' @0x4d4
        var_seg15_002c.prop_07 = (var_seg15_002c.prop_07 + var_seg15_0048.prop_08)  ' @0x4e2
        var_seg15_004e.prop_00 = "ViaPrint Ultra"  ' @0x4fe
    End If
    Call Command4_Click()  ' @0x526
End Sub

Sub ViableForm_Proc7(ByVal arg1 As String)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0054 = FreeFile()  ' @0x536
    Open ((var_seg15_0038 & "\") & var_seg15_0052) For mode_8 As #local_0054  ' @0x53e
    If ((LOF(local_0054) < 1)) Then  ' @0x55e
        var_seg15_002c.prop_0b = "File Is Missing!"  ' @0x570
    Else
        Close #local_0054  ' @0x59c
        global_0042.prop_08 = 11  ' @0x5a6
        var_seg15_002c.prop_0b = ""  ' @0x5b6
        var_seg15_002c.prop_09 = (-1)  ' @0x5cc
        global_0056 = (Chr$(13) & Chr$(10))  ' @0x5dc
        var_seg15_001a = Space$(32000)  ' @0x5ee
        local_0058 = 1  ' @0x5fc
        local_0054 = FreeFile()  ' @0x606
        Open ((var_seg15_0038 & "\") & var_seg15_0052) For mode_1 As #local_0054  ' @0x60e
        Do Until (file_eof_id91(1))  ' @0x62e；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
            Input #1, var_seg15_005a  ' @0x638
            var_seg15_005a = ((Space$(3) & var_seg15_005a) & var_seg15_0056)  ' @0x648
            If (((var_seg15_0058 + Len(var_seg15_005a)) >= 32000)) Then  ' @0x660
                Exit Do ' kind3c 落點迴圈出口  ' @0x67e；Exit kind 0x3c（Exit For/Do 依目標推定）
            Else
                Mid$(var_seg15_001a, var_seg15_0058, Len(var_seg15_005a)) = var_seg15_005a  ' @0x68a
                local_0058 = (var_seg15_0058 + Len(var_seg15_005a))  ' @0x6a4
            End If
        Loop  ' @0x6c0
        Close #local_0054  ' @0x6c6
        var_seg15_001a = RTrim$(var_seg15_001a)  ' @0x6d0
        var_seg15_002c.prop_0b = var_seg15_001a  ' @0x6dc
        var_seg15_001a = ""  ' @0x6ec
        global_0042.prop_08 = (0)  ' @0x6fc
    End If
    Close #local_0054  ' @0x70e
End Sub

Sub Text1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg15_002c.prop_0b = RTrim$(var_seg15_001a)  ' @0x720
End Sub

Sub Text1_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_005c = 0  ' @0x73a
End Sub

Sub Text1_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0062 = (0)  ' @0x74a
End Sub

