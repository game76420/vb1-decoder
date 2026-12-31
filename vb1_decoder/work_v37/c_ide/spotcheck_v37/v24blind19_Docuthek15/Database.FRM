VERSION 2.00
Begin Form Databaseform
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Database Selection"
   ClientHeight    =   5175
   ClientLeft      =   1200
   ClientTop       =   1815
   ClientWidth     =   9060
   Height          =   5175
   HelpContextID   =   601
   Left            =   1200
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Top             =   1815
   Width           =   9060
   Begin CommandButton OKButton
      Caption         =   "&OK"
      Height          =   375
      Left            =   8340
      TabIndex        =   8
      Top             =   240
      Width           =   615
   End
   Begin DirListBox Dirlist
      BackColor       =   &H00FFFFFF&
      Height          =   4305
      Left            =   2220
      TabIndex        =   5
      Top             =   600
      Width           =   1920
   End
   Begin DriveListBox Drivelist
      BackColor       =   &H00FFFFFF&
      Height          =   315
      Left            =   180
      TabIndex        =   6
      Top             =   600
      Width           =   1920
   End
   Begin ListBox Tablelist
      BackColor       =   &H00FFFFFF&
      Height          =   4320
      Left            =   6300
      TabIndex        =   1
      Top             =   600
      Width           =   1920
   End
   Begin FileListBox Filelist
      BackColor       =   &H00FFFFFF&
      Height          =   4320
      Left            =   4260
      Pattern         =   "*.MDB"
      TabIndex        =   0
      Top             =   600
      Width           =   1920
   End
   Begin Label Commentbox
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   825
      Left            =   180
      TabIndex        =   9
      Top             =   1350
      Width           =   1935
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
      Left            =   180
      TabIndex        =   7
      Top             =   240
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
      Left            =   6300
      TabIndex        =   4
      Top             =   240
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
      Left            =   4260
      TabIndex        =   3
      Top             =   240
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
      Left            =   2220
      TabIndex        =   2
      Top             =   240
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
      Begin Menu mnuDataEdit
         Caption         =   "Data &Edit and Indexing"
         Shortcut        =   {F12}   ' [F12]
      End
      Begin Menu mnuImaging
         Caption         =   "&Imaging"
         Shortcut        =   ^{F1}   ' [Ctrl+F1]
      End
   End
   Begin Menu mnuDesign
      Caption         =   "&Design"
      Begin Menu mnuDBdesign
         Caption         =   "Database &Design"
      End
   End
   Begin Menu mnuWindows
      Caption         =   "&Windows"
      WindowList      =   -1   'True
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
' [Databaseform] [event-tail] ff23 000000000000000000000000f946000000000000c146000000000000000000000000000000000000314700000000 (raw, not a design property)
' [Databaseform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [OKButton] [event-tail] ff11 094a0000000000000000000000000000000000000000 (raw, not a design property)
' [Dirlist] [event-tail] ff12 3945714500000000000000000000000000000000a9450000 (raw, not a design property)
' [Drivelist] [event-tail] ff8 e1450000000000000000000000000000 (raw, not a design property)
' [Tablelist] [event-tail] ff12 414a000000000000000000000000000000000000794a0000 (raw, not a design property)
' [Filelist] [event-tail] ff14 51460000000000000000000000000000000000008946000000000000 (raw, not a design property)
' [Commentbox] [event-tail] ff0  (raw, not a design property)
' [Thelabel] [event-tail] ff12 000000000000000000000000000000000000b14a00000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 000000000000000000000000000000000000b14a00000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 000000000000000000000000000000000000b14a00000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 000000000000000000000000000000000000b14a00000000 (raw, not a design property)
' [mnuFile] [event-tail] ff0  (raw, not a design property)
' [mnuFile] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [exitmenu] [event-tail] ff1 1946 (raw, not a design property)
' [mnuMenu] [event-tail] ff0  (raw, not a design property)
' [mnuMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuDatabase] [event-tail] ff1 4948 (raw, not a design property)
' [mnuDatabase] [structural] prop_8 = 34 (Shortcut code, encoded as Shortcut line below)
' [mnuDataEdit] [event-tail] ff1 8148 (raw, not a design property)
' [mnuDataEdit] [structural] prop_8 = 37 (Shortcut code, encoded as Shortcut line below)
' [mnuImaging] [event-tail] ff1 f148 (raw, not a design property)
' [mnuImaging] [structural] prop_8 = 38 (Shortcut code, encoded as Shortcut line below)
' [mnuDesign] [event-tail] ff0  (raw, not a design property)
' [mnuDesign] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuDBdesign] [event-tail] ff1 b948 (raw, not a design property)
' [mnuWindows] [event-tail] ff0  (raw, not a design property)
' [mnuAbout] [event-tail] ff0  (raw, not a design property)
' [mnuAbout] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuRegistration] [event-tail] ff1 2949 (raw, not a design property)
' [helpmenu] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [helpsubmenu1] [event-tail] ff1 6947 (raw, not a design property)
' [mnuTechInfo] [event-tail] ff1 9949 (raw, not a design property)
' [mnuSupport] [event-tail] ff1 6149 (raw, not a design property)

Sub Databaseform_Proc0(arg1 As Variant, arg2 As Variant, arg3 As Variant, arg4 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7（kind/回傳/參數數證實；參數型別/ByVal-ByRef 未解，Variant 推定）；w7 為引數框 word 數，參數數未證實（推定）
    local_0022 = "Go to Database Design"  ' @0x2
End Sub

Sub Dirlist_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg17_0028.method_12()  ' @0x30；method_12 推定 Clear（Tier B 名稱）
    var_seg17_0034.prop_0c = var_seg17_002e.prop_0c  ' @0x4e
End Sub

Sub Dirlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0038 = ""  ' @0x68
    global_003a = ""  ' @0x7a
End Sub

Sub Dirlist_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg17_0046 = "Double-click ou your selection"  ' @0x94
End Sub

Sub Drivelist_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xcc
    var_seg17_0028.method_12()  ' @0xd2；method_12 推定 Clear（Tier B 名稱）
    var_seg17_002e.prop_0c = var_seg17_004c.prop_0c  ' @0xf0
End Sub

Sub exitmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub Filelist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x27a  ' @0x116
    If ((Right$(var_seg17_002e, 1) = "\")) Then  ' @0x11c
        global_0050 = var_seg17_002e  ' @0x140
    Else
        global_0050 = (var_seg17_002e & "\")  ' @0x150
    End If
    global_003a = (var_seg17_0050 & var_seg17_0034)  ' @0x16c
    LoadPicture(frame_space)  ' partial @0x17c；堆疊殘留 4 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    global_0054.prop_06  ' @0x198
    var_seg17_0028.method_12()  ' @0x1a8；method_12 推定 Clear（Tier B 名稱）
    For var_seg17_005a = (0) To (global_0058.prop_00 - 1)  ' @0x1c6
        If ((Left$(var_seg17_0058(local_005a), 4) <> "MSys")) Then  ' @0x1e4
            var_seg17_0028.method_2(local_005a)  ' @0x212；method_2 推定 AddItem（Tier B 名稱）
        End If
    Next var_seg17_005a  ' @0x248
    If ((var_seg17_0028.prop_12 = 1)) Then  ' @0x254
        var_seg17_0028.prop_13 = (0)  ' @0x268
    End If
    If ((Err <> 0)) Then  ' @0x282
        MsgBox Error$(Err), 0, -1  ' @0x28e
    End If
End Sub

Sub Filelist_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg17_0046 = "Click ou your selection"  ' @0x2b0
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x440  ' @0x2e0
    global_0066 = ""  ' @0x2e6
    If ((var_seg17_003a = "")) Then  ' @0x2f8
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        For var_seg17_0068 = 1 To Len(var_seg17_003a)  ' @0x31a
            local_006c = Right$(var_seg17_003a, local_0068)  ' @0x332
            local_0070 = Asc(local_006c)  ' @0x34a
            If ((local_0070 = 92)) Then  ' @0x35a
                GoTo Label_0382  ' 保留標籤：user_goto_or_exit_unknown；@0x36c
            End If
        Next var_seg17_0068  ' @0x376
        Label_0382:  ' 保留標籤（結構化證據不足）
        global_0050 = (Left$(var_seg17_003a, (Len(var_seg17_003a) - local_0068)) & "\")  ' @0x382
        local_0074 = Mid$(local_006c, 2)  ' @0x3b2
        var_seg17_002e.prop_0c = var_seg17_0050  ' @0x3c8
        For var_seg17_0068 = (0) To (var_seg17_0034.prop_14 - 1)  ' @0x3d6
            If ((UCase$(var_seg17_0034.prop_16(local_0068)) = UCase$(local_0074))) Then  ' @0x3f4
                var_seg17_0034.prop_15 = local_0068  ' @0x41e
            End If
        Next var_seg17_0068  ' @0x430
        Err = 0  ' @0x43c
        If ((Err <> 0)) Then  ' @0x448
            MsgBox Error$(Err), 0, -1  ' @0x454
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x476
    var_seg17_007a = 36  ' @0x47c
    var_seg17_008a = ((global_0080.prop_02 - var_seg17_0084) / 2)  ' @0x488
End Sub

Sub Form_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0096 = ""  ' @0x4ac
    var_seg17_0046 = ""  ' @0x4be
End Sub

Sub helpsubmenu1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x4d8
End Sub

Sub Databaseform_Proc12(arg1 As Variant, arg2 As Variant, arg3 As Variant, arg4 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7（kind/回傳/參數數證實；參數型別/ByVal-ByRef 未解，Variant 推定）；w7 為引數框 word 數，參數數未證實（推定）
    local_00a2 = "Go to master menu"  ' @0x4f4
End Sub

Sub Databaseform_Proc13()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_00a8.method_14(3)  ' @0x51e
End Sub

Sub Databaseform_Proc14()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_00a8.method_14(0)  ' @0x546
End Sub

Sub mnuDatabase_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00ac.method_15()  ' @0x56e；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuDataEdit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00b0.method_15()  ' @0x598；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuDBdesign_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x602  ' @0x5c2
    local_00b6 = (global_00b4.prop_02 & "\Database.exe")  ' @0x5c8
    local_00ba = Shell(local_00b6, 1)  ' @0x5f0
    If ((Err <> 0)) Then  ' @0x60a
        MsgBox (UCase$(local_00b6) & " cannot be loaded."), 0, -1  ' @0x616
    End If
End Sub

Sub mnuImaging_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    For var_seg17_00be = (0) To (global_00c4.prop_fd - 1)  ' @0x65e
        If ((Val(var_seg17_0001.prop_2f) <> 0#)) Then  ' @0x67c
            local_00c6 = 1  ' @0x69a
            GoTo Label_06ba  ' 保留標籤：user_goto_or_exit_unknown；@0x6a4
        End If
    Next var_seg17_00be  ' @0x6ae
    Label_06ba:  ' 保留標籤（結構化證據不足）
    If ((local_00c6 <> 1)) Then  ' @0x6ba
        local_00cc = seg4_Proc1()  ' @0x6ca；間接呼叫 id2 模板命中 desc=0x560
        Set var_seg17_00da = var_seg17_00d2(local_00cc)  ' @0x6da
        global_00da.prop_2f = local_00cc  ' @0x6ee
        Call seg4_Proc3()  ' @0x6fc
    End If
End Sub

Sub mnuRegistration_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00de.method_15()  ' @0x710；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuSupport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00e2.method_15()  ' @0x73a；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuTechInfo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_00ea = ((((((("Application: " & var_seg17_00e4) & " ") & var_seg17_00e6) & Chr$(13)) & Chr$(10)) & "Registration ") & var_seg17_00e8)  ' @0x764
    MsgBox local_00ea, 64, "TechInfo"  ' @0x7ce
End Sub

Sub Databaseform_Proc22()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_00a8.method_14(1)  ' @0x7f6
End Sub

Sub OKButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x81e
    global_00ee = 1  ' @0x824
    local_00f0 = FreeFile()  ' @0x82c
    Open (global_00b4.prop_02 & "\Setup.ssu") For mode_2 As #local_00f0  ' @0x836
    local_00f4 = (((var_seg17_003a & Chr$(13)) & Chr$(10)) & var_seg17_0038)  ' @0x864
    print_file.Print local_00f4  ' @0x886
    Close  ' @0x89c
    local_00f8 = Timer()  ' @0x8a2
    global_00fe.method_vt30()  ' @0x8ac；vtable offset 0x30 method，名稱未定
End Sub

Sub Tablelist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Right$(var_seg17_002e, 1) = "\")) Then  ' @0x8bc
        global_0050 = var_seg17_002e  ' @0x8e0
    Else
        global_0050 = (var_seg17_002e & "\")  ' @0x8f0
    End If
    global_003a = (var_seg17_0050 & var_seg17_0034)  ' @0x90c
    global_0038 = var_seg17_0028  ' @0x91c
    var_seg17_0102 = ("Database Selection    Table: " & UCase$(var_seg17_0038))  ' @0x926
End Sub

Sub Tablelist_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg17_0046 = "Click ou your selection"  ' @0x96a
End Sub

Sub Thelabel_MouseMove(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg17_0046 = ""  ' @0x99a
End Sub

