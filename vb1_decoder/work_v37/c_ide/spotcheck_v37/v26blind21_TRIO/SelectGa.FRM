VERSION 2.00
Begin Form SelectGame
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Select Game"
   ControlBox      =   0   'False
   ForeColor       =   &H00C0C0C0&
   Height          =   2535
   Left            =   2850
   LinkMode        =   1
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1575
   Width           =   2220
   Begin CommandButton ButtonOk
      BackColor       =   &H00C0C0C0&
      Caption         =   "OK"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   375
      Left            =   480
      TabIndex        =   3
      Top             =   2040
      Width           =   1215
   End
   Begin OptionButton GameType
      BackColor       =   &H00C0C0C0&
      Caption         =   "&Short Game"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   375
      Index           =   2
      Left            =   360
      TabIndex        =   2
      Top             =   1320
      Width           =   1455
   End
   Begin OptionButton GameType
      BackColor       =   &H00C0C0C0&
      Caption         =   "&Half Game"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   375
      Index           =   1
      Left            =   360
      TabIndex        =   1
      Top             =   840
      Width           =   1455
   End
   Begin OptionButton GameType
      BackColor       =   &H00C0C0C0&
      Caption         =   "&Full Game"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Arial"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   375
      Index           =   0
      Left            =   360
      TabIndex        =   0
      Top             =   360
      Width           =   1455
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [SelectGame] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [SelectGame] [event-tail] ff0  (raw, not a design property)
' [SelectGame] [no-picture] Icon sentinel len=-1 (not set at design time)
' [SelectGame] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [ButtonOk] [event-tail] ff8 99160000000000000000000000000000 (raw, not a design property)
' [GameType] [event-tail] ff9 d11600000000000000000000000000000000 (raw, not a design property)
' [GameType] [event-tail] ff9 d11600000000000000000000000000000000 (raw, not a design property)
' [GameType] [event-tail] ff9 d11600000000000000000000000000000000 (raw, not a design property)

Sub ButtonOk_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg6_Proc1(var_seg15_001c)  ' @0x2
    global_0026.method_16()  ' @0xe；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub GameType_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（OptionButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg15_001c = local_0028  ' @0x34
End Sub

Function SelectGame_Proc2()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_002a = global_001c  ' @0x46
End Function

