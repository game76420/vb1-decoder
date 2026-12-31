VERSION 2.00
Begin Form Databaseform
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Database Selection"
   ClientHeight    =   4095
   ClientLeft      =   2550
   ClientTop       =   2280
   ClientWidth     =   9165
   Height          =   4095
   HelpContextID   =   601
   Icon            =   Database.FRX:0000
   Left            =   2550
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Top             =   2280
   Width           =   9165
   Begin CommandButton Advancedbutton
      Caption         =   "&Database Selection (Advanced)"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   285
      Left            =   180
      TabIndex        =   24
      Top             =   3750
      Visible         =   0   'False
      Width           =   2895
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Database Selection (Advanced)"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   2145
      Left            =   180
      TabIndex        =   18
      Top             =   4110
      Width           =   5955
      Begin ComboBox Combo1
         Height          =   300
         Left            =   360
         TabIndex        =   23
         Top             =   270
         Visible         =   0   'False
         Width           =   5295
      End
      Begin CommandButton Command1
         Caption         =   "&Browse"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   315
         Left            =   4560
         TabIndex        =   22
         Top             =   1650
         Width           =   1095
      End
      Begin TextBox Pathbox
         BackColor       =   &H00C0C0C0&
         Height          =   285
         Left            =   360
         TabIndex        =   21
         Top             =   540
         Width           =   5295
      End
      Begin TextBox Tablebox
         BackColor       =   &H00C0C0C0&
         Height          =   285
         Left            =   360
         TabIndex        =   20
         Top             =   1650
         Width           =   1875
      End
      Begin TextBox Connectbox
         BackColor       =   &H00C0C0C0&
         Height          =   285
         Left            =   360
         TabIndex        =   19
         Top             =   1080
         Width           =   5295
      End
      Begin Label Label5
         BackStyle       =   0
         Caption         =   "Path"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   225
         Left            =   360
         TabIndex        =   15
         Top             =   300
         Width           =   3075
      End
      Begin Label Label4
         BackStyle       =   0
         Caption         =   "Table (without extension)"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   255
         Left            =   360
         TabIndex        =   16
         Top             =   1410
         Width           =   1995
      End
      Begin Label Label3
         BackStyle       =   0
         Caption         =   "Connect"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   195
         Left            =   360
         TabIndex        =   17
         Top             =   840
         Width           =   3075
      End
   End
   Begin FileListBox Filelist2
      Height          =   3735
      Left            =   8340
      TabIndex        =   14
      Top             =   2520
      Visible         =   0   'False
      Width           =   1875
   End
   Begin TextBox Passwordbox
      BackColor       =   &H00C0C0C0&
      Height          =   285
      Left            =   180
      PasswordChar    =   1
      TabIndex        =   11
      Top             =   3330
      Width           =   1935
   End
   Begin ListBox DBType
      Height          =   1590
      Left            =   180
      TabIndex        =   10
      Top             =   1350
      Width           =   1935
   End
   Begin CommandButton OKbutton
      Caption         =   "&OK"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   405
      Left            =   8280
      TabIndex        =   8
      Top             =   330
      Width           =   795
   End
   Begin DirListBox Dirlist
      BackColor       =   &H00FFFFFF&
      Height          =   2955
      Left            =   2160
      TabIndex        =   5
      Top             =   690
      Width           =   1920
   End
   Begin DriveListBox Drivelist
      BackColor       =   &H00FFFFFF&
      Height          =   315
      Left            =   120
      TabIndex        =   6
      Top             =   690
      Width           =   1920
   End
   Begin ListBox Tablelist
      BackColor       =   &H00FFFFFF&
      Height          =   2955
      Left            =   6240
      TabIndex        =   1
      Top             =   690
      Width           =   1920
   End
   Begin FileListBox Filelist
      BackColor       =   &H00FFFFFF&
      Height          =   2955
      Left            =   4200
      TabIndex        =   0
      Top             =   690
      Width           =   1920
   End
   Begin Label Label2
      BackStyle       =   0
      Caption         =   "Database Type"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   180
      TabIndex        =   13
      Top             =   1080
      Width           =   1935
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Password (if required)"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   180
      TabIndex        =   12
      Top             =   3090
      Width           =   1875
   End
   Begin Label Commentbox
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   255
      Left            =   180
      TabIndex        =   9
      Top             =   0
      Width           =   7995
   End
   Begin Label Thelabel
      BackColor       =   &H00FFFFFF&
      BorderStyle     =   1
      Caption         =   "Drives:"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Index           =   3
      Left            =   120
      TabIndex        =   7
      Top             =   330
      Width           =   1920
   End
   Begin Label Thelabel
      BackColor       =   &H00FFFFFF&
      BorderStyle     =   1
      Caption         =   " Tables:"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Index           =   2
      Left            =   6240
      TabIndex        =   4
      Top             =   330
      Width           =   1920
   End
   Begin Label Thelabel
      BackColor       =   &H00FFFFFF&
      BorderStyle     =   1
      Caption         =   " Databases:"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Index           =   1
      Left            =   4200
      TabIndex        =   3
      Top             =   330
      Width           =   1920
   End
   Begin Label Thelabel
      BackColor       =   &H00FFFFFF&
      BorderStyle     =   1
      Caption         =   " Directories:"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Index           =   0
      Left            =   2160
      TabIndex        =   2
      Top             =   330
      Width           =   1920
   End
   Begin Menu mnuFile
      Caption         =   "&File"
      Begin Menu exitmenu
         Caption         =   "E&xit"
      End
   End
   Begin Menu mnuMenu
      Caption         =   "&Menu"
      Begin Menu mnuDatabase
         Caption         =   "&Query"
         Shortcut        =   {F8}   ' [F8]
      End
   End
   Begin Menu mnuAbout
      Caption         =   "&About"
      Begin Menu mnuRegistration
         Caption         =   "&Registration, Copyright, License"
      End
   End
   Begin Menu helpmenu
      Caption         =   "&Help"
      Begin Menu helpsubmenu1
         Caption         =   "Online &Help"
      End
      Begin Menu mnuTechInfo
         Caption         =   "&TechInfo"
      End
      Begin Menu mnuSupport
         Caption         =   "Technical &Support"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Databaseform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Databaseform] [event-tail] ff23 000000000000000000000000e110000000000000a910000000000000000000000000000000000000191100000000 (raw, not a design property)
' [Databaseform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Advancedbutton] [event-tail] ff11 610d0000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff7 0000000000005111000000000000 (raw, not a design property)
' [Combo1] [event-tail] ff11 0000990d000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 d10d00000000000000000000000000000000090e0000 (raw, not a design property)
' [Pathbox] [event-tail] ff17 00000000000000000000000000000000000000000000000000004913000000000000 (raw, not a design property)
' [Tablebox] [event-tail] ff17 00000000000000000000000000000000000000000000000000008113000000000000 (raw, not a design property)
' [Connectbox] [event-tail] ff17 0000000000000000000000000000000000000000000000000000410e000000000000 (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Filelist2] [event-tail] ff0  (raw, not a design property)
' [DBType] [event-tail] ff12 b10e000000000000000000000000000000000000e90e0000 (raw, not a design property)
' [OKbutton] [event-tail] ff11 a11200000000000000000000000000000000d9120000 (raw, not a design property)
' [Dirlist] [event-tail] ff12 210f590f00000000000000000000000000000000910f0000 (raw, not a design property)
' [Drivelist] [event-tail] ff8 c90f0000000000000000000000000000 (raw, not a design property)
' [Tablelist] [event-tail] ff12 b913000000000000000000000000000000000000f1130000 (raw, not a design property)
' [Filelist] [event-tail] ff14 39100000000000000000000000000000000000007110000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Commentbox] [event-tail] ff0  (raw, not a design property)
' [Thelabel] [event-tail] ff12 000000000000000000000000000000000000291400000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 000000000000000000000000000000000000291400000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 000000000000000000000000000000000000291400000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 000000000000000000000000000000000000291400000000 (raw, not a design property)
' [mnuFile] [event-tail] ff0  (raw, not a design property)
' [mnuFile] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [exitmenu] [event-tail] ff1 0110 (raw, not a design property)
' [mnuMenu] [event-tail] ff0  (raw, not a design property)
' [mnuMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuDatabase] [event-tail] ff1 c111 (raw, not a design property)
' [mnuDatabase] [structural] prop_8 = 34 (Shortcut code, encoded as Shortcut line below)
' [mnuAbout] [event-tail] ff0  (raw, not a design property)
' [mnuAbout] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuRegistration] [event-tail] ff1 f911 (raw, not a design property)
' [helpmenu] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [helpsubmenu1] [event-tail] ff1 8911 (raw, not a design property)
' [mnuTechInfo] [event-tail] ff1 6912 (raw, not a design property)
' [mnuSupport] [event-tail] ff1 3112 (raw, not a design property)

Sub Advancedbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_001e.prop_08 < 4600)) Then  ' @0x2
        global_001e.prop_08 = 6975  ' @0x18
    Else
        global_001e.prop_08 = 4560  ' @0x2e
    End If
End Sub

Sub Combo1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ComboBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0026 = var_seg7_0022  ' @0x4a
    Do
        local_002a = InStr(local_0026, " =")  ' @0x58
        If ((local_002a > (0))) Then  ' @0x72
            local_0026 = (Left$(local_0026, (local_002a - 1)) & Mid$(local_0026, (local_002a + 1)))  ' @0x82
        Else
            Exit Do ' kind3c 落點迴圈出口  ' @0xc0；Exit kind 0x3c（Exit For/Do 依目標推定）
        End If
    Loop  ' @0xca
    Do
        local_002a = InStr(local_0026, "= ")  ' @0xd4
        If ((local_002a > (0))) Then  ' @0xee
            local_0026 = (Left$(local_0026, local_002a) & Mid$(local_0026, (local_002a + 2)))  ' @0xfe
        Else
            Exit Do ' kind3c 落點迴圈出口  ' @0x136；Exit kind 0x3c（Exit For/Do 依目標推定）
        End If
    Loop  ' @0x140
    var_seg7_0030 = ""  ' @0x146
    local_002a = InStr(UCase$(local_0026), "PATH=")  ' @0x158
    If ((local_002a > (0))) Then  ' @0x17c
        local_0034 = Mid$(local_0026, (local_002a + 5))  ' @0x18c
    End If
    If ((LTrim$(local_0034) <> "")) Then  ' @0x1ae
        local_002a = InStr(UCase$(local_0034), "CONNECT=")  ' @0x1ce
        If ((local_002a > (0))) Then  ' @0x1f6
            local_0034 = LTrim$(Left$(local_0034, (local_002a - 1)))  ' @0x206
        End If
        local_002a = InStr(UCase$(local_0034), "TABLE=")  ' @0x230
        If ((local_002a > (0))) Then  ' @0x256
            var_seg7_0030 = LTrim$(Left$(local_0034, (local_002a - 1)))  ' @0x266
        Else
            var_seg7_0030 = LTrim$(local_0034)  ' @0x292
        End If
    End If
    local_0034 = ""  ' @0x2ac
    var_seg7_003a = ""  ' @0x2be
    local_002a = InStr(UCase$(local_0026), "CONNECT=")  ' @0x2d0
    If ((local_002a > (0))) Then  ' @0x2f8
        local_0034 = Mid$(local_0026, (local_002a + 8))  ' @0x308
    End If
    If ((LTrim$(local_0034) <> "")) Then  ' @0x32a
        local_002a = InStr(UCase$(local_0034), "PATH=")  ' @0x34a
        If ((local_002a > (0))) Then  ' @0x36e
            local_0034 = LTrim$(Left$(local_0034, (local_002a - 1)))  ' @0x37e
        End If
        local_002a = InStr(UCase$(local_0034), "TABLE=")  ' @0x3a8
        If ((local_002a > (0))) Then  ' @0x3ce
            var_seg7_003a = LTrim$(Left$(local_0034, (local_002a - 1)))  ' @0x3de
        Else
            var_seg7_003a = LTrim$(local_0034)  ' @0x40a
        End If
    End If
    local_0034 = ""  ' @0x424
    var_seg7_0040 = ""  ' @0x436
    local_002a = InStr(UCase$(local_0026), "TABLE=")  ' @0x448
    If ((local_002a > (0))) Then  ' @0x46e
        local_0034 = Mid$(local_0026, (local_002a + 6))  ' @0x47e
    End If
    If ((LTrim$(local_0034) <> "")) Then  ' @0x4a0
        local_002a = InStr(UCase$(local_0034), "PATH=")  ' @0x4c0
        If ((local_002a > (0))) Then  ' @0x4e4
            local_0034 = LTrim$(Left$(local_0034, (local_002a - 1)))  ' @0x4f4
        End If
        local_002a = InStr(UCase$(local_0034), "CONNECT=")  ' @0x51e
        If ((local_002a > (0))) Then  ' @0x546
            var_seg7_0040 = LTrim$(Left$(local_0034, (local_002a - 1)))  ' @0x556
        Else
            var_seg7_0040 = LTrim$(local_0034)  ' @0x582
        End If
    End If
    var_seg7_0046.prop_0c = var_seg7_0030  ' @0x59c
End Sub

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x5b2
    var_seg7_0022.method_2("(none)")  ' @0x5b8；method_2 推定 AddItem（Tier B 名稱）
    local_004a = FreeFile()  ' @0x5ea
    Open var_seg7_004e For mode_1 As #local_004a  ' @0x5f4
    If ((Err <> 0)) Then  ' @0x606
        local_0050 = "You have not created a CONNECT.TXT file in "  ' @0x612
        local_0050 = (local_0050 & "the application's directory.  The format of ")  ' @0x64e
        local_0050 = (local_0050 & "the CONNECT.TXT file is 'PATH=ppppp  CONNECT=cccccc  TABLE=tttttt', or any combination.  One set per line.")  ' @0x692
        MsgBox local_0050, 0, -1  ' @0x714
    Else
        Do Until (file_eof_id91(local_004a))  ' @0x72c；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
            Input #file, var_seg7_0050  ' @0x73a
            var_seg7_0022.method_2(local_0050)  ' @0x74e；method_2 推定 AddItem（Tier B 名稱）
        Loop  ' @0x776
        var_seg7_0022.prop_09 = -1  ' @0x77c
        var_seg7_0022.prop_14 = (0)  ' @0x78a
        Close  ' @0x798
    End If
End Sub

Sub Command1_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Database access specifications can be saved in the CONNECT.TXT file in the application's directory."  ' @0x7a6
End Sub

Sub Connectbox_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Connect string required by the database.  Consult the database reference documentation."  ' @0x822
End Sub

Function Databaseform_Proc5(ByVal arg1 As Integer) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xcbe  ' @0x892
    If ((local_006e = 1)) = False Then GoTo @0xa42  ' 保留標籤：target_mid_stmt；@0x898
    For var_seg7_0070 = (0) To (var_seg7_0046.prop_14 - 1)  ' @0x8a6
        local_0074 = var_seg7_0046.prop_16(local_0070)  ' @0x8c4
        local_0078 = LCase$(Right$(local_0074, 3))  ' @0x8d8
        If ((local_0078 = "ndx")) = False Then GoTo @0x994  ' 保留標籤：target_mid_stmt；@0x8f6
        local_007c = (local_007c + 1)  ' @0x910
        local_0080 = (((((((local_0080 & "NDX") & local_007c) & "=") & Left$(local_0074, (Len(local_0074) - 4))) & ".NDX") & Chr$(13)) & Chr$(10))  ' @0x920
        GoTo Label_0a32  ' 保留標籤：branch_semantics_unverified；@0x990
        If ((local_0078 = "mdx")) = False Then GoTo Label_0a32  ' 保留標籤：unreachable_part
        local_007c = (local_007c + 1)  ' @0x9ae
        local_0080 = (((((((local_0080 & "NDX") & local_007c) & "=") & Left$(local_0074, (Len(local_0074) - 4))) & ".MDX") & Chr$(13)) & Chr$(10))  ' @0x9be
    Next var_seg7_0070  ' @0xa32
    GoTo Label_0c10  ' 保留標籤：branch_semantics_unverified；@0xa3e
    If ((local_006e = 2)) = False Then GoTo @0xbec  ' 保留標籤：unreachable_part
    For var_seg7_0070 = (0) To (var_seg7_0046.prop_14 - 1)  ' @0xa50
        local_0074 = var_seg7_0046.prop_16(local_0070)  ' @0xa6e
        local_0078 = LCase$(Right$(local_0074, 3))  ' @0xa82
        If ((local_0078 = "idx")) = False Then GoTo @0xb3e  ' 保留標籤：target_mid_stmt；@0xaa0
        local_007c = (local_007c + 1)  ' @0xaba
        local_0080 = (((((((local_0080 & "NDX") & local_007c) & "=") & Left$(local_0074, (Len(local_0074) - 4))) & ".IDX") & Chr$(13)) & Chr$(10))  ' @0xaca
        GoTo Label_0bdc  ' 保留標籤：branch_semantics_unverified；@0xb3a
        If ((local_0078 = "cdx")) = False Then GoTo Label_0bdc  ' 保留標籤：unreachable_part
        local_007c = (local_007c + 1)  ' @0xb58
        local_0080 = (((((((local_0080 & "NDX") & local_007c) & "=") & Left$(local_0074, (Len(local_0074) - 4))) & ".CDX") & Chr$(13)) & Chr$(10))  ' @0xb68
    Next var_seg7_0070  ' @0xbdc
    GoTo Label_0c10  ' 保留標籤：branch_semantics_unverified；@0xbe8
    If ((local_006e = 3)) = False Then GoTo Label_0c10  ' 保留標籤：unreachable_part
    local_0080 = ""  ' @0xbfa
    Label_0c10:  ' 保留標籤（結構化證據不足）
    If ((Len(local_0080) > 1)) Then  ' @0xc10
        local_0080 = Left$(local_0080, (Len(local_0080) - 2))  ' @0xc24
    End If
    local_0084 = FreeFile()  ' @0xc4a
    local_008a = (var_seg7_0088 & ".INF")  ' @0xc54
    local_0080 = ((local_0080 & Chr$(13)) & Chr$(10))  ' @0xc70
    Open local_008a For mode_2 As #local_0084  ' @0xc8c
    print_file.Print local_0080  ' @0xc9e
    Close  ' @0xcb4
    Err = 0  ' @0xcba
    If ((Err <> 0)) Then  ' @0xcc6
    End If
End Function

Sub DBType_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xce4
    If ((var_seg7_0090.prop_13 = (0))) Then  ' @0xcea
        global_0094 = "access"  ' @0xcfe
        var_seg7_0098.prop_0d = "*.mdb"  ' @0xd16
        var_seg7_0098.method_4()  ' @0xd30
        var_seg7_0046.method_4()  ' @0xd4e
        var_seg7_009e.method_4()  ' @0xd6c
        var_seg7_009e.prop_09 = -1  ' @0xd8a
        var_seg7_00a4(2).prop_0a = -1  ' @0xd98
    Else
        global_0094 = var_seg7_0090  ' @0xdb2
        If ((Left$(UCase$(var_seg7_0090), 5) = "DBASE")) = False Then GoTo @0xe0a  ' 保留標籤：target_mid_stmt；@0xdbc
        var_seg7_0098.prop_0d = "*.dbf"  ' @0xdec
        GoTo Label_0e78  ' 保留標籤：branch_semantics_unverified；@0xe06
        If ((Left$(UCase$(var_seg7_0090), 6) = "FOXPRO")) = False Then GoTo Label_0e5c  ' 保留標籤：unreachable_part
        var_seg7_0098.prop_0d = "*.dbf"  ' @0xe3c
        GoTo Label_0e78  ' 保留標籤：user_goto_or_exit_unknown；@0xe56
        Label_0e5c:  ' 保留標籤（結構化證據不足）
        var_seg7_0098.prop_0d = "*.*"  ' @0xe5c
        Label_0e78:  ' 保留標籤（結構化證據不足）
        var_seg7_0098.method_4()  ' @0xe78
        var_seg7_0046.method_4()  ' @0xe96
        var_seg7_009e.prop_09 = (0)  ' @0xeb4
        var_seg7_00a4(2).prop_0a = (0)  ' @0xec2
    End If
End Sub

Sub DBType_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Click to select"  ' @0xee2
End Sub

Sub Dirlist_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_009e.method_12()  ' @0xf0a；method_12 推定 Clear（Tier B 名稱）
    var_seg7_0098.prop_0c = var_seg7_00b2.prop_0c  ' @0xf28
    var_seg7_0046.prop_0c = var_seg7_00b2.prop_0c  ' @0xf3a
End Sub

Sub Dirlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00b6 = ""  ' @0xf54
    global_0088 = ""  ' @0xf66
End Sub

Sub Dirlist_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "DOUBLE-click to select"  ' @0xf80
End Sub

Sub Drivelist_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xfb0
    var_seg7_009e.method_12()  ' @0xfb6；method_12 推定 Clear（Tier B 名稱）
    var_seg7_00b2.prop_0c = var_seg7_00c2.prop_0c  ' @0xfd4
End Sub

Sub exitmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub Filelist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x1230  ' @0xffa
    If ((Right$(var_seg7_00b2, 1) = "\")) Then  ' @0x1000
        local_00c6 = var_seg7_00b2  ' @0x1024
    Else
        local_00c6 = (var_seg7_00b2 & "\")  ' @0x1034
    End If
    global_00ca = Left$(local_00c6, (Len(local_00c6) - 1))  ' @0x1050
    global_0088 = (local_00c6 & var_seg7_0098)  ' @0x1072
    If ((var_seg7_0090.prop_13 = (0))) Then  ' @0x1082
        LoadPicture(frame_space)  ' partial @0x1096；堆疊殘留 4 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
        global_00ce.prop_06  ' @0x10b2
        var_seg7_009e.method_12()  ' @0x10c2；method_12 推定 Clear（Tier B 名稱）
        For var_seg7_00d4 = (0) To (global_00d2.prop_00 - 1)  ' @0x10e0
            If ((Left$(var_seg7_00d2(local_00d4), 4) <> "MSys")) Then  ' @0x10fe
                var_seg7_009e.method_2(local_00d4)  ' @0x112c；method_2 推定 AddItem（Tier B 名稱）
            End If
        Next var_seg7_00d4  ' @0x1162
        If ((var_seg7_009e.prop_12 = 1)) Then  ' @0x116e
            var_seg7_009e.prop_13 = (0)  ' @0x1182
        End If
    ElseIf ((LTrim$(var_seg7_0030) = "")) Then  ' @0x119a
        global_00b6 = Left$(var_seg7_0098, (Len(var_seg7_0098) - 4))  ' @0x11ba
        global_0088 = Left$(var_seg7_0088, (Len(var_seg7_0088) - 4))  ' @0x11de
    Else
        global_00b6 = var_seg7_0040  ' @0x1206
        global_00ca = var_seg7_0030  ' @0x1210
        global_0088 = var_seg7_0030  ' @0x121a
    End If
    Err = 0  ' @0x122c
    If ((Err <> 0)) Then  ' @0x1238
        MsgBox Error$(Err), 0, -1  ' @0x1244
    End If
End Sub

Sub Filelist_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Click to select"  ' @0x1266
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x1420  ' @0x128e
    If ((global_00e0 = 0)) = False Then GoTo @0x12ae  ' 保留標籤：target_mid_stmt；@0x1294
    global_00e0 = 1  ' @0x12a2
    GoTo Label_12c6  ' 保留標籤：branch_semantics_unverified；@0x12aa
    If ((global_00e0 = 1)) = False Then GoTo Label_12c6  ' 保留標籤：unreachable_part
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x12bc
    Label_12c6:  ' 保留標籤（結構化證據不足）
    var_seg7_00e4 = ""  ' @0x12c6
    If ((var_seg7_0088 = "")) Then  ' @0x12d8
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        For var_seg7_00e8 = 1 To Len(var_seg7_0088)  ' @0x12fa
            local_00ec = Right$(var_seg7_0088, local_00e8)  ' @0x1312
            local_00f0 = Asc(local_00ec)  ' @0x132a
            If ((local_00f0 = 92)) Then  ' @0x133a
                GoTo Label_1362  ' 保留標籤：user_goto_or_exit_unknown；@0x134c
            End If
        Next var_seg7_00e8  ' @0x1356
        Label_1362:  ' 保留標籤（結構化證據不足）
        local_00f4 = (Left$(var_seg7_0088, (Len(var_seg7_0088) - local_00e8)) & "\")  ' @0x1362
        local_00f8 = Mid$(local_00ec, 2)  ' @0x1392
        var_seg7_00b2.prop_0c = local_00f4  ' @0x13a8
        For var_seg7_00e8 = (0) To (var_seg7_0098.prop_14 - 1)  ' @0x13b6
            If ((UCase$(var_seg7_0098.prop_16(local_00e8)) = UCase$(local_00f8))) Then  ' @0x13d4
                var_seg7_0098.prop_15 = local_00e8  ' @0x13fe
            End If
        Next var_seg7_00e8  ' @0x1410
        Err = 0  ' @0x141c
        If ((Err <> 0)) Then  ' @0x1428
            MsgBox Error$(Err), 0, -1  ' @0x1434
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_005e = "DOUBLE-click to select"  ' @0x1456
    var_seg7_00fe = 36  ' @0x147e
    global_001e.prop_08 = 4560  ' @0x148a
    var_seg7_010e = ((global_0104.prop_02 - var_seg7_0108) / 2)  ' @0x149a
    var_seg7_0090.method_2("Microsoft Access")  ' @0x14b6；method_2 推定 AddItem（Tier B 名稱）
    local_0112 = FreeFile()  ' @0x14f2
    If ((Right$(global_0118.prop_02, 1) = "\")) Then  ' @0x14fc
        local_011a = ((global_0118.prop_02 & global_0118.prop_03) & ".INI")  ' @0x1524
    Else
        local_011a = (((global_0118.prop_02 & "\") & global_0118.prop_03) & ".INI")  ' @0x1554
    End If
    On Error GoTo @0xfffe  ' @0x1590
    Open local_011a For mode_1 As #local_0112  ' @0x1596
    If ((Err <> 0)) Then  ' @0x15a8
        MsgBox (local_011a & " (list of installable ISAMS) is missing."), 0, -1  ' @0x15b4
        var_seg7_0090.prop_13 = (0)  ' @0x15f8
    Else
        Do Until (file_eof_id91(local_0112))  ' @0x1610；真跳向前 kind4c（Do Until 頭/If-Exit 推定）
            Input #file, var_seg7_011e  ' @0x161e
            If ((UCase$(LTrim$(local_011e)) <> "[INSTALLABLE ISAMS]")) Then  ' @0x1632
                If ((LTrim$(local_011e) <> "")) Then  ' @0x166c
                    local_0122 = InStr(local_011e, "=")  ' @0x168c
                    If ((local_0122 = (0))) Then  ' @0x16a4
                        Exit Do ' kind3c 落點迴圈出口  ' @0x16b4；Exit kind 0x3c（Exit For/Do 依目標推定）
                    Else
                        var_seg7_0090.method_2(Left$(local_011e, (local_0122 - 1)))  ' @0x16c0；method_2 推定 AddItem（Tier B 名稱）
                    End If
                End If
            End If
        Loop  ' @0x1708
        var_seg7_0090.prop_13 = global_0126  ' @0x170e
    End If
End Sub

Sub Form_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0130 = ""  ' @0x1726
    var_seg7_005e = ""  ' @0x1738
End Sub

Sub Frame1_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Frame（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Database selection for non-listed relational databases."  ' @0x1752
End Sub

Sub helpsubmenu1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x17a2
End Sub

Sub mnuDatabase_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_013e.method_15()  ' @0x17be；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuRegistration_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0142.method_15()  ' @0x17e8；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuSupport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0146.method_15()  ' @0x1812；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuTechInfo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_014e = ((((((("Application " & var_seg7_0148) & " ") & var_seg7_014a) & Chr$(13)) & Chr$(10)) & "Registration ") & var_seg7_014c)  ' @0x183c
    MsgBox local_014e, 64, "TechInfo"  ' @0x18a6
End Sub

Sub OKbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg7_0098.prop_15 = (-1))) Then  ' @0x18ce
        MsgBox "Please select the Database", 0, -1  ' @0x18e4
    ElseIf ((var_seg7_0090.prop_13 = (0))) Then  ' @0x191a
        If ((var_seg7_009e.prop_13 = (-1))) = False Then GoTo Label_1980  ' 保留標籤：target_outside_region；@0x192e
        MsgBox "Please select Database Table", 0, -1  ' @0x1944
    Else
        Label_1980:  ' 保留標籤（結構化證據不足）
        global_0152 = 1  ' @0x1980
        global_001e.prop_08 = 4560  ' @0x1988
        var_seg7_0046.method_4()  ' @0x1998
        If ((LTrim$(var_seg7_0030) <> "")) Then  ' @0x19b6
            global_0088 = ((var_seg7_0030 & "\") & var_seg7_0040)  ' @0x19d6
            global_00ca = var_seg7_0030  ' @0x19f4
            global_00b6 = var_seg7_0040  ' @0x19fe
            global_0094 = LTrim$(var_seg7_003a)  ' @0x1a08
            If (InStr(UCase$(var_seg7_0094), "DBASE")) = False Then GoTo @0x1a52  ' 保留標籤：target_mid_stmt；@0x1a1a
            local_0154 = Databaseform_Proc5(1)  ' @0x1a3e；間接呼叫 id2 模板命中 desc=0xe78
            GoTo Label_1aa2  ' 保留標籤：branch_semantics_unverified；@0x1a4e
            If (InStr(UCase$(var_seg7_0094), "FOXPRO")) = False Then GoTo Label_1a8e  ' 保留標籤：unreachable_part
            local_0154 = Databaseform_Proc5(2)  ' @0x1a78；間接呼叫 id2 模板命中 desc=0xe78
            GoTo Label_1aa2  ' 保留標籤：user_goto_or_exit_unknown；@0x1a88
            Label_1a8e:  ' 保留標籤（結構化證據不足）
            local_0154 = Databaseform_Proc5(3)  ' @0x1a8e；間接呼叫 id2 模板命中 desc=0xe78
            Label_1aa2:  ' 保留標籤（結構化證據不足）
            If ((LTrim$(var_seg7_00e4) <> "")) Then  ' @0x1aa2
                local_0158 = (((var_seg7_0094 & ";PWD='") & LTrim$(var_seg7_00e4)) & "'")  ' @0x1ac2
            End If
        Else
            local_0154 = Timer()  ' @0x1b06
            If ((var_seg7_0090.prop_13 = (0))) Then  ' @0x1b10
                If ((LTrim$(var_seg7_00e4) <> "")) Then  ' @0x1b24
                    local_015c = var_seg7_00e4  ' @0x1b44
                    local_0160 = InStr(var_seg7_00e4, ",")  ' @0x1b4e
                    If ((local_0160 <> (0))) Then  ' @0x1b66
                        local_0164 = Left$(var_seg7_00e4, (local_0160 - 1))  ' @0x1b76
                        local_0168 = Mid$(var_seg7_00e4, (local_0160 + 1))  ' @0x1b94
                    Else
                        local_0160 = InStr(var_seg7_00e4, " ")  ' @0x1bb8
                        If ((local_0160 <> (0))) Then  ' @0x1bd0
                            local_0164 = Left$(var_seg7_00e4, (local_0160 - 1))  ' @0x1be0
                            local_0168 = Mid$(var_seg7_00e4, (local_0160 + 1))  ' @0x1bfe
                        Else
                            MsgBox "Invalid password", 0, -1  ' @0x1c22
                            var_seg7_00e4.method_19()  ' @0x1c44
                        End If
                    End If
                    LoadPicture(LTrim$(local_0168))  ' partial @0x1c6a；堆疊殘留 2 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
                End If
            Else
                If (InStr(UCase$(var_seg7_0090), "DBASE")) = False Then GoTo @0x1cd4  ' 保留標籤：target_mid_stmt；@0x1c9c
                local_0154 = Databaseform_Proc5(1)  ' @0x1cc0；間接呼叫 id2 模板命中 desc=0xe78
                GoTo Label_1d28  ' 保留標籤：branch_semantics_unverified；@0x1cd0
                If (InStr(UCase$(var_seg7_0090), "FOXPRO")) = False Then GoTo Label_1d10  ' 保留標籤：unreachable_part
                local_0154 = Databaseform_Proc5(2)  ' @0x1cfa；間接呼叫 id2 模板命中 desc=0xe78
                GoTo Label_1d28  ' 保留標籤：user_goto_or_exit_unknown；@0x1d0a
                Label_1d10:  ' 保留標籤（結構化證據不足）
                local_0154 = Databaseform_Proc5(3)  ' @0x1d10；間接呼叫 id2 模板命中 desc=0xe78
            End If
            Label_1d28:  ' 保留標籤（結構化證據不足）
            If ((LTrim$(var_seg7_00e4) <> "")) Then  ' @0x1d28
                local_016c = ((";PWD='" & LTrim$(var_seg7_00e4)) & "'")  ' @0x1d48
            End If
            If ((var_seg7_0090.prop_13 = (0))) = False Then GoTo @0x1db0  ' 保留標籤：target_mid_stmt；@0x1d80
            global_0094 = "access"  ' @0x1d94
            GoTo Label_1e8c  ' 保留標籤：branch_semantics_unverified；@0x1dac
            If ((var_seg7_0090.prop_13 = 1)) = False Then GoTo @0x1de6  ' 保留標籤：unreachable_part
            global_0094 = ((var_seg7_0090 & local_016c) & ";")  ' @0x1dc4
            GoTo Label_1e8c  ' 保留標籤：branch_semantics_unverified；@0x1de2
            If ((var_seg7_0090.prop_13 = 2)) = False Then GoTo @0x1e1c  ' 保留標籤：unreachable_part
            global_0094 = ((var_seg7_0090 & local_016c) & ";")  ' @0x1dfa
            GoTo Label_1e8c  ' 保留標籤：branch_semantics_unverified；@0x1e18
            If ((var_seg7_0090.prop_13 = 3)) = False Then GoTo @0x1e52  ' 保留標籤：unreachable_part
            global_0094 = ((var_seg7_0090 & local_016c) & ";")  ' @0x1e30
            GoTo Label_1e8c  ' 保留標籤：branch_semantics_unverified；@0x1e4e
            If ((var_seg7_0090.prop_13 = 4)) = False Then GoTo Label_1e8c  ' 保留標籤：unreachable_part
            global_0094 = ((var_seg7_0090 & local_016c) & ";")  ' @0x1e66
        End If
        Label_1e8c:  ' 保留標籤（結構化證據不足）
        local_0170 = FreeFile()  ' @0x1e8c
        Open (global_0118.prop_02 & "\Setup.ssu") For mode_2 As #local_0170  ' @0x1e96
        local_015c = ((var_seg7_00ca & Chr$(13)) & Chr$(10))  ' @0x1ec4
        local_015c = (((local_015c & var_seg7_0088) & Chr$(13)) & Chr$(10))  ' @0x1ee0
        local_015c = (((local_015c & var_seg7_00b6) & Chr$(13)) & Chr$(10))  ' @0x1f02
        local_015c = (((local_015c & var_seg7_0094) & Chr$(13)) & Chr$(10))  ' @0x1f24
        local_015c = (local_015c & LTrim$(var_seg7_0090.prop_13))  ' @0x1f46
        print_file.Print local_015c  ' @0x1f66
        Close  ' @0x1f7c
        global_0126 = var_seg7_0090.prop_13  ' @0x1f82
        global_001e.method_vt30()  ' @0x1f92；vtable offset 0x30 method，名稱未定
        global_013e.method_15()  ' @0x1f9a；method_15 推定 Show（Tier B 名稱）
    End If
End Sub

Sub OKbutton_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "When done, press OK button."  ' @0x1fc4
End Sub

Sub Passwordbox_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Enter (user name and) password, if required (separated by comma)."  ' @0x1ff8
End Sub

Sub Pathbox_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Path of Database, e.g. C:\MTDB"  ' @0x2052
End Sub

Sub Tablebox_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Enter table name (without extension)"  ' @0x208a
End Sub

Sub Tablelist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Right$(var_seg7_00b2, 1) = "\")) Then  ' @0x20c8
        local_0194 = var_seg7_00b2  ' @0x20ec
    Else
        local_0194 = (var_seg7_00b2 & "\")  ' @0x20fc
    End If
    global_0088 = (local_0194 & var_seg7_0098)  ' @0x2118
    global_00b6 = var_seg7_009e  ' @0x2128
    var_seg7_019a = ("Database Selection    Table: " & UCase$(var_seg7_00b6))  ' @0x2132
End Sub

Sub Tablelist_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = "Click to select"  ' @0x2176
End Sub

Sub Thelabel_MouseMove(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg7_005e = ""  ' @0x219e
End Sub

