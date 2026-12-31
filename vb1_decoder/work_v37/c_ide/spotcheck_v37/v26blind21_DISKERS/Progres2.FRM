VERSION 2.00
Begin Form Progress
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Progress"
   ClientHeight    =   2835
   ClientLeft      =   4830
   ClientTop       =   2925
   ClientWidth     =   5175
   Height          =   2835
   Icon            =   Progres2.FRX:0000
   Left            =   4830
   LinkTopic       =   "Form1"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Top             =   2925
   Width           =   5175
   Begin Timer Timer1
      Interval        =   1
      Left            =   1710
      Top             =   2250
   End
   Begin Image Image3
      Height          =   480
      Left            =   2790
      Picture         =   Progres2.FRX:0302
      Top             =   2250
      Width           =   480
   End
   Begin Line Line4
      BorderColor     =   &H00FFFFFF&
      X1              =   3600
      X2              =   3600
      Y1              =   1800
      Y2              =   1890
   End
   Begin Line Line3
      BorderColor     =   &H00000000&
      X1              =   1260
      X2              =   1260
      Y1              =   1800
      Y2              =   1890
   End
   Begin Line Line2
      BorderColor     =   &H00FFFFFF&
      X1              =   1260
      X2              =   3600
      Y1              =   1800
      Y2              =   1800
   End
   Begin Line Line1
      BorderColor     =   &H00000000&
      X1              =   1260
      X2              =   3600
      Y1              =   1890
      Y2              =   1890
   End
   Begin Label Label1
      Alignment       =   2
      BackStyle       =   0
      Caption         =   "Diskette Sector"
      Height          =   195
      Left            =   3420
      TabIndex        =   3
      Top             =   540
      Width           =   1455
   End
   Begin Image Image1
      Height          =   465
      Left            =   180
      Picture         =   Progres2.FRX:0F3C
      Top             =   2160
      Width           =   1245
   End
   Begin Image Tower
      Height          =   1755
      Left            =   475
      Picture         =   Progres2.FRX:150A
      Top             =   450
      Width           =   660
   End
   Begin Image Image2
      Height          =   1095
      Left            =   3690
      Picture         =   Progres2.FRX:207C
      Top             =   1080
      Width           =   1065
   End
   Begin Image MoveLeft
      Height          =   480
      Left            =   3240
      Picture         =   Progres2.FRX:254A
      Top             =   1350
      Visible         =   0   'False
      Width           =   480
   End
   Begin Label Track
      Alignment       =   2
      BackStyle       =   0
      Caption         =   "0"
      Height          =   195
      Left            =   3690
      TabIndex        =   2
      Top             =   810
      Width           =   645
   End
   Begin Label Label2
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   "Percent Complete"
      ForeColor       =   &H00000000&
      Height          =   255
      Left            =   540
      TabIndex        =   0
      Top             =   90
      Width           =   1995
   End
   Begin Label Progress
      Alignment       =   2
      BackColor       =   &H00FFFF80&
      BorderStyle     =   1
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00000000&
      Height          =   255
      Left            =   1440
      TabIndex        =   1
      Top             =   540
      Width           =   1095
   End
   Begin Image MoveRight
      Height          =   480
      Left            =   1170
      Picture         =   Progres2.FRX:27C4
      Top             =   1350
      Visible         =   0   'False
      Width           =   480
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Progress] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Progress] [event-tail] ff23 000000000000000000000000d1250000412600000000000000000000000099250000000000000000000000000926 (raw, not a design property)
' [Progress] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Timer1] [event-tail] ff1 b126 (raw, not a design property)
' [Image3] [event-tail] ff7 0000000000000000792600000000 (raw, not a design property)
' [Line4] [event-tail] ff0  (raw, not a design property)
' [Line4] [duplicate-suppressed] X1 = 3600   ' [inferred: line endpoints] (same property already emitted)
' [Line3] [event-tail] ff0  (raw, not a design property)
' [Line3] [duplicate-suppressed] X1 = 1260   ' [inferred: line endpoints] (same property already emitted)
' [Line2] [event-tail] ff0  (raw, not a design property)
' [Line2] [duplicate-suppressed] X1 = 1260   ' [inferred: line endpoints] (same property already emitted)
' [Line1] [event-tail] ff0  (raw, not a design property)
' [Line1] [duplicate-suppressed] X1 = 1260   ' [inferred: line endpoints] (same property already emitted)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Image1] [event-tail] ff0  (raw, not a design property)
' [Tower] [event-tail] ff0  (raw, not a design property)
' [Image2] [event-tail] ff0  (raw, not a design property)
' [MoveLeft] [event-tail] ff0  (raw, not a design property)
' [Track] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Progress] [event-tail] ff0  (raw, not a design property)
' [MoveRight] [event-tail] ff0  (raw, not a design property)

Sub Form_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg13_0028.prop_00 = Str$(MhPartIntHigh(local_0020))  ' @0x2；間接呼叫 id2 模板命中 desc=0x918；Str$（dispatch id45）
    var_seg13_001c = Val(var_seg13_0028.prop_00)  ' @0x20
    If (var_seg13_001c) = False Then GoTo @0x42  ' 保留標籤：target_mid_stmt；@0x34
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x3e；Case Range 1 To 100；Select dispatch 雙目標分支
    Select Case var_seg13_001c
    Case 1 To 100
        Select Case var_seg13_002e.prop_08  ' @0x52；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_0108  ' 保留標籤：branch_semantics_unverified；@0x60；Select dispatch 雙目標分支
        Select Case var_seg13_002e.prop_08
        Case -1
            var_seg13_002e.prop_03 = ((var_seg13_0034.prop_03 - var_seg13_002e.prop_05) - (var_seg13_001a * (var_seg13_001c / 100)))  ' @0x74
        Case (0)
            var_seg13_0040.prop_03 = ((var_seg13_003a.prop_03 + var_seg13_003a.prop_05) + (var_seg13_001a * (var_seg13_001c / 100)))  ' @0xc4
        End Select
        Label_0108:  ' 保留標籤（結構化證據不足）
        var_seg13_0046.prop_00 = Str$((local_0020 And 255))  ' @0x108；Str$（dispatch id45）
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Me.prop_05 = (0)  ' @0x130
    Me.prop_06 = (0)  ' @0x13c
    Call seg4_Proc15()  ' @0x148
    Call Form_Paint()  ' @0x150
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc2(Me, var_seg13_004c, 0)  ' @0x160
    Call seg5_Proc2(Me, var_seg13_0028, 0)  ' @0x17c
    Call seg5_Proc2(Me, var_seg13_0052, 1)  ' @0x198
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg4_Proc23()  ' @0x1bc
    Call MhReleaseDiskMemory()  ' @0x1c4
End Sub

Sub Image3_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_0062 = -1  ' @0x1d8
    local_0060 = MhBreakProcess()  ' @0x1e0；間接呼叫 id2 模板命中 desc=0x6b0
End Sub

Sub Timer1_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg13_0068.prop_02 = (0)  ' @0x1fa
    Select Case var_seg13_002e.prop_08  ' @0x208；DUP_SELECT Select Case 頭（第二十二輪 D）
    GoTo Label_02cc  ' 保留標籤：branch_semantics_unverified；@0x216；Select dispatch 雙目標分支
    If ((var_seg13_002e.prop_08 = -1)) Then GoTo @0x226 Else GoTo @0x276
    var_seg13_002e.prop_03 = (var_seg13_0034.prop_03 - var_seg13_002e.prop_05)  ' @0x228
    var_seg13_001a = (((var_seg13_0034.prop_03 - var_seg13_003a.prop_03) - var_seg13_003a.prop_05) - var_seg13_002e.prop_05)  ' @0x244
    GoTo Label_02cc  ' 保留標籤：branch_semantics_unverified；@0x272
    var_seg13_0040.prop_03 = (var_seg13_003a.prop_03 + var_seg13_003a.prop_05)  ' @0x27a
    var_seg13_001a = (((var_seg13_0034.prop_03 - var_seg13_003a.prop_03) - var_seg13_003a.prop_05) - var_seg13_002e.prop_05)  ' @0x296
    Label_02cc:  ' 保留標籤（結構化證據不足）
    var_seg13_0034.method_4()  ' @0x2cc
    var_seg13_003a.method_4()  ' @0x2ea
    var_seg13_006e.method_4()  ' @0x308
    var_seg13_0034.method_4()  ' @0x326
    var_seg13_001e = var_seg13_003a.prop_03  ' @0x344
End Sub

