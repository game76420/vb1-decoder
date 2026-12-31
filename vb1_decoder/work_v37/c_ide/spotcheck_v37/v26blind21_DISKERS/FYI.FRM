VERSION 2.00
Begin Form FYI
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Information for You"
   ClientHeight    =   3795
   ClientLeft      =   4035
   ClientTop       =   4215
   ClientWidth     =   6180
   ControlBox      =   0   'False
   Height          =   3795
   Icon            =   FYI.FRX:0000
   Left            =   4035
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   4215
   Width           =   6180
   Begin TextBox Text1
      Alignment       =   2
      Height          =   2985
      Left            =   270
      MultiLine       =   -1   'True
      ScrollBars      =   2
      TabIndex        =   0
      Text            =   "Text1"
      Top             =   90
      Width           =   5685
   End
   Begin CommandButton Reg_Button
      Caption         =   "Registration Information"
      Height          =   585
      Left            =   3690
      TabIndex        =   3
      Top             =   3150
      Width           =   2265
   End
   Begin CommandButton Button
      Caption         =   "OK"
      Height          =   585
      Left            =   2520
      TabIndex        =   2
      Top             =   3150
      Width           =   1065
   End
   Begin CommandButton What_is
      Caption         =   "What Is Shareware"
      Height          =   585
      Left            =   270
      TabIndex        =   1
      Top             =   3150
      Width           =   2175
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [FYI] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [FYI] [event-tail] ff23 000000000000000000000000611f00000920d11f000000000000000000000000000000000000000000000000991f (raw, not a design property)
' [FYI] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Text1] [event-tail] ff0  (raw, not a design property)
' [Reg_Button] [event-tail] ff11 41200000000000000000000000000000000000000000 (raw, not a design property)
' [Button] [event-tail] ff11 291f0000000000000000000000000000000000000000 (raw, not a design property)
' [What_is] [event-tail] ff11 79200000000000000000000000000000000000000000 (raw, not a design property)

Sub Button_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg10_001a = (((var_seg10_001c & var_seg10_001c) & var_seg10_001c) & "Collecting Files in the Windows System Directory, Please Wait")  ' @0x2
    var_seg10_0020.prop_0b = var_seg10_001a  ' @0x60
    var_seg10_0020.method_4()  ' @0x70
    Me.method_vt30()  ' @0x8e；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Me.prop_05 = (0)  ' @0x9c
    Me.prop_06 = (0)  ' @0xa8
    global_0026 = 1  ' @0xb4
    local_0024 = SendMessage(var_seg10_0020.prop_27, var_seg10_0028, -1, 0)  ' @0xbc；間接呼叫 id2 模板命中 desc=0xd40
    global_002e.prop_08 = (0)  ' @0xea
    Call seg4_Proc15()  ' @0xf8
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc2(Me, var_seg10_0020, 0)  ' @0x108
End Sub

Sub Form_QueryUnload(Cancel As Integer, ByVal UnloadMode As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((global_0026 = 1)) Then  ' @0x12c
        global_0026 = 3  ' @0x13a
    End If
    Call seg4_Proc23()  ' @0x146
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Set var_seg10_0038 = Nothing  ' @0x156
End Sub

Sub Reg_Button_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc18(Me)  ' @0x168
End Sub

Sub What_is_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc17(Me)  ' @0x180
End Sub

