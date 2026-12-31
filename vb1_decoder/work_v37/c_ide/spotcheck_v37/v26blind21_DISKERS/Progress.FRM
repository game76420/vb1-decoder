VERSION 2.00
Begin Form Progress2
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Progress"
   ClientHeight    =   2835
   ClientLeft      =   2010
   ClientTop       =   3405
   ClientWidth     =   5175
   Height          =   2835
   Icon            =   Progress.FRX:0000
   Left            =   2010
   LinkTopic       =   "Form1"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Top             =   3405
   Width           =   5175
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Verification:"
      Height          =   195
      Index           =   1
      Left            =   2880
      TabIndex        =   6
      Top             =   180
      Width           =   1905
   End
   Begin Label Label3
      Alignment       =   1
      BackStyle       =   0
      Caption         =   "100%"
      Height          =   195
      Index           =   1
      Left            =   4050
      TabIndex        =   4
      Top             =   2610
      Width           =   555
   End
   Begin Label Label3
      BackStyle       =   0
      Caption         =   "0%"
      Height          =   195
      Index           =   0
      Left            =   2250
      TabIndex        =   5
      Top             =   2610
      Width           =   285
   End
   Begin Image Image2
      Height          =   1080
      Index           =   1
      Left            =   1170
      Picture         =   Progress.FRX:0302
      Top             =   1350
      Visible         =   0   'False
      Width           =   1080
   End
   Begin Image Image2
      Height          =   1095
      Index           =   0
      Left            =   1170
      Picture         =   Progress.FRX:3FFC
      Top             =   1350
      Visible         =   0   'False
      Width           =   1065
   End
   Begin Line Line4
      BorderColor     =   &H00FFFFFF&
      X1              =   4590
      X2              =   4590
      Y1              =   2430
      Y2              =   2520
   End
   Begin Image Image3
      Height          =   480
      Left            =   270
      Picture         =   Progress.FRX:44CA
      Top             =   1530
      Width           =   480
   End
   Begin Line Line3
      BorderColor     =   &H00000000&
      X1              =   2250
      X2              =   2250
      Y1              =   2430
      Y2              =   2520
   End
   Begin Line Line2
      BorderColor     =   &H00FFFFFF&
      X1              =   2250
      X2              =   4590
      Y1              =   2430
      Y2              =   2430
   End
   Begin Line Line1
      BorderColor     =   &H00000000&
      X1              =   2250
      X2              =   4590
      Y1              =   2520
      Y2              =   2520
   End
   Begin Label Label1
      Alignment       =   2
      BackStyle       =   0
      Caption         =   "Diskette Sector"
      Height          =   195
      Index           =   0
      Left            =   2880
      TabIndex        =   3
      Top             =   720
      Width           =   1455
   End
   Begin Label Track
      Alignment       =   2
      BackStyle       =   0
      Caption         =   "0"
      Height          =   195
      Left            =   3330
      TabIndex        =   2
      Top             =   990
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
      Left            =   720
      TabIndex        =   1
      Top             =   540
      Width           =   1725
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Progress2] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Progress2] [event-tail] ff23 000000000000000000000000791c0000e91c000000000000000000000000411c000000000000000000000000b11c (raw, not a design property)
' [Progress2] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Image2] [event-tail] ff0  (raw, not a design property)
' [Image2] [event-tail] ff0  (raw, not a design property)
' [Line4] [event-tail] ff0  (raw, not a design property)
' [Line4] [duplicate-suppressed] X1 = 4590   ' [inferred: line endpoints] (same property already emitted)
' [Image3] [event-tail] ff7 0000000000000000211d00000000 (raw, not a design property)
' [Line3] [event-tail] ff0  (raw, not a design property)
' [Line3] [duplicate-suppressed] X1 = 2250   ' [inferred: line endpoints] (same property already emitted)
' [Line2] [event-tail] ff0  (raw, not a design property)
' [Line2] [duplicate-suppressed] X1 = 2250   ' [inferred: line endpoints] (same property already emitted)
' [Line1] [event-tail] ff0  (raw, not a design property)
' [Line1] [duplicate-suppressed] X1 = 2250   ' [inferred: line endpoints] (same property already emitted)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Track] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Progress] [event-tail] ff0  (raw, not a design property)

Sub Form_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg8_0024 = Str$(MhPartIntHigh(local_0020))  ' @0x2；間接呼叫 id2 模板命中 desc=0x918；Str$（dispatch id45）
    var_seg8_001c = Val(var_seg8_0024)  ' @0x1a
    If (var_seg8_001c) = False Then GoTo @0x36  ' 保留標籤：target_mid_stmt；@0x28
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x32；Case Range 1 To 100；Select dispatch 雙目標分支
    Select Case var_seg8_001c
    Case 1 To 100
        var_seg8_002c.prop_00 = var_seg8_0024  ' @0x46
        var_seg8_002c.method_4()  ' @0x56
        Select Case var_seg8_0032((0)).prop_08  ' @0x74；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_01c4  ' 保留標籤：branch_semantics_unverified；@0x88；Select dispatch 雙目標分支
        Select Case var_seg8_0032((0)).prop_08
        Case -1
            local_0028 = (1170 + (23.55# * var_seg8_001c))  ' @0x9c
            If ((local_0028 <> var_seg8_0032((0)).prop_03)) Then  ' @0xc2
                var_seg8_0032((0)).prop_03 = local_0028  ' @0xe0
                var_seg8_0032((0)).method_4()  ' @0xf8
            End If
        Case Else
            Select Case var_seg8_0032((0)).method_4()
            Case (0)
                local_0028 = (1170 + (23.55# * var_seg8_001c))  ' @0x136
                If ((local_0028 <> var_seg8_0032(1).prop_03)) Then  ' @0x15c
                    var_seg8_0032(1).prop_03 = local_0028  ' @0x17a
                    var_seg8_0032(1).method_4()  ' @0x192
                End If
            End Select
        End Select
        Label_01c4:  ' 保留標籤（結構化證據不足）
        var_seg8_0038.prop_00 = Str$((local_0020 And 255))  ' @0x1c4；Str$（dispatch id45）
        var_seg8_0038.method_4()  ' @0x1dc
        DoEvents  ' @0x1fa
    Case Else
        Select Case var_seg8_0032((0)).method_4()
        Case 128
            var_seg8_002c.prop_00 = "Setup"  ' @0x210
        Case 129
            var_seg8_002c.prop_00 = "Begin format"  ' @0x23c
        Case 132
            var_seg8_002c.prop_00 = "Read boot sector"  ' @0x270
        Case 133
            var_seg8_002c.prop_00 = "Read FAT"  ' @0x2a8
        Case 136
            var_seg8_002c.prop_00 = "Write boot sector"  ' @0x2d8
        Case 137
            var_seg8_002c.prop_00 = "Write FAT(s)"  ' @0x310
        Case 138
            var_seg8_002c.prop_00 = "Write directory"  ' @0x344
        End Select
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Me.prop_05 = (0)  ' @0x378
    Me.prop_06 = (0)  ' @0x384
    Call seg4_Proc15()  ' @0x390
    If ((global_003c = 0)) Then  ' @0x398
        var_seg8_0040(1).prop_00 = "Verification = OFF"  ' @0x3a6
    Else
        var_seg8_0040(1).prop_00 = "Verification = ON"  ' @0x3da
    End If
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc2(Me, var_seg8_0046, 0)  ' @0x412
    Call seg5_Proc2(Me, var_seg8_002c, 0)  ' @0x42e
    Call seg5_Proc2(Me, var_seg8_004c, 1)  ' @0x44a
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg4_Proc23()  ' @0x46e
    Call MhReleaseDiskMemory()  ' @0x476
    Call MhMuscleSetup(local_0054)  ' @0x482
    Set var_seg8_0058 = Nothing  ' @0x492
End Sub

Sub Image3_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_0064 = -1  ' @0x4a4
    local_0062 = MhBreakProcess()  ' @0x4ac；間接呼叫 id2 模板命中 desc=0x6b0
End Sub

