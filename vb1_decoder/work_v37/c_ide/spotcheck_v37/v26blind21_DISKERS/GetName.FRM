VERSION 2.00
Begin Form GetName
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Enter Name Desired for Diskette Image File"
   ClientHeight    =   2550
   ClientLeft      =   3630
   ClientTop       =   4725
   ClientWidth     =   4935
   Height          =   2550
   Icon            =   GetName.FRX:0000
   Left            =   3630
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   4725
   Width           =   4935
   Begin CommandButton Command1
      Caption         =   "C&ancel"
      Height          =   375
      Index           =   1
      Left            =   2490
      TabIndex        =   2
      Top             =   2040
      Width           =   1275
   End
   Begin CommandButton Command1
      Caption         =   "&Continue"
      Height          =   375
      Index           =   0
      Left            =   1050
      TabIndex        =   1
      Top             =   2040
      Width           =   1275
   End
   Begin TextBox Text1
      Height          =   285
      Left            =   390
      TabIndex        =   0
      Text            =   "DskImage"
      Top             =   900
      Width           =   1275
   End
   Begin Image Image2
      Height          =   480
      Left            =   3900
      Picture         =   GetName.FRX:0302
      Top             =   180
      Width           =   480
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   "Name must be between 1 and 8 characters in length."
      ForeColor       =   &H00000000&
      Height          =   735
      Index           =   1
      Left            =   1830
      TabIndex        =   4
      Top             =   900
      Width           =   1815
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   "Use any combination of letters or numbers desired."
      ForeColor       =   &H00000000&
      Height          =   495
      Index           =   0
      Left            =   390
      TabIndex        =   3
      Top             =   180
      Width           =   3255
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [GetName] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [GetName] [event-tail] ff23 00000000000000000000000009240000b12479240000000000000000000000000000000000000000000000004124 (raw, not a design property)
' [GetName] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff11 d1230000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 d1230000000000000000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff17 00000000000021250000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Image2] [event-tail] ff7 0000000000000000e92400000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (local_001a) = False Then GoTo @0x10  ' 保留標籤：target_mid_stmt；@0x2
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xc；Select dispatch 雙目標分支
    Select Case local_001a
    Case 0
        var_seg12_0022 = LTrim$(var_seg12_001e.prop_0b)  ' @0x1c
        If (Len(var_seg12_0022)) Then  ' @0x2e
            If ((MhNameCheck(0, var_seg12_0022) = 0)) Then  ' @0x3c；間接呼叫 id2 模板命中 desc=0x950
                DoEvents  ' @0x58
            Else
                MsgBox "Your entry is invalid.  Please Try Again.", 0, -1  ' @0x62
                var_seg12_001e.method_19()  ' @0x9c
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xba
            End If
        End If
        global_0026 = 2  ' @0xc8
    Case 1
        global_0026 = 3  ' @0xe0
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0026 = 1  ' @0xf8
    Me.prop_05 = (0)  ' @0x100
    Me.prop_06 = (0)  ' @0x10c
    Call seg4_Proc15()  ' @0x118
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc2(Me, var_seg12_001e, 0)  ' @0x128
    Call seg5_Proc2(Me, var_seg12_002a((0)), 1)  ' @0x144
    Call seg5_Proc2(Me, var_seg12_002a(1), 1)  ' @0x166
    Call seg5_Proc2(Me, var_seg12_0030, 1)  ' @0x188
End Sub

Sub Form_QueryUnload(Cancel As Integer, ByVal UnloadMode As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((global_0026 = 1)) Then  ' @0x1ac
        global_0026 = 3  ' @0x1ba
    End If
    Call seg4_Proc23()  ' @0x1c6
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Set var_seg12_003c = Nothing  ' @0x1d6
End Sub

Sub Image2_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg4_Proc13()  ' @0x1e8
End Sub

Sub Text1_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg12_001e.prop_19 = (0)  ' @0x1f8
    var_seg12_001e.prop_1a = Len(LTrim$(var_seg12_001e.prop_0b))  ' @0x206
End Sub

