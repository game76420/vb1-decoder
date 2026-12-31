VERSION 2.00
Begin Form Copy
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Copy Files to Diskette"
   ClientHeight    =   4080
   ClientLeft      =   2265
   ClientTop       =   2730
   ClientWidth     =   7290
   Height          =   4080
   Icon            =   Copy.FRX:0000
   Left            =   2265
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2730
   Width           =   7290
   Begin CheckBox Check1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Copy Directory Name to Diskette"
      Height          =   285
      Index           =   1
      Left            =   90
      TabIndex        =   5
      Top             =   2580
      Width           =   3165
   End
   Begin CheckBox Check1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Compress Files"
      Height          =   285
      Index           =   0
      Left            =   90
      TabIndex        =   6
      Top             =   2850
      Width           =   1905
   End
   Begin CommandButton Command1
      Caption         =   "&Copy Highlighted Files"
      Height          =   375
      Index           =   1
      Left            =   90
      TabIndex        =   1
      Top             =   3210
      Width           =   1995
   End
   Begin DriveListBox Drive1
      Height          =   315
      Left            =   90
      TabIndex        =   2
      Top             =   330
      Width           =   2535
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "File Version Info"
      Height          =   915
      Index           =   1
      Left            =   2160
      TabIndex        =   17
      Top             =   3120
      Width           =   5055
      Begin Label Label4
         BackStyle       =   0
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         ForeColor       =   &H00400000&
         Height          =   645
         Left            =   90
         TabIndex        =   18
         Top             =   180
         Width           =   4875
      End
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "File Attributes"
      Height          =   2535
      Index           =   0
      Left            =   5400
      TabIndex        =   16
      Top             =   60
      Width           =   1725
      Begin Label Label2
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BackStyle       =   0
         Caption         =   "Date Stamp"
         ForeColor       =   &H00400000&
         Height          =   285
         Index           =   0
         Left            =   90
         TabIndex        =   7
         Top             =   270
         Width           =   1455
      End
      Begin Label Label3
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BackStyle       =   0
         BorderStyle     =   1
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         ForeColor       =   &H00000000&
         Height          =   285
         Index           =   0
         Left            =   90
         TabIndex        =   8
         Top             =   450
         Width           =   1455
      End
      Begin Label Label3
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BackStyle       =   0
         BorderStyle     =   1
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         ForeColor       =   &H00000000&
         Height          =   285
         Index           =   1
         Left            =   90
         TabIndex        =   9
         Top             =   990
         Width           =   1455
      End
      Begin Label Label2
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BackStyle       =   0
         Caption         =   "Time Stamp"
         ForeColor       =   &H00400000&
         Height          =   285
         Index           =   1
         Left            =   90
         TabIndex        =   10
         Top             =   810
         Width           =   1455
      End
      Begin Label Label3
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BackStyle       =   0
         BorderStyle     =   1
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         ForeColor       =   &H00000000&
         Height          =   285
         Index           =   2
         Left            =   90
         TabIndex        =   11
         Top             =   1530
         Width           =   1455
      End
      Begin Label Label2
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BackStyle       =   0
         Caption         =   "File Size"
         ForeColor       =   &H00400000&
         Height          =   285
         Index           =   2
         Left            =   90
         TabIndex        =   12
         Top             =   1350
         Width           =   1455
      End
      Begin Label Label3
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BackStyle       =   0
         BorderStyle     =   1
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         ForeColor       =   &H00000000&
         Height          =   285
         Index           =   3
         Left            =   90
         TabIndex        =   13
         Top             =   2070
         Width           =   1455
      End
      Begin Label Label2
         Alignment       =   2
         BackColor       =   &H00C0C0C0&
         BackStyle       =   0
         Caption         =   "Attributes"
         ForeColor       =   &H00400000&
         Height          =   285
         Index           =   3
         Left            =   90
         TabIndex        =   14
         Top             =   1890
         Width           =   1455
      End
   End
   Begin CommandButton Command1
      Caption         =   "&Cancel"
      Height          =   375
      Index           =   0
      Left            =   810
      TabIndex        =   0
      Top             =   3660
      Width           =   1275
   End
   Begin FileListBox File1
      Height          =   2370
      Left            =   2880   ' [inferred: geometry from scan, prop slot absent]
      Top             =   60
      Width           =   2175
   End
   Begin DirListBox Dir1
      Height          =   1830
      Left            =   90
      TabIndex        =   3
      Top             =   690
      Width           =   2535
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Label1"
      ForeColor       =   &H00FF0000&
      Height          =   285
      Index           =   1
      Left            =   2340
      TabIndex        =   20
      Top             =   3660
      Width           =   4875
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Label1"
      ForeColor       =   &H00FF0000&
      Height          =   285
      Index           =   0
      Left            =   2340
      TabIndex        =   19
      Top             =   3390
      Width           =   4935
   End
   Begin Label Label2
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      BackStyle       =   0
      Caption         =   "Disk Volume"
      ForeColor       =   &H00400000&
      Height          =   285
      Index           =   4
      Left            =   450
      TabIndex        =   15
      Top             =   60
      Width           =   1635
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Copy] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Copy] [event-tail] ff23 000000000000000000000000b122000021230000000079220000000000000000000000000000000000000000e922 (raw, not a design property)
' [Copy] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Check1] [event-tail] ff0  (raw, not a design property)
' [Check1] [event-tail] ff0  (raw, not a design property)
' [Command1] [event-tail] ff11 f1200000000000000000000000000000000000000000 (raw, not a design property)
' [Drive1] [event-tail] ff8 d1210000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff12 000059230000000000000000000000000000000000000000 (raw, not a design property)
' [Label3] [event-tail] ff12 000059230000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff12 000059230000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff12 000059230000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Command1] [event-tail] ff11 f1200000000000000000000000000000000000000000 (raw, not a design property)
' [Dir1] [event-tail] ff12 612100000000000000000000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg11_0030 = (var_seg11_002c.prop_0c + "\")  ' @0x2
    var_seg11_0032 = var_seg11_0030  ' @0x20
    local_0034 = InStr(var_seg11_0030, "\\")  ' @0x2a
    If (local_0034) Then  ' @0x48
        var_seg11_0030 = (Mid$(var_seg11_0030, 1, local_0034) & Mid$(var_seg11_0030, (local_0034 + 2)))  ' @0x52
        var_seg11_0032 = var_seg11_002c.prop_0c  ' @0x7a
    End If
    var_seg11_0030 = (var_seg11_0032 & LTrim$(var_seg11_002c.prop_16(var_seg11_002c.prop_15)))  ' @0x8e
    If (global_0036) = False Then GoTo @0xbe  ' 保留標籤：target_mid_stmt；@0xb0
    GoTo Label_0106  ' 保留標籤：branch_semantics_unverified；@0xba；Select dispatch 雙目標分支
    Select Case global_0036
    Case 1
        var_seg11_0038 = "A:\"  ' @0xca
    Case 2
        var_seg11_0038 = "B:\"  ' @0xec
    End Select
    Label_0106:  ' 保留標籤（結構化證據不足）
    If (local_001a) = False Then GoTo @0x114  ' 保留標籤：target_mid_stmt；@0x106
    GoTo Label_08f0  ' 保留標籤：branch_semantics_unverified；@0x110；Select dispatch 雙目標分支
    Select Case local_001a
    Case 0
        If ((var_seg11_003c(1).prop_0a = (0))) Then  ' @0x120
            local_0028 = MsgBox("Cancel Copy Operation?", ((32 + 4) + 256), "Diskers")  ' @0x13a
            If ((local_0028 = 6)) Then  ' @0x182
                Me.method_vt30()  ' @0x190；vtable offset 0x30 method，名稱未定
            End If
        End If
    Case Else
        Select Case Me.method_vt30()
        Case 1
            var_seg11_0042(1).prop_08 = (0)  ' @0x1ae
            var_seg11_0048((0)).prop_00 = ""  ' @0x1c2
            var_seg11_0048(1).prop_00 = ""  ' @0x1de
            var_seg11_003c(1).prop_0a = (0)  ' @0x1fa
            var_seg11_0048((0)).method_4()  ' @0x20e
            var_seg11_0048(1).method_4()  ' @0x232
            If ((var_seg11_004e(1).prop_13 = 1)) Then  ' @0x256
                var_seg11_0020 = (var_seg11_0038 & LTrim$(Mid$(var_seg11_0054.prop_0c, 4)))  ' @0x270
                var_seg11_0058 = (var_seg11_0020 & "\")  ' @0x28e
                local_0022 = 0  ' @0x2a4
                local_005a = 4  ' @0x2ac
                For local_001c = 4 To Len(var_seg11_0058)  ' @0x2b4
                    If ((Mid$(var_seg11_0058, local_001c, 1) = "\")) Then  ' @0x2cc
                        var_seg11_005c = Mid$(var_seg11_0058, 1, (local_001c - 1))  ' @0x2f0
                        local_0060 = MhMakeDir(var_seg11_005c)  ' @0x30c；間接呼叫 id2 模板命中 desc=0x8e0
                        If (local_0060) Then  ' @0x32a
                            local_0064 = MhECode()  ' @0x336；間接呼叫 id2 模板命中 desc=0x8a8
                            var_seg11_0068 = seg4_Proc1(local_0064)  ' @0x34a；間接呼叫 id2 模板命中 desc=0xf70
                            If ((Mid$(var_seg11_0068, 1, 13) = "Access denied")) Then  ' @0x35e
                                DoEvents  ' @0x38e
                            Else
                                MsgBox var_seg11_0068, 0, -1  ' @0x39c
                                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x3aa
                            End If
                        End If
                    End If
                Next local_001c  ' @0x3c0
            End If
            For local_001c = 0 To (var_seg11_002c.prop_14 - 1)  ' @0x3d0
                If (var_seg11_002c.prop_25(local_001c)) Then  ' @0x3ee
                    var_seg11_0048((0)).prop_00 = (("Copy of: " & LTrim$(var_seg11_002c.prop_16(local_001c))) & " in Progress")  ' @0x404
                    var_seg11_0048((0)).method_4()  ' @0x456
                    var_seg11_006a = (var_seg11_0032 & LTrim$(var_seg11_002c.prop_16(local_001c)))  ' @0x47a
                    If ((var_seg11_004e(1).prop_13 = 1)) Then  ' @0x49a
                        var_seg11_001e = (((var_seg11_0038 & LTrim$(Mid$(var_seg11_0054.prop_0c, 4))) & "\") & LTrim$(var_seg11_002c.prop_16(local_001c)))  ' @0x4b6
                        var_seg11_006c = (var_seg11_0038 & LTrim$(Mid$(var_seg11_0054.prop_0c, 4)))  ' @0x4f8
                    Else
                        var_seg11_001e = (var_seg11_0038 & LTrim$(var_seg11_002c.prop_16(local_001c)))  ' @0x51e
                        var_seg11_006c = var_seg11_0038  ' @0x540
                    End If
                    If (MhFileExists(var_seg11_001e)) Then  ' @0x54e；間接呼叫 id2 模板命中 desc=0x2c0
                        local_0072 = MsgBox("Overwrite existing file?", local_0070, -1)  ' @0x56c
                        If ((local_0072 <> local_0076)) Then  ' @0x5a2
                            GoTo Label_end  ' 保留標籤：branch_semantics_unverified
                        End If
                    End If
                    Select Case var_seg11_004e((0)).prop_13  ' @0x5bc；DUP_SELECT Select Case 頭（第二十二輪 D）
                    GoTo Label_08dc  ' 保留標籤：branch_semantics_unverified；@0x5d2；Select dispatch 雙目標分支
                    If ((var_seg11_004e((0)).prop_13 = 1)) Then GoTo @0x5e2 Else GoTo @0x744
                    var_seg11_0078 = ((("compress -r " & var_seg11_006a) & " ") & var_seg11_006c)  ' @0x5e6
                    local_007a = Shell(var_seg11_0078, 6)  ' @0x61c
                    While ((GetModuleUsage(local_007a) > 0))  ' @0x62e；間接呼叫 id2 模板命中 desc=0xec8
                        local_007e = Timer()  ' @0x64a
                    Wend  ' @0x654
                    local_0060 = MhDiskInfo(global_0036, local_0026)  ' @0x65c；間接呼叫 id2 模板命中 desc=0xc8
                    var_seg11_0068 = "Remaining Free space on Diskette is "  ' @0x678
                    var_seg11_0048(1).prop_00 = ((var_seg11_0068 & Format$(local_0026.field_00d2, "#,##0")) & " bytes")  ' @0x6ae
                    var_seg11_0048(1).method_4()  ' @0x6f4
                    var_seg11_0042((0)).method_19()  ' @0x71a
                    GoTo Label_08dc  ' 保留標籤：branch_semantics_unverified；@0x740
                    local_0060 = MhCopyFile(var_seg11_006a, var_seg11_001e)  ' @0x74a；間接呼叫 id2 模板命中 desc=0x288
                    If (local_0060) Then  ' @0x772
                        If (local_0060) = False Then GoTo @0x78e  ' 保留標籤：target_mid_stmt；@0x77e
                        GoTo Label_089e  ' 保留標籤：branch_semantics_unverified；@0x78a；Select dispatch 雙目標分支
                        Select Case local_0060
                        Case (-1)
                            var_seg11_0068 = "A null filename was used as either the source or target.  Is there a diskette in the drive?"  ' @0x79e
                        Case 11
                            var_seg11_0068 = "Disk full during copy. Target file is incomplete and should be deleted."  ' @0x81e
                        Case Else
                            var_seg11_0068 = seg4_Proc1(local_0060)  ' @0x880；間接呼叫 id2 模板命中 desc=0xf70
                        End Select
                        Label_089e:  ' 保留標籤（結構化證據不足）
                        MsgBox var_seg11_0068, 0, -1  ' @0x89e
                        var_seg11_0042(1).prop_08 = -1  ' @0x8ac
                        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x8c2
                    End If
                End If
            Next local_001c  ' @0x8dc
        End Select
    End Select
    Label_08f0:  ' 保留標籤（結構化證據不足）
    Me.method_vt30()  ' @0x8f0；vtable offset 0x30 method，名稱未定
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Copy_Proc1()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If ((ctl_5((0)).prop_13 = -1)) Then  ' @0x8fe
        local_0088 = 1  ' @0x91c
    End If
    If ((ctl_5(1).prop_13 = -1)) Then  ' @0x928
        local_0088 = 2  ' @0x946
    End If
    local_0088 = 1  ' @0x952
    var_seg11_008c = MhGetVolumeName(local_0088)  ' @0x95a；間接呼叫 id2 模板命中 desc=0xbf0
    If (((Len(var_seg11_008c) = (0)) And (MhECode() <> 0))) Then  ' @0x970；間接呼叫 id2 模板命中 desc=0x8a8
        MsgBox "Unable to determine volume name.", 0, -1  ' @0x998
    End If
    var_seg11_008e = ("Current volume name: " & var_seg11_008c)  ' @0x9ce
    var_seg11_008e = ((var_seg11_008e & Chr$(13)) & "Enter new volume name:")  ' @0x9f8
    var_seg11_0090 = UCase$(InputBox(var_seg11_008e, -1, -1))  ' @0xa2c
    If (Len(var_seg11_0090)) Then  ' @0xa40
        local_0094 = MhSetVolumeName(local_0088, var_seg11_0090)  ' @0xa4e；間接呼叫 id2 模板命中 desc=0xe90
        If (local_0094) Then  ' @0xa68
            var_seg11_0096 = "Unable to set new volume name."  ' @0xa72
        Else
            var_seg11_0096 = ("The volume is now named " & var_seg11_0090)  ' @0xaa6
        End If
        MsgBox var_seg11_0096, 0, -1  ' @0xad8
    End If
End Sub

Sub Dir1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg11_002c.prop_0c = var_seg11_0054.prop_0c  ' @0xaf0
End Sub

Sub Copy_Proc3(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；部分型別未分類，Variant 推定明標）
    local_009c = seg4_Proc22(var_seg11_0098)  ' @0xb0a；間接呼叫 id2 模板命中 desc=0x1408
    If ((var_seg11_009c > 0)) Then  ' @0xb28
        var_seg11_00ac = seg4_Proc7(var_seg11_0098, var_seg11_009e, var_seg11_00a0, var_seg11_00a2, var_seg11_00a4, var_seg11_00a6, var_seg11_00a8, local_009c)  ' @0xb38；間接呼叫 id2 模板命中 desc=0x1130
        var_seg11_00b0 = seg4_Proc6(var_seg11_0098, "FileDescription", Me, local_009c)  ' @0xb66；間接呼叫 id2 模板命中 desc=0x10f8
        var_seg11_00b2 = (((((((((((RTrim$(var_seg11_00b0) & " (File Ver:") & LTrim$(var_seg11_009e)) & " ") & " Product Ver:") & LTrim$(var_seg11_00a0)) & " ") & " OS:") & LTrim$(var_seg11_00a4)) & " ") & LTrim$(var_seg11_00a2)) & ")")  ' @0xbac
        var_seg11_00b6.prop_00 = var_seg11_00b2  ' @0xc46
    Else
        var_seg11_00b6.prop_00 = ""  ' @0xc5c
    End If
End Sub

Sub Drive1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg11_0054.prop_0c = var_seg11_00bc.prop_0c  ' @0xc7e
End Sub

Sub File1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_00c2.field_020a = 63  ' @0xc98
    global_00ca.prop_08 = 11  ' @0xca6
    var_seg11_00cc = (var_seg11_002c.prop_0c + "\")  ' @0xcb6
    var_seg11_00c6 = var_seg11_00cc  ' @0xcd4
    local_00c4 = InStr(var_seg11_00cc, "\\")  ' @0xcde
    If (local_00c4) Then  ' @0xcfc
        var_seg11_00cc = (Mid$(var_seg11_00cc, 1, local_00c4) & Mid$(var_seg11_00cc, (local_00c4 + 2)))  ' @0xd06
        var_seg11_00c6 = var_seg11_002c.prop_0c  ' @0xd2e
    End If
    var_seg11_00cc = (var_seg11_00c6 & LTrim$(var_seg11_002c.prop_16(var_seg11_002c.prop_15)))  ' @0xd42
    For local_00ce = 0 To (var_seg11_002c.prop_14 - 1)  ' @0xd64
        If (var_seg11_002c.prop_25(local_00ce)) Then  ' @0xd82
            local_00d0 = (local_00d0 + 1)  ' @0xd98
            If ((local_00d0 > 1)) Then  ' @0xda6
                GoTo Label_0dce  ' 保留標籤：user_goto_or_exit_unknown；@0xdb4
            End If
        End If
    Next local_00ce  ' @0xdc2
    Label_0dce:  ' 保留標籤（結構化證據不足）
    If (local_00d0) = False Then GoTo @0xddc  ' 保留標籤：target_mid_stmt；@0xdce
    GoTo Label_10b8  ' 保留標籤：branch_semantics_unverified；@0xdd8；Select dispatch 雙目標分支
    Select Case local_00d0
    Case 1
        var_seg11_00d4(2).prop_00 = "File Size"  ' @0xde8
        local_00da = MhFileInformation(local_00c2, var_seg11_00cc)  ' @0xe0c；間接呼叫 id2 模板命中 desc=0xcd0
        var_seg11_00de = MhFileIntToTime(local_00c2)  ' @0xe2c；間接呼叫 id2 模板命中 desc=0xc60
        var_seg11_00e2 = MhFileIntToDate(local_00c2.field_021a)  ' @0xe46；間接呼叫 id2 模板命中 desc=0xc28
        var_seg11_00e6 = seg4_Proc3(var_seg11_00e2)  ' @0xe60；間接呼叫 id2 模板命中 desc=0xfe0
        var_seg11_00ea = seg4_Proc4(var_seg11_00de)  ' @0xe72；間接呼叫 id2 模板命中 desc=0x1018
        var_seg11_00ee((0)).prop_00 = var_seg11_00e2  ' @0xe84
        var_seg11_00ee(1).prop_00 = var_seg11_00de  ' @0xe9a
        var_seg11_00ee(2).prop_00 = Format$(local_00c2.field_0222, "#,##0")  ' @0xeb0
        local_00da = MhGetFileAttr(var_seg11_00cc, local_00f2)  ' @0xedc；間接呼叫 id2 模板命中 desc=0xbb8
        If (local_00da) Then  ' @0xefc
            var_seg11_00ee(3).prop_00 = ""  ' @0xf06
        Else
            var_seg11_00ee(3).prop_00 = MhFileAttributesShort(local_00f2)  ' @0xf28；間接呼叫 id2 模板命中 desc=0xb80
        End If
        Call Copy_Proc3(var_seg11_00cc)  ' @0xf4e
    Case Else
        Select Case Copy_Proc3(var_seg11_00cc)
        Case Is > 1
            var_seg11_00d4(2).prop_00 = "Combined Size"  ' @0xf6a
            var_seg11_00ee((0)).prop_00 = ""  ' @0xf92
            var_seg11_00ee(1).prop_00 = ""  ' @0xfae
            var_seg11_00ee(3).prop_00 = ""  ' @0xfca
            local_00f8 = 0  ' @0xfe6
            For local_00ce = 0 To (var_seg11_002c.prop_14 - 1)  ' @0xff0
                If (var_seg11_002c.prop_25(local_00ce)) Then  ' @0x100e
                    var_seg11_00cc = (var_seg11_00c6 & LTrim$(var_seg11_002c.prop_16(local_00ce)))  ' @0x1024
                    local_00da = MhFileInformation(local_00c2, var_seg11_00cc)  ' @0x1044；間接呼叫 id2 模板命中 desc=0xcd0
                    local_00f8 = (var_seg11_00f8 + local_00c2.field_0222)  ' @0x1064
                End If
            Next local_00ce  ' @0x107c
            var_seg11_00ee(2).prop_00 = Format$(var_seg11_00f8, "#,##0")  ' @0x1088
        End Select
    End Select
    Label_10b8:  ' 保留標籤（結構化證據不足）
    global_00ca.prop_08 = (0)  ' @0x10b8
End Sub

Sub File1_PathChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg11_002c.prop_14 > (0))) Then  ' @0x10ce
        var_seg11_002c.prop_15 = (0)  ' @0x10e2
    Else
        For local_00fa = 0 To 3  ' @0x10f6
            var_seg11_00ee((0)).prop_00 = ""  ' @0x1106
        Next local_00fa  ' @0x1122
    End If
End Sub

Sub Form_Deactivate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Me.method_vt30()  ' @0x113a；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00fc = 1  ' @0x1148
    Me.prop_05 = (0)  ' @0x1150
    Me.prop_06 = (0)  ' @0x115c
    var_seg11_0054.prop_0c = var_seg11_00bc.prop_0c  ' @0x1168
    var_seg11_002c.prop_0c = var_seg11_00bc.prop_0c  ' @0x117a
    Call seg4_Proc15()  ' @0x118c
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (var_seg11_002c.prop_09) Then  ' @0x119c
        Call seg5_Proc2(Me, var_seg11_0054, 0)  ' @0x11aa
        Call seg5_Proc2(Me, var_seg11_002c, 0)  ' @0x11c6
    End If
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_00fc = 0  ' @0x11ee
    Call seg4_Proc23()  ' @0x11f6
    Set var_seg11_0102 = Nothing  ' @0x11fe
End Sub

Sub Label3_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (local_0104) = False Then GoTo @0x121e  ' 保留標籤：target_mid_stmt；@0x1210
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x121a；Select dispatch 雙目標分支
    Select Case local_0104
    Case 3
        global_00ca.prop_08 = 11  ' @0x122a
        var_seg11_0106 = var_seg11_002c.prop_0c  ' @0x123a
        var_seg11_0106 = (var_seg11_0106 & LTrim$(var_seg11_002c.prop_16(var_seg11_002c.prop_15)))  ' @0x124a
        local_010a = MhGetFileAttr(var_seg11_0106, local_0108)  ' @0x126c；間接呼叫 id2 模板命中 desc=0xbb8
        var_seg11_010c = (("Full attributes for " & var_seg11_0106) & ": ")  ' @0x128c
        var_seg11_010c = (var_seg11_010c & MhFileAttributesFull(local_0108))  ' @0x12c4；間接呼叫 id2 模板命中 desc=0xb48
        global_00ca.prop_08 = (0)  ' @0x12e0
        MsgBox var_seg11_010c, 48, "File Attributes"  ' @0x12ee
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

