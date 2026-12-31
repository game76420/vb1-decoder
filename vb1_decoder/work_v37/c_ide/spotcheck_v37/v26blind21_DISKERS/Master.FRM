VERSION 2.00
Begin Form Master
   Caption         =   "Diskers - Diskette Maker & Manager"
   ClientHeight    =   5790
   ClientLeft      =   2940
   ClientTop       =   1920
   ClientWidth     =   7395
   Height          =   5790
   Icon            =   Master.FRX:0000
   Left            =   2940
   LinkTopic       =   "MDIForm1"
   Top             =   1920
   Width           =   7395
   Begin PictureBox Matte
      Align           =   1
      BackColor       =   &H00C0C0C0&
      Height          =   5775
      Left            =   0
      ScaleMode       =   1
      TabIndex        =   7
      Top             =   0
      Width           =   7395
      Begin Timer Timerx
         Enabled         =   0   'False
         Interval        =   1
         Left            =   9810
         Top             =   4860
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   11
         Left            =   10350
         Picture         =   Master.FRX:0302
         ScaleMode       =   1
         TabIndex        =   21
         TabStop         =   0   'False
         Top             =   1080
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   10
         Left            =   10980
         Picture         =   Master.FRX:0F3C
         ScaleMode       =   1
         TabIndex        =   20
         TabStop         =   0   'False
         Top             =   3960
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   9
         Left            =   10350
         Picture         =   Master.FRX:1B76
         ScaleMode       =   1
         TabIndex        =   19
         TabStop         =   0   'False
         Top             =   1890
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   8
         Left            =   11430
         Picture         =   Master.FRX:27B0
         ScaleMode       =   1
         TabIndex        =   18
         TabStop         =   0   'False
         Top             =   5220
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   7
         Left            =   10080
         Picture         =   Master.FRX:33EA
         ScaleMode       =   1
         TabIndex        =   17
         TabStop         =   0   'False
         Top             =   450
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   6
         Left            =   9270
         Picture         =   Master.FRX:4024
         ScaleMode       =   1
         TabIndex        =   16
         TabStop         =   0   'False
         Top             =   1980
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   5
         Left            =   11430
         Picture         =   Master.FRX:4C5E
         ScaleMode       =   1
         TabIndex        =   15
         TabStop         =   0   'False
         Top             =   2610
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   2
         Left            =   11430
         Picture         =   Master.FRX:5898
         ScaleMode       =   1
         TabIndex        =   14
         TabStop         =   0   'False
         Top             =   720
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   3
         Left            =   11430
         Picture         =   Master.FRX:64D2
         ScaleMode       =   1
         TabIndex        =   13
         TabStop         =   0   'False
         Top             =   90
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   0
         Left            =   11430
         Picture         =   Master.FRX:710C
         ScaleMode       =   1
         TabIndex        =   12
         TabStop         =   0   'False
         Top             =   4680
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   1
         Left            =   11520
         Picture         =   Master.FRX:7D46
         ScaleMode       =   1
         TabIndex        =   11
         TabStop         =   0   'False
         Top             =   1980
         Width           =   480
      End
      Begin PictureBox Picture1
         AutoSize        =   -1   'True
         BackColor       =   &H00C0C0C0&
         BorderStyle     =   0
         Height          =   480
         Index           =   4
         Left            =   11430
         Picture         =   Master.FRX:8980
         ScaleMode       =   1
         TabIndex        =   10
         TabStop         =   0   'False
         Top             =   1350
         Width           =   480
      End
      Begin CommandButton Command1
         Caption         =   "Copy &From Diskette"
         Height          =   375
         Index           =   6
         Left            =   1620
         TabIndex        =   2
         Top             =   900
         Width           =   1815
      End
      Begin CommandButton Command1
         Caption         =   "Copy &To Diskette"
         Height          =   375
         Index           =   5
         Left            =   1620
         TabIndex        =   1
         Top             =   470
         Width           =   1815
      End
      Begin CommandButton Command1
         Caption         =   "&View Diskette Contents"
         Height          =   375
         Index           =   4
         Left            =   1620
         TabIndex        =   0
         Top             =   45
         Width           =   2175
      End
      Begin CommandButton Command1
         Caption         =   "&Erase Diskette"
         Height          =   375
         Index           =   3
         Left            =   5310
         TabIndex        =   6
         Top             =   900
         Width           =   1635
      End
      Begin CommandButton Command1
         Caption         =   "F&ormat Diskette"
         Height          =   375
         Index           =   2
         Left            =   5310
         TabIndex        =   5
         Top             =   470
         Width           =   1635
      End
      Begin CommandButton Command1
         Caption         =   "&Make Disk Image"
         Height          =   375
         Index           =   0
         Left            =   3510
         TabIndex        =   3
         Top             =   470
         Width           =   1725
      End
      Begin OptionButton Option1
         BackColor       =   &H00C0C0C0&
         Caption         =   "Drive B:"
         ForeColor       =   &H00000000&
         Height          =   255
         Index           =   1
         Left            =   630
         TabIndex        =   9
         Top             =   300
         Width           =   1095
      End
      Begin OptionButton Option1
         BackColor       =   &H00C0C0C0&
         Caption         =   "Drive A:"
         ForeColor       =   &H00000000&
         Height          =   255
         Index           =   0
         Left            =   630
         TabIndex        =   8
         Top             =   60
         Width           =   1095
      End
      Begin CommandButton Command1
         Caption         =   "&Use Disk Image"
         Height          =   375
         Index           =   1
         Left            =   3510
         TabIndex        =   4
         Top             =   900
         Width           =   1725
      End
      Begin Label HiddonLabel
         Caption         =   "Label1"
         Height          =   255
         Left            =   10020
         TabIndex        =   22
         Top             =   2700
         Width           =   1095
      End
      Begin Image Exit_Sign
         Height          =   795
         Left            =   450
         Picture         =   Master.FRX:95BA
         Top             =   2970
         Width           =   1470
      End
      Begin Image Image2
         Height          =   480
         Left            =   90
         Picture         =   Master.FRX:A1BC
         Top             =   90
         Width           =   480
      End
      Begin Image Image1
         Height          =   2370
         Left            =   3780
         Picture         =   Master.FRX:A4BE
         Top             =   1980
         Width           =   2310
      End
   End
   Begin Menu Menus
      Caption         =   "&Disk operations"
      Index           =   0
      Begin Menu MenuDisk
         Caption         =   "&View Diskette Contents"
         Index           =   0
      End
      Begin Menu MenuDisk
         Caption         =   "-"
         Index           =   1
      End
      Begin Menu MenuDisk
         Caption         =   "Copy &To Diskette"
         Index           =   2
      End
      Begin Menu MenuDisk
         Caption         =   "Copy &From Diskette"
         Index           =   3
      End
      Begin Menu MenuDisk
         Caption         =   "-"
         Index           =   4
      End
      Begin Menu MenuDisk
         Caption         =   "&Make Disk Image"
         Index           =   5
      End
      Begin Menu MenuDisk
         Caption         =   "&Use Disk Image"
         Index           =   6
      End
      Begin Menu MenuDisk
         Caption         =   "-"
         Index           =   7
      End
      Begin Menu MenuDisk
         Caption         =   "F&ormat Diskette"
         Index           =   8
      End
      Begin Menu MenuDisk
         Caption         =   "&Erase Diskette"
         Index           =   9
      End
      Begin Menu MenuDisk
         Caption         =   "-"
         Index           =   10
      End
      Begin Menu MenuDisk
         Caption         =   "E&xit"
         Index           =   11
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Master] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Master] [event-tail] ff12 000000000000000000000000b118e9182119000000000000 (raw, not a design property)
' [Matte] [event-tail] ff19 0000000000000000000000000000000000000000000000000000000000000000791800000000 (raw, not a design property)
' [Matte] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Timerx] [event-tail] ff1 c919 (raw, not a design property)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff11 11160000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 11160000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 11160000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 11160000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 11160000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 11160000000000000000000000000000000000000000 (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Command1] [event-tail] ff11 11160000000000000000000000000000000000000000 (raw, not a design property)
' [HiddonLabel] [event-tail] ff12 991700000000000000000000000000000000000000000000 (raw, not a design property)
' [Exit_Sign] [event-tail] ff7 0000000000000000291700006117 (raw, not a design property)
' [Image2] [event-tail] ff7 0000000000000000091800004118 (raw, not a design property)
' [Image1] [event-tail] ff7 d117000000000000000000000000 (raw, not a design property)
' [Menus] [event-tail] ff0  (raw, not a design property)
' [Menus] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [structural] prop_6 = 255 (separator flag, encoded as Caption "-")
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [structural] prop_6 = 255 (separator flag, encoded as Caption "-")
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [structural] prop_6 = 255 (separator flag, encoded as Caption "-")
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)
' [MenuDisk] [structural] prop_6 = 255 (separator flag, encoded as Caption "-")
' [MenuDisk] [event-tail] ff1 b916 (raw, not a design property)

Sub Master_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    Call seg5_Proc1(var_seg6_0022, var_seg6_0028, 1, -1)  ' @0x2
    Call seg4_Proc13()  ' @0x26
    global_002c = 0  ' @0x2e
    var_seg6_0022.prop_08 = 1435  ' @0x36
    var_seg6_001e = (("DISKERS" & var_seg6_002e) & var_seg6_0030)  ' @0x46
    var_seg6_001e = ((var_seg6_001e & "Copyright 1995 - Fineware Systems") & var_seg6_0030)  ' @0x68
    If (global_0032) = False Then GoTo @0xb2  ' 保留標籤：target_mid_stmt；@0xa4
    GoTo Label_02a2  ' 保留標籤：branch_semantics_unverified；@0xae；Select dispatch 雙目標分支
    Select Case global_0032
    Case 0
        var_seg6_001e = ((var_seg6_001e & "This program is shareware.  This means that you have the right to use and evaluate this program for 30 days.") & var_seg6_0030)  ' @0xbe
        var_seg6_001e = (var_seg6_001e & "If you find this program to be useful, then you must purchase it.  Order forms and ordering information is available ")  ' @0x146
        var_seg6_001e = (var_seg6_001e & "within the online Help file and in the file ORDER.TXT that is located within the application's directory.")  ' @0x1d0
    Case -1
        var_seg6_001e = (var_seg6_001e & var_seg6_0034)  ' @0x25e
        global_0038.method_vt2c()  ' @0x26e
        global_0038.ctl_4.prop_09 = (0)  ' @0x276
        global_0038.ctl_2.prop_09 = (0)  ' @0x288
    End Select
    Label_02a2:  ' 保留標籤（結構化證據不足）
    global_0038.ctl_1.prop_0b = var_seg6_001e  ' @0x2a2
    global_0038.method_15()  ' @0x2b6；method_15 推定 Show（Tier B 名稱）
    Do While ((global_003a = 1))  ' @0x2d8
        DoEvents  ' @0x2e6
    Loop  ' @0x2ea
    var_seg6_0022.prop_08 = Me.prop_08  ' @0x2f0
    global_002c = -1  ' @0x300
End Sub

Sub Master_Proc1()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg6_001a = 0  ' @0x310
    var_seg6_0044((0)).prop_05 = Me.prop_17  ' @0x318
    local_003c = Me.prop_17  ' @0x32e
    For local_003e = local_003c To (local_003c / 2#) Step (-27)  ' @0x33c
        local_0040 = (local_0040 + 1)  ' @0x360
        var_seg6_0044((0)).method_21(local_003e)  ' @0x36e；method_21 推定 Move（Tier B 名稱）
        If ((local_0040 Mod 2)) = False Then GoTo @0x3b0  ' 保留標籤：target_mid_stmt；@0x39e
        GoTo Label_0408  ' 保留標籤：branch_semantics_unverified；@0x3ac；Select dispatch 雙目標分支
        Select Case (local_0040 Mod 2)
        Case 0
            var_seg6_0044((0)).prop_03 = var_seg6_0044(7).prop_28  ' @0x3bc
        Case Else
            var_seg6_0044((0)).prop_03 = var_seg6_0044(10).prop_28  ' @0x3e2
        End Select
    Next local_003e  ' @0x408
    var_seg6_0044((0)).prop_03 = var_seg6_0044(6).prop_28  ' @0x414
    var_seg6_004a.prop_03 = 1000  ' @0x432
    var_seg6_004a.prop_02 = -1  ' @0x442
End Sub

Sub Command1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_0072 = 0  ' @0x458
    var_seg6_001a = (-1)  ' @0x460
    global_0074 = 0  ' @0x46a
    If ((var_seg6_0078((0)).prop_13 = -1)) Then  ' @0x472
        local_0054 = 1  ' @0x48c
    End If
    If ((var_seg6_0078(1).prop_13 = -1)) Then  ' @0x498
        local_0054 = 2  ' @0x4b2
    End If
    If (local_004e) = False Then GoTo @0x4cc  ' 保留標籤：target_mid_stmt；@0x4be
    GoTo Label_1b1e  ' 保留標籤：branch_semantics_unverified；@0x4c8；Select dispatch 雙目標分支
    Select Case local_004e
    Case 0
        global_002c = 0  ' @0x4d8
        global_007e.ctl_1.prop_08 = 1435  ' @0x4e0
        global_0074 = 0  ' @0x4f4
        global_0082.method_15()  ' @0x4fc；method_15 推定 Show（Tier B 名稱）
        Do While ((global_0072 = 1))  ' @0x51e
            DoEvents  ' @0x52c
        Loop  ' @0x530
        If ((global_0072 = 2)) Then  ' @0x536
            On Error GoTo @0x1b2c  ' @0x544
        Else
            global_0082.method_vt30()  ' @0x550；vtable offset 0x30 method，名稱未定
        End If
        var_seg6_0022.prop_08 = Me.prop_08  ' @0x55c
        global_002c = -1  ' @0x56c
    Case Else
        Select Case global_0082.method_vt30()
        Case 1
            global_002c = 0  ' @0x584
            If (Len(var_seg6_0084)) Then  ' @0x58c
                var_seg6_0086 = var_seg6_0084  ' @0x59a
                global_0072 = 2  ' @0x5a4
                global_007e.ctl_1.prop_08 = 1435  ' @0x5ac
            Else
                global_002c = 0  ' @0x5c6
                global_007e.ctl_1.prop_08 = 1435  ' @0x5ce
                global_0074 = 0  ' @0x5e2
                global_008a.method_15()  ' @0x5ea；method_15 推定 Show（Tier B 名稱）
                Do While ((global_0072 = 1))  ' @0x60c
                    DoEvents  ' @0x61a
                Loop  ' @0x61e
            End If
            Label_062e:  ' 保留標籤（結構化證據不足）
            If ((global_0072 = 2)) = False Then GoTo Label_0e2c  ' 保留標籤：branch_back_to_if_head；@0x62e
            If (Len(var_seg6_0084)) Then  ' @0x63c
                var_seg6_0058 = var_seg6_0086  ' @0x64a
            Else
                var_seg6_0058 = LTrim$(global_008a.ctl_3.prop_16(global_008a.ctl_3.prop_15))  ' @0x65a
                global_008a.method_vt30()  ' @0x67e；vtable offset 0x30 method，名稱未定
            End If
            Call Master_Proc10()  ' @0x68a
            global_008e.method_15()  ' @0x692；method_15 推定 Show（Tier B 名稱）
            global_008e.prop_00 = ("Image Name: " & var_seg6_0058)  ' @0x6b4
            global_008e.ctl_15.prop_08 = -1  ' @0x6dc
            global_008e.method_4()  ' @0x6ee
            DoEvents  ' @0x70c
            local_005a = MhSetImageFileNameM(global_0086)  ' @0x710；間接呼叫 id2 模板命中 desc=0x838
            If (local_005a) Then  ' @0x726
                MsgBox "Invalid image filename.", 0, -1  ' @0x730
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x758
            End If
            local_0052.field_046c = local_0054  ' @0x762
            local_0052.field_0434 = 100  ' @0x770
            local_0052.field_043c = 1  ' @0x77e
            local_0052.field_044c = global_008e.prop_02  ' @0x78a
            local_0052.field_02e4 = 0  ' @0x79e
            local_005a = MhDiskCopyVB(local_0052)  ' @0x7aa；間接呼叫 id2 模板命中 desc=0x870
            Call Master_Proc19()  ' @0x7c0
            If (local_005a) Then  ' @0x7c8
                local_0070 = MhECode()  ' @0x7d2；間接呼叫 id2 模板命中 desc=0x8a8
                If (call:MhECode()) = False Then GoTo @0x7fc  ' 保留標籤：target_mid_stmt；@0x7e4；間接呼叫 id2 模板命中 desc=0x8a8
                GoTo @0xc1e  ' 保留標籤：branch_semantics_unverified；@0x7f8；Select dispatch 雙目標分支
                Select Case MhECode()
                Case 8
                    var_seg6_005c = "Could not allocate buffer memory."  ' @0x80a
                Case (-1)
                    var_seg6_005c = "Disk surface is bad."  ' @0x850
                Case (-2)
                    var_seg6_005c = "Directory area is bad."  ' @0x88a
                Case (-3)
                    var_seg6_005c = "File allocation table (FAT) area is bad."  ' @0x8c6
                Case (-4)
                    var_seg6_005c = "Track 0 is bad."  ' @0x914
                Case (-5)
                    var_seg6_005c = "Attempted to format fixed disk."  ' @0x948
                Case (-6)
                    var_seg6_005c = "Disk invalid or not present."  ' @0x98c
                Case (-7)
                    var_seg6_005c = "Invalid Format Type for drive."  ' @0x9ce
                Case (-31)
                    var_seg6_005c = "DPMI intermode calling error."  ' @0xa14
                Case (-255)
                    var_seg6_005c = "User cancelled with Ctrl-C, or Ctrl-Break."  ' @0xa58
                Case (-256)
                    var_seg6_005c = "No operation currently in progress. "  ' @0xaaa
                Case (-257)
                    var_seg6_005c = "Operation already in progress (not reentrant)."  ' @0xaf6
                Case 1001 To 1199
                    If ((local_0070 - 1000)) = False Then GoTo @0xb64  ' 保留標籤：target_mid_stmt；@0xb4e
                    GoTo Label_0be8  ' 保留標籤：branch_semantics_unverified；@0xb60；Select dispatch 雙目標分支
                    Select Case (local_0070 - 1000)
                    Case 128
                        var_seg6_005c = "Can't access Diskette Drive."  ' @0xb74
                    Case Else
                        var_seg6_005c = ("ROM BIOS Error #" & (local_0070 - 1000))  ' @0xbac
                    End Select
                Case Else
                    Select Case (local_0070 - 1000)
                    Case Is > 1200
                    Case Else
                        var_seg6_005c = seg4_Proc1(local_005a)  ' @0xc06；間接呼叫 id2 模板命中 desc=0xf70
                    End Select
                End Select
            Else
                var_seg6_005c = "Disk copy was successful!"  ' @0xc26
                local_0068 = -1  ' @0xc4e
            End If
            local_005a = MhBreakProcess()  ' @0xc5a；間接呼叫 id2 模板命中 desc=0x6b0
            Call MhReleaseDiskMemory()  ' @0xc6c
            global_008e.method_vt30()  ' @0xc78；vtable offset 0x30 method，名稱未定
            If ((global_0074 = 0)) Then  ' @0xc80
                If (local_0068) Then  ' @0xc8e
                    If ((global_009a And Len(var_seg6_0084))) Then  ' @0xc9a
                        local_006a = MsgBox(var_seg6_005c, 64, "Diskers Message")  ' @0xcb2
                    Else
                        var_seg6_005c = (var_seg6_005c & "  Would you like to make another one just like it?  If so, insert another diskette and press the YES button.")  ' @0xce6
                        local_006a = MsgBox(var_seg6_005c, (32 + 4), "Diskers Message")  ' @0xd6a
                        If ((local_006a = 6)) Then  ' @0xd9a
                            GoTo Label_062e  ' 保留標籤：user_goto_or_exit_unknown；@0xdaa
                        End If
                    End If
                Else
                    MsgBox var_seg6_005c, 16, "Diskers Error Message"  ' @0xdc4
                End If
            Else
                MsgBox var_seg6_005c, 64, "Diskers Error Message"  ' @0xdf8
            End If
            GoTo Label_0e38  ' 保留標籤：user_goto_or_exit_unknown；@0xe26
            Label_0e2c:  ' 保留標籤（結構化證據不足）
            global_008a.method_vt30()  ' @0xe2c；vtable offset 0x30 method，名稱未定
            Label_0e38:  ' 保留標籤（結構化證據不足）
            var_seg6_0022.prop_08 = Me.prop_08  ' @0xe38
            global_002c = -1  ' @0xe48
            If (Len(var_seg6_0084)) Then  ' @0xe50
                global_009c = 0  ' @0xe5e
            End If
        Case Else
            If ((global_008a.method_vt30() = 2)) Then GoTo @0xe78 Else GoTo @0x1706
            global_002c = 0  ' @0xe80
            global_007e.ctl_1.prop_08 = 1435  ' @0xe88
            global_0074 = 0  ' @0xe9c
            global_00a0.method_15()  ' @0xea4；method_15 推定 Show（Tier B 名稱）
            Do While ((global_00a2 = 1))  ' @0xec6
                DoEvents  ' @0xed4
            Loop  ' @0xed8
            If ((global_00a2 = 2)) Then  ' @0xede
                var_seg6_0058 = LTrim$(global_00a0.ctl_5.prop_0b)  ' @0xeec
                global_00a0.method_vt30()  ' @0xf02；vtable offset 0x30 method，名稱未定
                Call Master_Proc10()  ' @0xf0a
                global_00a6.method_vt2c()  ' @0xf12
                ctl_1(1).prop_0a = -1  ' @0xf1a
                global_00a6.method_15()  ' @0xf32；method_15 推定 Show（Tier B 名稱）
                ctl_3((0)).prop_08 = -1  ' @0xf54
                global_00a6.method_4()  ' @0xf6c
                DoEvents  ' @0xf8a
                local_0052.field_046c = local_0054  ' @0xf8e
                local_0052.field_0434 = global_00a8  ' @0xf9c
                local_0052.field_043c = global_00aa  ' @0xfaa
                local_0052.field_044c = global_00a6.prop_02  ' @0xfb8
                local_0052.field_02e4 = global_00ac  ' @0xfcc
                local_005a = MhMuscleFormatVB(local_0052)  ' @0xfda；間接呼叫 id2 模板命中 desc=0xad8
                Call Master_Proc19()  ' @0xff0
                If (local_005a) Then  ' @0xff8
                    local_0070 = MhECode()  ' @0x1002；間接呼叫 id2 模板命中 desc=0x8a8
                    If (call:MhECode()) = False Then GoTo @0x102c  ' 保留標籤：target_mid_stmt；@0x1014；間接呼叫 id2 模板命中 desc=0x8a8
                    GoTo @0x144e  ' 保留標籤：branch_semantics_unverified；@0x1028；Select dispatch 雙目標分支
                    Select Case MhECode()
                    Case 8
                        var_seg6_005c = "Could not allocate buffer memory."  ' @0x103a
                    Case (-1)
                        var_seg6_005c = "Disk surface is bad."  ' @0x1080
                    Case (-2)
                        var_seg6_005c = "Directory area is bad."  ' @0x10ba
                    Case (-3)
                        var_seg6_005c = "File allocation table (FAT) area is bad."  ' @0x10f6
                    Case (-4)
                        var_seg6_005c = "Track 0 is bad."  ' @0x1144
                    Case (-5)
                        var_seg6_005c = "Attempted to format fixed disk."  ' @0x1178
                    Case (-6)
                        var_seg6_005c = "Disk invalid or not present."  ' @0x11bc
                    Case (-7)
                        var_seg6_005c = "Invalid Format Type for drive."  ' @0x11fe
                    Case (-31)
                        var_seg6_005c = "DPMI intermode calling error."  ' @0x1244
                    Case (-255)
                        var_seg6_005c = "User cancelled with Ctrl-C, or Ctrl-Break."  ' @0x1288
                    Case (-256)
                        var_seg6_005c = "No operation currently in progress. "  ' @0x12da
                    Case (-257)
                        var_seg6_005c = "Operation already in progress (not reentrant)."  ' @0x1326
                    Case 1001 To 1199
                        If ((local_0070 - 1000)) = False Then GoTo @0x1394  ' 保留標籤：target_mid_stmt；@0x137e
                        GoTo Label_1418  ' 保留標籤：branch_semantics_unverified；@0x1390；Select dispatch 雙目標分支
                        Select Case (local_0070 - 1000)
                        Case 128
                            var_seg6_005c = "Can't access Diskette Drive."  ' @0x13a4
                        Case Else
                            var_seg6_005c = ("ROM BIOS Error #" & (local_0070 - 1000))  ' @0x13dc
                        End Select
                    Case Else
                        Select Case (local_0070 - 1000)
                        Case Is > 1200
                        Case Else
                            var_seg6_005c = seg4_Proc1(local_005a)  ' @0x1436；間接呼叫 id2 模板命中 desc=0xf70
                        End Select
                    End Select
                ElseIf (global_00b0) Then  ' @0x1456
                    local_0052.field_046c = local_0054  ' @0x1462
                    local_0052.field_044c = 0  ' @0x1472
                    local_0052.field_0434 = Me.prop_02  ' @0x1480
                    local_0052.field_02e4 = (-1)  ' @0x1494
                    global_00a6.prop_0b = "Copy System Files"  ' @0x14a4
                    global_00a6.prop_0b.method_4()  ' @0x14d0
                    local_005e = MhAddSystemVB(local_0052)  ' @0x14f4；間接呼叫 id2 模板命中 desc=0xb10
                    var_seg6_005c = "Disk format was successful!"  ' @0x150c
                    local_0068 = -1  ' @0x1538
                Else
                    var_seg6_005c = "Disk format was successful!"  ' @0x1548
                    local_0068 = -1  ' @0x1574
                End If
                local_005a = MhBreakProcess()  ' @0x1584；間接呼叫 id2 模板命中 desc=0x6b0
                Call MhReleaseDiskMemory()  ' @0x1596
                Call MhMuscleSetup(local_0052)  ' @0x15a2
                global_00a6.method_vt30()  ' @0x15b2；vtable offset 0x30 method，名稱未定
                If ((global_0074 = 0)) Then  ' @0x15ba
                    If (local_0068) Then  ' @0x15c8
                        var_seg6_005c = (var_seg6_005c & "  Would you like to format another one?  If so, insert another diskette and press the YES button.")  ' @0x15d4
                        local_006a = MsgBox(var_seg6_005c, (32 + 4), "Diskers Message")  ' @0x164c
                        If ((local_006a = 6)) Then  ' @0x167c
                            var_seg6_0022.prop_08 = Me.prop_08  ' @0x168c
                            global_002c = -1  ' @0x169e
                            GoTo @0xe78  ' 保留標籤：target_mid_stmt；@0x16a8
                        End If
                    Else
                        MsgBox var_seg6_005c, 0, -1  ' @0x16bc
                    End If
                End If
            Else
                global_00a0.method_vt30()  ' @0x16d6；vtable offset 0x30 method，名稱未定
            End If
            var_seg6_0022.prop_08 = Me.prop_08  ' @0x16e2
            global_002c = -1  ' @0x16f2
            Call seg4_Proc23()  ' @0x16fa
            GoTo Label_1b1e  ' 保留標籤：branch_semantics_unverified；@0x1702；Select dispatch 雙目標分支
            Select Case seg4_Proc23()
            Case 3
                If (local_0054) = False Then GoTo @0x1720  ' 保留標籤：target_mid_stmt；@0x1712
                GoTo Label_1768  ' 保留標籤：branch_semantics_unverified；@0x171c；Select dispatch 雙目標分支
                Select Case local_0054
                Case 1
                    var_seg6_006c = "A:\"  ' @0x172c
                Case 2
                    var_seg6_006c = "B:\"  ' @0x174e
                End Select
                Label_1768:  ' 保留標籤（結構化證據不足）
                global_002c = 0  ' @0x1768
                global_007e.ctl_1.prop_08 = 1435  ' @0x1770
                global_0074 = 0  ' @0x1784
                Call Master_Proc10()  ' @0x178c
                global_00b6.method_15()  ' @0x1794；method_15 推定 Show（Tier B 名稱）
                Do While ((global_00b8 = 1))  ' @0x17b6
                    DoEvents  ' @0x17c4
                Loop  ' @0x17c8
                Call Master_Proc19()  ' @0x17ce
                If ((global_00b8 = 2)) Then  ' @0x17d6
                    local_005a = MhKillDirectory(var_seg6_006c)  ' @0x17e4；間接呼叫 id2 模板命中 desc=0x250
                    local_0066 = MhECode()  ' @0x1800；間接呼叫 id2 模板命中 desc=0x8a8
                    If (local_005a) Then  ' @0x1812
                        var_seg6_005c = seg4_Proc1(local_0066)  ' @0x181c；間接呼叫 id2 模板命中 desc=0xf70
                    Else
                        var_seg6_005c = "All files and directories on the diskette have been erased."  ' @0x1834
                        local_0068 = -1  ' @0x187e
                    End If
                    global_00b6.method_vt30()  ' @0x188a；vtable offset 0x30 method，名稱未定
                    MsgBox var_seg6_005c, 0, -1  ' @0x1892
                Else
                    global_00b6.method_vt30()  ' @0x18a4；vtable offset 0x30 method，名稱未定
                End If
                var_seg6_0022.prop_08 = Me.prop_08  ' @0x18b0
                global_002c = -1  ' @0x18c0
                Call seg4_Proc23()  ' @0x18c8
            Case 4
                Call MenuDisk_Click(0)  ' @0x18e0
            Case Else
                Select Case MenuDisk_Click(0)
                Case 5
                    global_002c = 0  ' @0x18fe
                    global_007e.ctl_1.prop_08 = 1435  ' @0x1906
                    global_0074 = 0  ' @0x191a
                    global_00be.method_15()  ' @0x1922；method_15 推定 Show（Tier B 名稱）
                    Do While ((global_00c0 = 1))  ' @0x1944
                        DoEvents  ' @0x1952
                    Loop  ' @0x1956
                    var_seg6_0022.prop_08 = Me.prop_08  ' @0x195c
                    global_002c = -1  ' @0x196c
                Case 6
                    global_002c = 0  ' @0x1984
                    global_007e.ctl_1.prop_08 = 1435  ' @0x198c
                    global_0074 = 0  ' @0x19a0
                    If ((var_seg6_0078((0)).prop_13 = -1)) Then  ' @0x19a8
                        var_seg6_006e = "A:"  ' @0x19c2
                        ctl_4((0)).prop_0c = "A:"  ' @0x19d4
                        ctl_3((0)).prop_0c = "A:"  ' @0x19f6
                    End If
                    If ((var_seg6_0078(1).prop_13 = -1)) Then  ' @0x1a1c
                        var_seg6_006e = "B:"  ' @0x1a36
                        ctl_4((0)).prop_0c = "B:"  ' @0x1a48
                        ctl_3((0)).prop_0c = "B:"  ' @0x1a6a
                    End If
                    DoEvents  ' @0x1a90
                    ctl_4((0)).prop_09 = -1  ' @0x1a94
                    ctl_3((0)).prop_09 = -1  ' @0x1aac
                    global_00c4.method_15()  ' @0x1ac4；method_15 推定 Show（Tier B 名稱）
                    Do While ((global_00c6 = 1))  ' @0x1ae6
                        DoEvents  ' @0x1af4
                    Loop  ' @0x1af8
                    var_seg6_0022.prop_08 = Me.prop_08  ' @0x1afe
                    global_002c = -1  ' @0x1b0e
                End Select
            End Select
        End Select
    End Select
    Label_1b1e:  ' 保留標籤（結構化證據不足）
    Call Master_Proc19()  ' @0x1b1e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1b26
    var_seg6_0058 = LTrim$(global_0082.ctl_2.prop_0b)  ' @0x1b34
    global_0082.method_vt30()  ' @0x1b4a；vtable offset 0x30 method，名稱未定
    If ((Len(var_seg6_0058) = (0))) Then  ' @0x1b52
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        global_008e.prop_00 = ("Image Name: " & var_seg6_0058)  ' @0x1b6a
        global_008e.ctl_11.prop_08 = -1  ' @0x1b92
        global_008e.method_15()  ' @0x1ba4；method_15 推定 Show（Tier B 名稱）
        global_008e.method_4()  ' @0x1bc6
        DoEvents  ' @0x1be4
        local_005a = MhSetImageFileNameM((((global_00ca.prop_02 + "\") + var_seg6_0058) + ".DK~"))  ' @0x1be8；間接呼叫 id2 模板命中 desc=0x838
        If (local_005a) Then  ' @0x1c36
            MsgBox "Invalid image filename.", 0, -1  ' @0x1c40
        Else
            local_0052.field_046c = 100  ' @0x1c72
            local_0052.field_0434 = local_0054  ' @0x1c80
            local_0052.field_043c = 0  ' @0x1c8e
            local_0052.field_044c = global_008e.prop_02  ' @0x1c9a
            local_0052.field_02e4 = 0  ' @0x1cae
            local_0068 = 0  ' @0x1cba
            local_005a = MhDiskCopyVB(local_0052)  ' @0x1cc2；間接呼叫 id2 模板命中 desc=0x870
            local_0066 = MhECode()  ' @0x1cd8；間接呼叫 id2 模板命中 desc=0x8a8
            If (local_005a) Then  ' @0x1cea
                var_seg6_005c = seg4_Proc1(local_0066)  ' @0x1cf4；間接呼叫 id2 模板命中 desc=0xf70
            Else
                var_seg6_005c = "Disk copy was successful!  Please remove the completed diskette."  ' @0x1d0c
                local_0068 = -1  ' @0x1d5c
            End If
            global_008e.method_vt30()  ' @0x1d68；vtable offset 0x30 method，名稱未定
            If ((global_0074 = 0)) Then  ' @0x1d70
                If (local_005a) Then  ' @0x1d7e
                    MsgBox var_seg6_005c, 0, -1  ' @0x1d88
                    local_0056 = (-1)  ' @0x1d94
                    local_005e = MhKillFiles(local_0056, (((global_00ca.prop_02 + "\") + var_seg6_0058) + ".DK~"))  ' @0x1d9e；間接呼叫 id2 模板命中 desc=0xd08
                    If (local_005e) Then  ' @0x1df6
                        MsgBox (("Error" & Str$(MhECode())) & " occurred while deleting incomplete disk image."), 0, -1  ' @0x1e00；間接呼叫 id2 模板命中 desc=0x8a8；Str$（dispatch id45）
                    End If
                End If
            Else
                MsgBox var_seg6_005c, 0, -1  ' @0x1e6e
            End If
            MenuDisk_Click(0)  ' @0x1e7e；錯誤處理鏈 pop（編譯器生成清理）
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Master_Proc3(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；部分型別未分類，Variant 推定明標）；合併證據型別推定（tile/partial slot/呼叫端標記/事件形狀逐位置合併，衝突不採，推定明標，不計證實）
    local_00d0 = 4  ' @0x1e8a
    local_00d2 = 6  ' @0x1e92
    var_seg6_00d4 = "Are you sure you wish to erase all files "  ' @0x1e9a
    var_seg6_00d4 = (((var_seg6_00d4 & "and directories on drive ") & UCase$(Mid$(var_seg6_00ce, 1, 1))) & "?")  ' @0x1ed2
    local_00d6 = MsgBox(var_seg6_00d4, local_00d0, "Diskers")  ' @0x1f1e
    If ((local_00d6 <> local_00d2)) Then  ' @0x1f40
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_00d8 = MhKillDirectory(var_seg6_00ce)  ' @0x1f54；間接呼叫 id2 模板命中 desc=0x250
        If (local_00d8) Then  ' @0x1f70
            MsgBox "Unable to erase all files.", 0, -1  ' @0x1f7a
        Else
            MsgBox "All files have been deleted.", 0, -1  ' @0x1fac
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Exit_Sign_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg5_Proc1(var_seg6_0022, var_seg6_00e4, 3, -1)  ' @0x1fe6
End Sub

Sub Exit_Sign_MouseUp(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 6）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg5_Proc1(var_seg6_0022, var_seg6_00e4, 3, 0)  ' @0x2012
    Me.method_vt30()  ' @0x2036；vtable offset 0x30 method，名稱未定
End Sub

Sub HiddonLabel_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg6_00f4 = "MDIForm1:HiddonLabel_Change"  ' @0x2044
    On Error GoTo @0x2126  ' @0x206e
    If ((var_seg6_001c = -1)) Then  ' @0x2074
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg6_001c = -1  ' @0x208c
        var_seg6_00f0 = RTrim$(var_seg6_00fa.prop_00)  ' @0x2094
        If ((var_seg6_00f0 = "")) Then  ' @0x20a6
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            Select Case var_seg6_00f0  ' @0x20c6；DUP_SELECT Select Case 頭（第二十二輪 D）
            GoTo Label_211a  ' 保留標籤：branch_semantics_unverified；@0x20d0；Select dispatch 雙目標分支
            Select Case var_seg6_00f0
            Case "Button1"
                var_seg6_00fa.prop_00 = ""  ' @0x20ee
                Call Command1_Click(1)  ' @0x2104
            End Select
            Label_211a:  ' 保留標籤（結構化證據不足）
            var_seg6_001c = 0  ' @0x211a
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2122
            var_seg6_00f6 = (((((var_seg6_00fe & Err) & var_seg6_0100) & """") & Error$(Err)) & """")  ' @0x212e
            Call seg4_Proc10(var_seg6_00f6, (var_seg6_00f4 & var_seg6_00f0))  ' @0x216e
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Image1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg4_Proc13()  ' @0x219a
    Call Master_Proc1()  ' @0x21a2
End Sub

Sub Image2_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call Master_Proc0()  ' @0x21b2
End Sub

Sub Image2_MouseUp(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 6）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call seg5_Proc1(var_seg6_0022, var_seg6_0028, 1, 0)  ' @0x21c2
End Sub

Sub Master_Proc10()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg6_011a((0)).prop_05 = (0)  ' @0x21ee
    var_seg6_011a(1).prop_05 = (0)  ' @0x2202
    var_seg6_011a(2).prop_05 = (0)  ' @0x2216
End Sub

Sub Matte_Paint()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（PictureBox（推定），index 16）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call seg5_Proc1(var_seg6_0022, var_seg6_0028, 1, 0)  ' @0x2232
    Call seg5_Proc1(var_seg6_0022, var_seg6_0120, 2, 0)  ' @0x2256
    Call seg5_Proc1(var_seg6_0022, var_seg6_00e4, 3, 0)  ' @0x227a
End Sub

Sub Master_Proc12()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg6_0078((0)).prop_13 = -1  ' @0x22a6
    global_002c = -1  ' @0x22ba
    var_seg6_0022.prop_08 = Me.prop_08  ' @0x22c2
    Me.prop_05 = ((global_012a.prop_02 - Me.prop_07) / 2)  ' @0x22d2
    Me.prop_06 = ((global_012a.prop_03 - Me.prop_08) / 2)  ' @0x22f2
    If ((global_0032 = -1)) Then  ' @0x2312
        var_seg6_011a(2).prop_02 = (0)  ' @0x2320
    Else
        local_0124 = (Val(var_seg6_012c) + 30)  ' @0x233a
        local_0126 = (var_seg6_0124 - Int(date_now_id61()))  ' @0x2350
        If ((var_seg6_0126 < 0)) Then  ' @0x2364
            local_0126 = (var_seg6_0126 * (-1))  ' @0x2374
            ctl_10(2).prop_03 = (("Unregistered Version: License in Violation by " & Format$(var_seg6_0126, "0")) & " days")  ' @0x2386
        Else
            ctl_10(2).prop_03 = ("Unregistered Version: Days Remaining " & Format$(var_seg6_0126, "0"))  ' @0x23fe
        End If
    End If
    var_seg6_0084 = LTrim$(Command$)  ' @0x245e
    If (Len(var_seg6_0084)) Then  ' @0x2468
        Select Case LCase$(Mid$(var_seg6_0084, 1, 3))  ' @0x2476；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x248c；Select dispatch 雙目標分支
        If ((LCase$(Mid$(var_seg6_0084, 1, 3)) = "/r ")) Then GoTo @0x24a4 Else GoTo @0x24ba
        var_seg6_0084 = Mid$(var_seg6_0084, 4)  ' @0x24a6
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x24b6
        MsgBox "Unrecognized command line entry... ignored.", 0, -1  ' @0x24be
        var_seg6_0084 = ""  ' @0x24fa
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Master_Proc13()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    On Error GoTo @0x25a6  ' @0x251e
    If ((var_seg6_0130 = 2)) Then  ' @0x2524
        var_seg6_0130 = (0)  ' @0x2534
    End If
    Me.prop_08 = 6615  ' @0x2542
    Me.prop_07 = 7830  ' @0x2550
    If (global_002c) = False Then GoTo @0x256c  ' 保留標籤：target_mid_stmt；@0x255e
    GoTo @0x25a6  ' 保留標籤：target_mid_stmt；@0x2568；Select dispatch 雙目標分支
    If ((global_002c = -1)) Then GoTo @0x2576 Else GoTo @0x258c
    var_seg6_0022.prop_08 = Me.prop_08  ' @0x2578
    GoTo @0x25a6  ' 保留標籤：target_mid_stmt；@0x2588
    var_seg6_0022.prop_08 = 1435  ' @0x2590
    GoTo @0x25a6  ' 保留標籤：target_mid_stmt；@0x25a0
    Resume Next  ' @0x25ae
End Sub

Sub Master_Proc14(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7（kind/回傳/參數數證實；參數型別/ByVal-ByRef 未解，Variant 推定）；w7 為引數框 word 數，參數數未證實（推定）
    On Error GoTo @0x27ca  ' @0x25ba
    local_013a = WinHelp(Me.prop_02, var_seg6_0136, var_seg6_013c, var_seg6_0136)  ' @0x25c0；間接呼叫 id2 模板命中 desc=0xa68
    If ((global_0032 = 0)) Then  ' @0x25f2
        var_seg6_0138 = ("Thank you for evaluating Diskers." & var_seg6_0030)  ' @0x2600
        var_seg6_0138 = ((var_seg6_0138 & "If you like this program, please register so that Fineware Systems can write others like it.") & var_seg6_0030)  ' @0x2636
        var_seg6_0138 = ((var_seg6_0138 & "I also encourage you to read about Fineware's internationally known flagship product Space Hound.  See the information about Space Hound in Diskers' Help File.") & var_seg6_0030)  ' @0x26ae
        var_seg6_0138 = (var_seg6_0138 & "Have a nice day!")  ' @0x2768
        MsgBox var_seg6_0138, 64, "Diskers Message"  ' @0x278e
    End If
    Call seg4_Proc13()  ' @0x27b6
    Set var_seg6_007e = Nothing  ' @0x27be
    Resume Next  ' @0x27d2
End Sub

Sub MenuDisk_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg6_0144 = "MenuDisk_Click"  ' @0x27de
    On Error GoTo @0x2a62  ' @0x27fc
    If (local_0140) = False Then GoTo @0x2810  ' 保留標籤：target_mid_stmt；@0x2802
    GoTo Label_2a5e  ' 保留標籤：branch_semantics_unverified；@0x280c；Select dispatch 雙目標分支
    Select Case local_0140
    Case 0
        global_002c = 0  ' @0x281c
        var_seg6_0022.prop_08 = 1435  ' @0x2824
        global_014a.method_vt2c()  ' @0x2834
        DoEvents  ' @0x283c
        If ((var_seg6_0078((0)).prop_13 = -1)) Then  ' @0x2840
            var_seg6_0146 = "A:"  ' @0x285a
            global_014a.ctl_9.prop_0c = "A:"  ' @0x286c
            global_014a.ctl_8.prop_0c = "A:"  ' @0x2888
        End If
        If ((var_seg6_0078(1).prop_13 = -1)) Then  ' @0x28a8
            var_seg6_0146 = "B:"  ' @0x28c2
            global_014a.ctl_9.prop_0c = "B:"  ' @0x28d4
            global_014a.ctl_8.prop_0c = "B:"  ' @0x28f0
        End If
        DoEvents  ' @0x2910
        global_014a.ctl_9.prop_09 = -1  ' @0x2914
        global_014a.ctl_8.prop_09 = -1  ' @0x2926
        global_014a.method_15()  ' @0x2938；method_15 推定 Show（Tier B 名稱）
        Do While ((global_014c = 1))  ' @0x295a
            DoEvents  ' @0x2968
        Loop  ' @0x296c
        var_seg6_0022.prop_08 = Me.prop_08  ' @0x2972
        global_002c = -1  ' @0x2982
    Case 2
        Call Command1_Click(5)  ' @0x299a
    Case Else
        Select Case Command1_Click(5)
        Case 3
            Call Command1_Click(6)  ' @0x29b8
        Case Else
            Select Case Command1_Click(6)
            Case 5
                Call Command1_Click(0)  ' @0x29d6
            Case Else
                Select Case Command1_Click(0)
                Case 6
                    Call Command1_Click(1)  ' @0x29f4
                Case Else
                    Select Case Command1_Click(1)
                    Case 8
                        Call Command1_Click(2)  ' @0x2a12
                    Case Else
                        Select Case Command1_Click(2)
                        Case 9
                            Call Command1_Click(3)  ' @0x2a30
                        Case Else
                            Select Case Command1_Click(3)
                            Case 11
                                Me.method_vt30()  ' @0x2a50；vtable offset 0x30 method，名稱未定
                            End Select
                        End Select
                    End Select
                End Select
            End Select
        End Select
    End Select
    Label_2a5e:  ' 保留標籤（結構化證據不足）
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2a5e
    If (Err) = False Then GoTo @0x2a76  ' 保留標籤：target_mid_stmt；@0x2a6a
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2a72；Select dispatch 雙目標分支
    Select Case Err
    Case 68
        var_seg6_0142 = (("The device specified, Drive " & var_seg6_0146) & " Appears to be unavailable.")  ' @0x2a84
        MsgBox var_seg6_0142, 0, -1  ' @0x2adc
        var_seg6_0022.prop_08 = Me.prop_08  ' @0x2ae8
        global_002c = -1  ' @0x2af8
        Call seg4_Proc23()  ' @0x2b00
    Case Else
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2b0e
        var_seg6_0142 = (((((var_seg6_00fe & Err) & var_seg6_0100) & """") & Error$(Err)) & """")  ' @0x2b16
        Call seg4_Proc10(var_seg6_0142, var_seg6_0144)  ' @0x2b56
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Master_Proc16(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    var_seg6_0152 = "MenuHelp_Click"  ' @0x2b7a
    On Error GoTo @0x2cf0  ' @0x2b98
    global_012a.prop_08 = 11  ' @0x2b9e
    If ((Not seg4_Proc8())) = False Then GoTo Label_2bfa  ' 保留標籤：crossing_then_to_else；@0x2bae；間接呼叫 id2 模板命中 desc=0x1168
    If (((local_014e > 0) And (local_014e < 3))) = False Then GoTo Label_2bfa  ' 保留標籤：external_entry_into_body；@0x2bbe
    Call seg4_Proc20()  ' @0x2bd6
    global_012a.prop_08 = (0)  ' @0x2bde
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2bec
    Label_2bfa:  ' 保留標籤（結構化證據不足）
    If (local_014e) = False Then GoTo @0x2c08  ' 保留標籤：target_mid_stmt；@0x2bfa
    GoTo Label_2cde  ' 保留標籤：branch_semantics_unverified；@0x2c04；Select dispatch 雙目標分支
    Select Case local_014e
    Case 0
        local_0150 = WinHelp(Me.prop_02, global_015c, var_seg6_015e, 10)  ' @0x2c14；間接呼叫 id2 模板命中 desc=0xa68
    Case 1
        local_0150 = WinHelp(Me.prop_02, global_015c, var_seg6_0160, 0)  ' @0x2c52；間接呼叫 id2 模板命中 desc=0xa68
    Case 2
        local_0150 = WinHelp(Me.prop_02, var_seg6_0154, var_seg6_0162, 0)  ' @0x2c90；間接呼叫 id2 模板命中 desc=0xa68
    Case 4
        Call Master_Proc0()  ' @0x2cce
    End Select
    Label_2cde:  ' 保留標籤（結構化證據不足）
    global_012a.prop_08 = (0)  ' @0x2cde
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2cec
    var_seg6_0156 = (((((var_seg6_00fe & Err) & var_seg6_0100) & """") & Error$(Err)) & """")  ' @0x2cf8
    Call seg4_Proc10(var_seg6_0156, var_seg6_0152)  ' @0x2d38
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Master_Proc17(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x2e2e  ' @0x2d54
    var_seg6_0168 = "UnReg_Button_Click"  ' @0x2d5a
    If (seg4_Proc8()) Then  ' @0x2d7c；間接呼叫 id2 模板命中 desc=0x1168
        If (local_0164) = False Then GoTo @0x2d98  ' 保留標籤：target_mid_stmt；@0x2d8a
        GoTo @0x2e16  ' 保留標籤：branch_semantics_unverified；@0x2d94；Select dispatch 雙目標分支
        Select Case local_0164
        Case 0
            local_0166 = WinHelp(Me.prop_02, global_015c, var_seg6_015e, 60)  ' @0x2da4；間接呼叫 id2 模板命中 desc=0xa68
        Case 2
            local_0166 = WinHelp(Me.prop_02, global_015c, var_seg6_015e, 70)  ' @0x2de2；間接呼叫 id2 模板命中 desc=0xa68
        End Select
    Else
        Call seg4_Proc20()  ' @0x2e1e
    End If
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2e2a
    var_seg6_016a = (((((var_seg6_00fe & Err) & var_seg6_0100) & """") & Error$(Err)) & """")  ' @0x2e36
    Call seg4_Proc10(var_seg6_016a, var_seg6_0168)  ' @0x2e76
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Timerx_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (var_seg6_001a) = False Then GoTo @0x2ea0  ' 保留標籤：target_mid_stmt；@0x2e92
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2e9c；Select dispatch 雙目標分支
    Select Case var_seg6_001a
    Case 0
        var_seg6_0044((0)).prop_03 = var_seg6_0044(4).prop_28  ' @0x2eac
        var_seg6_016c = 0  ' @0x2eca
        var_seg6_016e = 0  ' @0x2ed2
        var_seg6_0170 = 0  ' @0x2eda
        var_seg6_0172 = 0  ' @0x2ee2
        var_seg6_0174 = 0  ' @0x2eea
        var_seg6_001a = 1  ' @0x2ef2
    Case 1
        var_seg6_0044((0)).prop_03 = var_seg6_0044(6).prop_28  ' @0x2f0a
        var_seg6_004a.prop_02 = (0)  ' @0x2f28
        var_seg6_016c = 0  ' @0x2f36
        var_seg6_016e = 0  ' @0x2f3e
        var_seg6_004a.prop_03 = 1000  ' @0x2f46
        var_seg6_001a = 2  ' @0x2f56
        var_seg6_004a.prop_02 = -1  ' @0x2f5e
    Case 2
        var_seg6_004a.prop_03 = 150  ' @0x2f7c
        If ((var_seg6_016c > 8)) Then  ' @0x2f8c
            var_seg6_004a.prop_02 = (0)  ' @0x2f9a
            var_seg6_0044((0)).prop_03 = var_seg6_0044(6).prop_28  ' @0x2fa8
            var_seg6_001a = 3  ' @0x2fc6
            var_seg6_004a.prop_03 = 1000  ' @0x2fce
            var_seg6_004a.prop_02 = -1  ' @0x2fde
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2fec
        End If
        If ((var_seg6_016e = 0)) Then  ' @0x2ff6
            var_seg6_0044((0)).prop_03 = var_seg6_0044(2).prop_28  ' @0x3004
            var_seg6_016e = 1  ' @0x3022
            var_seg6_016c = (var_seg6_016c + 1)  ' @0x302a
        Else
            var_seg6_0044((0)).prop_03 = var_seg6_0044(3).prop_28  ' @0x303e
            var_seg6_016e = 0  ' @0x305c
            var_seg6_016c = (var_seg6_016c + 1)  ' @0x3064
        End If
    Case 3
        var_seg6_004a.prop_02 = (0)  ' @0x3086
        var_seg6_001a = 4  ' @0x3094
        var_seg6_004a.prop_03 = 300  ' @0x309c
        var_seg6_0170 = Me.prop_17  ' @0x30ac
        var_seg6_0044(8).prop_05 = ((0) - var_seg6_0044(8).prop_07)  ' @0x30ba
        var_seg6_004a.prop_02 = -1  ' @0x30de
    Case 4
        For local_0176 = 0 To (var_seg6_0170 / 2#) Step 6  ' @0x30fc
            var_seg6_0044(8).method_21(local_0176)  ' @0x311a；method_21 推定 Move（Tier B 名稱）
        Next local_0176  ' @0x314a
        var_seg6_0044((0)).prop_03 = var_seg6_0044(1).prop_28  ' @0x3156
        var_seg6_001a = 5  ' @0x3174
    Case Else
        Select Case var_seg6_0044(8).method_21(local_0176)
        Case 5
            For local_0176 = (var_seg6_0170 / 2#) To ((var_seg6_0170 / 2#) + (var_seg6_0170 / 4#)) Step 6  ' @0x318c
                var_seg6_0044(8).method_21(local_0176)  ' @0x31c6；method_21 推定 Move（Tier B 名稱）
            Next local_0176  ' @0x31f6
            var_seg6_0044((0)).prop_03 = var_seg6_0044(11).prop_28  ' @0x3202
            var_seg6_001a = 6  ' @0x3222
        Case 6
            var_seg6_001a = 7  ' @0x323a
            var_seg6_0044((0)).method_21((var_seg6_0044((0)).prop_05 + var_seg6_0044((0)).prop_07), var_seg6_0044(8).prop_06)  ' @0x3242；method_21 推定 Move（Tier B 名稱）
            var_seg6_0044((0)).prop_03 = var_seg6_0044(5).prop_28  ' @0x329e
            var_seg6_0172 = var_seg6_0044((0)).prop_05  ' @0x32bc
        Case Else
            Select Case var_seg6_0044((0)).method_21((var_seg6_0044((0)).prop_05 + var_seg6_0044((0)).prop_07), var_seg6_0044(8).prop_06)
            Case 7
                For local_0176 = ((var_seg6_0170 / 2#) + (var_seg6_0170 / 4#)) To (var_seg6_0170 + (var_seg6_0044(8).prop_07 * 5)) Step 9  ' @0x32e2
                    var_seg6_0044(8).method_21(local_0176)  ' @0x332e；method_21 推定 Move（Tier B 名稱）
                    var_seg6_0172 = (var_seg6_0172 + 9)  ' @0x335e
                    var_seg6_0044((0)).method_21(var_seg6_0172)  ' @0x336c；method_21 推定 Move（Tier B 名稱）
                    var_seg6_0174 = (var_seg6_0174 + 1)  ' @0x339c
                    If ((var_seg6_0174 Mod 2)) = False Then GoTo @0x33be  ' 保留標籤：target_mid_stmt；@0x33aa
                    GoTo Label_341c  ' 保留標籤：branch_semantics_unverified；@0x33ba；Select dispatch 雙目標分支
                    Select Case (var_seg6_0174 Mod 2)
                    Case 0
                        var_seg6_0044((0)).prop_03 = var_seg6_0044(5).prop_28  ' @0x33cc
                    Case Else
                        var_seg6_0044((0)).prop_03 = var_seg6_0044(9).prop_28  ' @0x33f6
                    End Select
                Next local_0176  ' @0x341c
                var_seg6_004a.prop_02 = (0)  ' @0x3428
                var_seg6_0044((0)).prop_06 = 4680  ' @0x3436
            End Select
        End Select
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Master_Proc19()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg6_011a((0)).prop_05 = -1  ' @0x345c
    var_seg6_011a(1).prop_05 = -1  ' @0x3470
    var_seg6_011a(2).prop_05 = -1  ' @0x3484
End Sub

