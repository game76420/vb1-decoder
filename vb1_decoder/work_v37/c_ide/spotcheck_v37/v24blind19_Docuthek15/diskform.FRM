VERSION 2.00
Begin Form diskform
   BorderStyle     =   3
   Caption         =   "Disk Drive Substitution"
   ClientHeight    =   1725
   ClientLeft      =   4065
   ClientTop       =   2715
   ClientWidth     =   3720
   Height          =   1725
   Left            =   4065
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2715
   Width           =   3720
   Begin CommandButton OKButton
      Caption         =   "&Delete"
      Height          =   435
      Index           =   1
      Left            =   1260
      TabIndex        =   2
      Top             =   930
      Width           =   855
   End
   Begin CommandButton OKButton
      Caption         =   "&OK"
      Height          =   435
      Index           =   0
      Left            =   120
      TabIndex        =   1
      Top             =   930
      Width           =   855
   End
   Begin DriveListBox Drive1
      Height          =   315
      Left            =   120
      TabIndex        =   0
      Top             =   270
      Width           =   3315
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [diskform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [diskform] [event-tail] ff0  (raw, not a design property)
' [diskform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [diskform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [OKButton] [event-tail] ff11 a94f0000000000000000000000000000000000000000 (raw, not a design property)
' [OKButton] [event-tail] ff11 a94f0000000000000000000000000000000000000000 (raw, not a design property)
' [Drive1] [event-tail] ff0  (raw, not a design property)

Sub OKButton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_001a = 0)) Then  ' @0x2
        global_0024 = Left$(var_seg22_001e.prop_0c, 2)  ' @0x10
        global_0024 = "Disk Drive Substitution in effect"  ' @0x2e
    Else
        global_0024 = ""  ' @0x6a
        global_0024 = "Disk Drive Substitution in effect"  ' @0x80
    End If
    global_0028.method_vt30()  ' @0xba；vtable offset 0x30 method，名稱未定
End Sub

