VERSION 2.00
Begin Form Getimage
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Retrieve Images"
   ClientHeight    =   3405
   ClientLeft      =   3825
   ClientTop       =   3255
   ClientWidth     =   4605
   Height          =   3405
   Icon            =   Getimage.FRX:0000
   Left            =   3825
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3255
   Width           =   4605
   Begin CommandButton Command1
      Caption         =   "&Delete"
      Height          =   375
      Index           =   2
      Left            =   3150
      TabIndex        =   4
      Top             =   1890
      Width           =   1095
   End
   Begin Timer Timer1
      Enabled         =   0   'False
      Interval        =   1
      Left            =   3060
      Top             =   2970
   End
   Begin FileListBox File1
      Height          =   1590
      Left            =   720
      Pattern         =   "*.dk~"
      TabIndex        =   3
      Top             =   900
      Width           =   1905
   End
   Begin CommandButton Command1
      Caption         =   "C&ancel"
      Height          =   375
      Index           =   1
      Left            =   1560
      TabIndex        =   1
      Top             =   2700
      Width           =   1095
   End
   Begin CommandButton Command1
      Caption         =   "&Continue"
      Height          =   375
      Index           =   0
      Left            =   240
      TabIndex        =   0
      Top             =   2700
      Width           =   1095
   End
   Begin Label Label2
      Alignment       =   2
      BackStyle       =   0
      Caption         =   "Delete Highlighted Disk Image File"
      Height          =   735
      Left            =   2880
      TabIndex        =   5
      Top             =   1260
      Width           =   1545
   End
   Begin Image Image2
      Height          =   480
      Left            =   90
      Picture         =   Getimage.FRX:0302
      Top             =   180
      Width           =   480
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   "Currently Stored Disk Images"
      ForeColor       =   &H00000000&
      Height          =   495
      Left            =   720
      TabIndex        =   2
      Top             =   180
      Width           =   1905
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Getimage] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Getimage] [event-tail] ff23 000000000000000000000000b11a0000591b211b000000000000000000000000000000000000000000000000e91a (raw, not a design property)
' [Getimage] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff11 411a0000000000000000000000000000000000000000 (raw, not a design property)
' [Timer1] [event-tail] ff1 c91b (raw, not a design property)
' [File1] [event-tail] ff14 0000791a000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 411a0000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 411a0000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Image2] [event-tail] ff7 0000000000000000911b00000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x1f2  ' @0x2
    If ((var_seg7_001e.prop_15 = (-1))) = False Then GoTo Label_0062  ' 保留標籤：crossing_then_to_else；@0x8
    If ((local_001a <> 1)) = False Then GoTo Label_0062  ' 保留標籤：external_entry_into_body；@0x1e
    MsgBox "No file is highlighted", 0, -1  ' @0x2c
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x54
    Label_0062:  ' 保留標籤（結構化證據不足）
    var_seg7_0022 = LTrim$(var_seg7_001e.prop_16(var_seg7_001e.prop_15))  ' @0x62
    If (local_001a) = False Then GoTo @0x8c  ' 保留標籤：target_mid_stmt；@0x7e
    GoTo Label_01ee  ' 保留標籤：branch_semantics_unverified；@0x88；Select dispatch 雙目標分支
    Select Case local_001a
    Case 0
        var_seg7_0028 = ((global_0026.prop_02 + "\") + var_seg7_0022)  ' @0x98
        global_002a = 2  ' @0xbe
    Case 1
        global_002a = 3  ' @0xd6
    Case 2
        local_002c = MsgBox(("Are you sure that you want to delete the disk image called " & LTrim$(var_seg7_0022)), ((32 + 1) + 256), "Diskers Message")  ' @0xee
        If (local_002c) = False Then GoTo @0x178  ' 保留標籤：target_mid_stmt；@0x16a
        GoTo Label_01e6  ' 保留標籤：branch_semantics_unverified；@0x174；Select dispatch 雙目標分支
        If ((local_002c = 1)) Then GoTo @0x182 Else GoTo @0x1da
        var_seg7_0028 = ((global_0026.prop_02 + "\") + var_seg7_0022)  ' @0x186
        Kill var_seg7_0028  ' @0x1ae
        var_seg7_001e.method_4()  ' @0x1b8
        GoTo Label_01e6  ' 保留標籤：branch_semantics_unverified；@0x1d6
    End Select
    Label_01ee:  ' 保留標籤（結構化證據不足）
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1ee
    If (local_001a) = False Then GoTo @0x208  ' 保留標籤：target_mid_stmt；@0x1fa
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x204；Select dispatch 雙目標分支
    If ((local_001a = 2)) Then GoTo @0x212 Else GoTo @0x29c
    If ((Err = 53)) Then  ' @0x214
        var_seg7_002e = "Sorry, the file you named could not be found."  ' @0x222
    Else
        var_seg7_002e = "Sorry, unable to delete file."  ' @0x264
    End If
    Resume Next  ' @0x294
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x298
    var_seg7_002e = (((((var_seg7_0030 & Err) & var_seg7_0032) & """") & Error$(Err)) & """")  ' @0x2a0
    Call seg4_Proc10(var_seg7_002e, var_seg7_0034)  ' @0x2e0
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub File1_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Command1_Click(0)  ' @0x304
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_002a = 1  ' @0x31a
    var_seg7_001e.prop_0c = global_0026.prop_02  ' @0x322
    Me.prop_05 = (0)  ' @0x334
    Me.prop_06 = (0)  ' @0x340
    Call seg4_Proc15()  ' @0x34c
    var_seg7_0038.prop_02 = -1  ' @0x354
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc2(Me, var_seg7_003e, 0)  ' @0x36a
    Call seg5_Proc2(Me, var_seg7_001e, 0)  ' @0x386
    Call seg5_Proc2(Me, var_seg7_0044, 1)  ' @0x3a2
End Sub

Sub Form_QueryUnload(Cancel As Integer, ByVal UnloadMode As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((global_002a = 1)) Then  ' @0x3c6
        global_002a = 3  ' @0x3d4
    End If
    Call seg4_Proc23()  ' @0x3e0
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Set var_seg7_0050 = Nothing  ' @0x3f0
End Sub

Sub Image2_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg4_Proc13()  ' @0x402
End Sub

Sub Timer1_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg7_0038.prop_02 = (0)  ' @0x412
    If ((var_seg7_001e.prop_14 = (0))) Then  ' @0x420
        MsgBox "There are no stored disk images to restore", 0, -1  ' @0x434
        Me.method_vt30()  ' @0x470；vtable offset 0x30 method，名稱未定
    Else
        var_seg7_001e.prop_15 = (0)  ' @0x47c
    End If
End Sub

