VERSION 2.00
Begin Form GetErase
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Disk Erase Options"
   ClientHeight    =   2895
   ClientLeft      =   2685
   ClientTop       =   2745
   ClientWidth     =   7395
   Height          =   2895
   Icon            =   GetErase.FRX:0000
   Left            =   2685
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2745
   Width           =   7395
   Begin CommandButton Command1
      Caption         =   "C&ancel"
      Height          =   375
      Index           =   1
      Left            =   3660
      TabIndex        =   1
      Top             =   2340
      Width           =   1275
   End
   Begin CommandButton Command1
      Caption         =   "&Continue"
      Height          =   375
      Index           =   0
      Left            =   2130
      TabIndex        =   0
      Top             =   2340
      Width           =   1275
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   "Name must be between 1 and 11 characters in length."
      ForeColor       =   &H00000000&
      Height          =   735
      Index           =   2
      Left            =   90
      TabIndex        =   4
      Top             =   720
      Width           =   7215
   End
   Begin Image Image2
      Height          =   480
      Left            =   90
      Picture         =   GetErase.FRX:0302
      Top             =   90
      Width           =   480
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   "Name must be between 1 and 11 characters in length."
      ForeColor       =   &H00000000&
      Height          =   585
      Index           =   1
      Left            =   90
      TabIndex        =   3
      Top             =   1530
      Width           =   7215
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H0080FFFF&
      BorderStyle     =   1
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00000000&
      Height          =   555
      Index           =   0
      Left            =   630
      TabIndex        =   2
      Top             =   90
      Width           =   6675
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [GetErase] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [GetErase] [event-tail] ff23 000000000000000000000000091e0000791e411e000000000000000000000000000000000000000000000000d11d (raw, not a design property)
' [GetErase] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff11 991d0000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 991d0000000000000000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Image2] [event-tail] ff7 0000000000000000b11e00000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (local_001a) = False Then GoTo @0x10  ' 保留標籤：target_mid_stmt；@0x2
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xc；Select dispatch 雙目標分支
    Select Case local_001a
    Case 0
        var_seg9_001e(1).prop_0a = (0)  ' @0x1c
        var_seg9_001e(2).prop_0a = (0)  ' @0x30
        var_seg9_001e((0)).prop_00 = ((Chr$(13) & Chr$(10)) & "W O R K I N G")  ' @0x44
        var_seg9_0024((0)).prop_08 = (0)  ' @0x7a
        var_seg9_0024(1).prop_08 = (0)  ' @0x8e
        Me.method_vt28()  ' @0xa2
        Call Form_Paint()  ' @0xa8
        DoEvents  ' @0xb0
        global_0028 = 2  ' @0xb4
    Case 1
        global_0028 = 3  ' @0xcc
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0028 = 1  ' @0xe4
    Me.prop_05 = (0)  ' @0xec
    Me.prop_06 = (0)  ' @0xf8
    Call seg4_Proc15()  ' @0x104
    var_seg9_002a = (((("The DOS file system is designed in such a way that partial or complete versions of discarded files may still be retained in unused sectors of the disk." & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10))  ' @0x10c
    var_seg9_002c = (((("In fact, when DOS deletes a file, it only modifies the directory entry and does not actually erase the contents of the file. Any user with a disk sector editor or similar utility can view (and even recover) these abandoned file fragments." & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10))  ' @0x1ce
    var_seg9_002e = "To ensure that abandoned file fragments are secure from unauthorized access, you should format the diskette instead of simply erasing the file."  ' @0x2e8
    var_seg9_001e((0)).prop_00 = var_seg9_002a  ' @0x386
    var_seg9_001e(1).prop_00 = var_seg9_002e  ' @0x39c
    var_seg9_001e(2).prop_00 = var_seg9_002c  ' @0x3b2
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    For local_0030 = 0 To 2  ' @0x3d0
        If (var_seg9_001e(local_0030).prop_0a) Then  ' @0x3e0
            Call seg5_Proc2(Me, var_seg9_001e(local_0030), 1)  ' @0x3f6
        End If
    Next local_0030  ' @0x41e
    Call seg5_Proc2(Me, var_seg9_0034, 1)  ' @0x42a
End Sub

Sub Form_QueryUnload(Cancel As Integer, ByVal UnloadMode As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((global_0028 = 1)) Then  ' @0x44e
        global_0028 = 3  ' @0x45c
    End If
    Call seg4_Proc23()  ' @0x468
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Set var_seg9_0040 = Nothing  ' @0x478
End Sub

Sub Image2_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg4_Proc13()  ' @0x48a
End Sub

