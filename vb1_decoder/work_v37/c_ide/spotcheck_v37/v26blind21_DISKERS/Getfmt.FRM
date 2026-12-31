VERSION 2.00
Begin Form Getfmt
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Format Options"
   ClientHeight    =   3735
   ClientLeft      =   2685
   ClientTop       =   2745
   ClientWidth     =   4635
   Height          =   3735
   Icon            =   Getfmt.FRX:0000
   Left            =   2685
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2745
   Width           =   4635
   Begin CheckBox Check1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Verification"
      Height          =   285
      Index           =   2
      Left            =   2430
      TabIndex        =   13
      Top             =   2790
      Width           =   1905
   End
   Begin CheckBox Check1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Quick Format"
      Height          =   285
      Index           =   1
      Left            =   360
      TabIndex        =   12
      Top             =   2790
      Visible         =   0   'False
      Width           =   1905
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Diskette Type"
      Height          =   1095
      Left            =   180
      TabIndex        =   6
      Top             =   1620
      Width           =   4245
      Begin OptionButton Option1
         BackColor       =   &H00C0C0C0&
         Caption         =   "2.88 Meg (3 1/2"")"
         Height          =   285
         Index           =   4
         Left            =   2250
         TabIndex        =   11
         Top             =   720
         Width           =   1815
      End
      Begin OptionButton Option1
         BackColor       =   &H00C0C0C0&
         Caption         =   "1.44 Meg (3 1/2"")"
         Height          =   285
         Index           =   3
         Left            =   2250
         TabIndex        =   10
         Top             =   450
         Width           =   1815
      End
      Begin OptionButton Option1
         BackColor       =   &H00C0C0C0&
         Caption         =   "720K (3 1/2"")"
         Height          =   285
         Index           =   2
         Left            =   2250
         TabIndex        =   9
         Top             =   180
         Width           =   1635
      End
      Begin OptionButton Option1
         BackColor       =   &H00C0C0C0&
         Caption         =   "1.2 Meg (5 1/4"")"
         Height          =   285
         Index           =   1
         Left            =   180
         TabIndex        =   8
         Top             =   720
         Width           =   1725
      End
      Begin OptionButton Option1
         BackColor       =   &H00C0C0C0&
         Caption         =   "360K (5 1/4"")"
         Height          =   285
         Index           =   0
         Left            =   180
         TabIndex        =   7
         Top             =   450
         Width           =   1635
      End
   End
   Begin CheckBox Check1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Make System Disk"
      Height          =   285
      Index           =   0
      Left            =   1890
      TabIndex        =   5
      Top             =   720
      Width           =   1905
   End
   Begin CommandButton Command1
      Caption         =   "C&ancel"
      Height          =   375
      Index           =   1
      Left            =   2250
      TabIndex        =   2
      Top             =   3240
      Width           =   1275
   End
   Begin CommandButton Command1
      Caption         =   "&Continue"
      Height          =   375
      Index           =   0
      Left            =   810
      TabIndex        =   1
      Top             =   3240
      Width           =   1275
   End
   Begin TextBox Text1
      Height          =   285
      Left            =   270
      MaxLength       =   11
      TabIndex        =   0
      Text            =   "Diskette1"
      Top             =   690
      Width           =   1455
   End
   Begin Image Image2
      Height          =   480
      Left            =   3780
      Picture         =   Getfmt.FRX:0302
      Top             =   180
      Width           =   480
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   "Name must be between 1 and 11 characters in length."
      ForeColor       =   &H00000000&
      Height          =   465
      Index           =   1
      Left            =   270
      TabIndex        =   4
      Top             =   1080
      Width           =   3255
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   "Diskette Label: Use any combination of letters or numbers desired."
      ForeColor       =   &H00000000&
      Height          =   495
      Index           =   0
      Left            =   270
      TabIndex        =   3
      Top             =   90
      Width           =   3255
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Getfmt] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Getfmt] [event-tail] ff23 000000000000000000000000412a0000e92ab12a000000000000000000000000000000000000000000000000792a (raw, not a design property)
' [Getfmt] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Check1] [event-tail] ff0  (raw, not a design property)
' [Check1] [event-tail] ff0  (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Check1] [event-tail] ff0  (raw, not a design property)
' [Command1] [event-tail] ff11 092a0000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 092a0000000000000000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff17 000000000000912b0000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Image2] [event-tail] ff7 0000000000000000212b00000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (local_001c) = False Then GoTo @0x10  ' 保留標籤：target_mid_stmt；@0x2
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xc；Select dispatch 雙目標分支
    Select Case local_001c
    Case 0
        var_seg15_0024 = LTrim$(var_seg15_0020.prop_0b)  ' @0x1c
        If ((var_seg15_0028((0)).prop_13 = -1)) Then  ' @0x2e
            global_002c = 1  ' @0x48
        End If
        If ((var_seg15_0028(1).prop_13 = -1)) Then  ' @0x54
            global_002c = 2  ' @0x6e
        End If
        If ((var_seg15_0028(2).prop_13 = -1)) Then  ' @0x7a
            global_002c = 3  ' @0x94
        End If
        If ((var_seg15_0028(3).prop_13 = -1)) Then  ' @0xa0
            global_002c = 4  ' @0xba
        End If
        If ((var_seg15_0028(4).prop_13 = -1)) Then  ' @0xc6
            global_002c = 5  ' @0xe0
        End If
        Select Case var_seg15_0030((0)).prop_13  ' @0xec；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_0136  ' 保留標籤：branch_semantics_unverified；@0x100；Select dispatch 雙目標分支
        Select Case var_seg15_0030((0)).prop_13
        Case 1
            global_0034 = -1  ' @0x114
        Case Else
            global_0034 = 0  ' @0x126
        End Select
        Label_0136:  ' 保留標籤（結構化證據不足）
        Select Case var_seg15_0030(1).prop_13  ' @0x136；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_0182  ' 保留標籤：branch_semantics_unverified；@0x14a；Select dispatch 雙目標分支
        Select Case var_seg15_0030(1).prop_13
        Case 1
            global_0036 = 0  ' @0x15e
        Case Else
            global_0036 = (-1)  ' @0x170
        End Select
        Label_0182:  ' 保留標籤（結構化證據不足）
        Select Case var_seg15_0030(2).prop_13  ' @0x182；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_01ce  ' 保留標籤：branch_semantics_unverified；@0x196；Select dispatch 雙目標分支
        Select Case var_seg15_0030(2).prop_13
        Case 1
            global_0038 = (-1)  ' @0x1aa
        Case Else
            global_0038 = 0  ' @0x1be
        End Select
        Label_01ce:  ' 保留標籤（結構化證據不足）
        global_003a = 2  ' @0x1ce
    Case Else
        Select Case var_seg15_0030(2).prop_13
        Case 1
            global_003a = 3  ' @0x1e6
        End Select
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_003a = 1  ' @0x1fe
    Me.prop_05 = (0)  ' @0x206
    Me.prop_06 = (0)  ' @0x212
    Call seg4_Proc15()  ' @0x21e
    var_seg15_0028(3).prop_13 = -1  ' @0x226
    If (Getfmt_Proc6()) Then  ' @0x23a；間接呼叫 id2 模板命中 desc=0x2b58
        var_seg15_0030((0)).prop_09 = (0)  ' @0x248
    End If
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc2(Me, var_seg15_0020, 0)  ' @0x268
    Call seg5_Proc2(Me, var_seg15_003e((0)), 1)  ' @0x284
    Call seg5_Proc2(Me, var_seg15_003e(1), 1)  ' @0x2a6
    Call seg5_Proc2(Me, var_seg15_0044, 1)  ' @0x2c8
End Sub

Sub Form_QueryUnload(Cancel As Integer, ByVal UnloadMode As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((global_003a = 1)) Then  ' @0x2ec
        global_003a = 3  ' @0x2fa
    End If
    Call seg4_Proc23()  ' @0x306
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Set var_seg15_0050 = Nothing  ' @0x316
End Sub

Sub Image2_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg4_Proc13()  ' @0x328
End Sub

Function Getfmt_Proc6() As Integer  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_005c = GetWinFlags()  ' @0x338；間接呼叫 id2 模板命中 desc=0x100
    If ((local_005c And var_seg15_0060)) Then  ' @0x34c
        local_005a = -1  ' @0x35c
    Else
        local_005a = 0  ' @0x36a
    End If
End Function

Sub Text1_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg15_0020.prop_19 = (0)  ' @0x37e
    var_seg15_0020.prop_1a = Len(LTrim$(var_seg15_0020.prop_0b))  ' @0x38c
End Sub

