VERSION 2.00
Begin Form Contents
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Diskette Contents"
   ClientHeight    =   3690
   ClientLeft      =   2070
   ClientTop       =   2340
   ClientWidth     =   7620
   Height          =   3690
   Icon            =   Contents.FRX:0000
   KeyPreview      =   -1   'True
   Left            =   2070
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2340
   Width           =   7620
   Begin CommandButton Command1
      Caption         =   "&Delete"
      Height          =   375
      Index           =   1
      Left            =   6660
      TabIndex        =   17
      Top             =   480
      Width           =   855
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "File Version Info"
      Height          =   915
      Index           =   1
      Left            =   2160
      TabIndex        =   15
      Top             =   2700
      Width           =   5055
      Begin Label Label4
         BackStyle       =   0
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         ForeColor       =   &H00400000&
         Height          =   645
         Left            =   90
         TabIndex        =   16
         Top             =   180
         Width           =   4875
      End
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   "File Attributes"
      Height          =   2535
      Index           =   0
      Left            =   4860
      TabIndex        =   14
      Top             =   90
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
         TabIndex        =   4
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
         TabIndex        =   5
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
         TabIndex        =   6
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
         TabIndex        =   7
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
         TabIndex        =   8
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
         TabIndex        =   9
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
         TabIndex        =   10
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
         TabIndex        =   11
         Top             =   1890
         Width           =   1455
      End
   End
   Begin CommandButton Command2
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      Height          =   375
      Left            =   450
      TabIndex        =   12
      Top             =   270
      Width           =   1635
   End
   Begin Timer Timer1
      Enabled         =   0   'False
      Interval        =   1
      Left            =   540
      Top             =   3330
   End
   Begin CommandButton Command1
      Caption         =   "&Close"
      Height          =   375
      Index           =   0
      Left            =   270
      TabIndex        =   2
      Top             =   2790
      Width           =   1275
   End
   Begin FileListBox File1
      Height          =   2565
      Left            =   2700   ' [inferred: geometry from scan, prop slot absent]
      Top             =   90
      Width           =   1995
   End
   Begin DirListBox Dir1
      Height          =   1830
      Left            =   0
      TabIndex        =   0
      Top             =   720
      Visible         =   0   'False
      Width           =   2535
   End
   Begin Label Label2
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      BackStyle       =   0
      Caption         =   "Diskette Label"
      ForeColor       =   &H00400000&
      Height          =   285
      Index           =   4
      Left            =   450
      TabIndex        =   13
      Top             =   90
      Width           =   1635
   End
   Begin Label Label1
      BackColor       =   &H00FF0000&
      BackStyle       =   0
      Caption         =   "Constructing Display... Please Wait!"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   13.5
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00400000&
      Height          =   1095
      Left            =   90
      TabIndex        =   3
      Top             =   990
      Width           =   1815
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Contents] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Contents] [event-tail] ff23 000000000000000000000000c92d0000392e00000000592d000000000000912d000000000000000000000000012e (raw, not a design property)
' [Contents] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff11 092c0000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff12 0000712e0000000000000000000000000000000000000000 (raw, not a design property)
' [Label3] [event-tail] ff12 0000712e0000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff12 0000712e0000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff12 0000712e0000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Command2] [event-tail] ff11 412c0000000000000000000000000000000000000000 (raw, not a design property)
' [Timer1] [event-tail] ff1 a92e (raw, not a design property)
' [Command1] [event-tail] ff11 092c0000000000000000000000000000000000000000 (raw, not a design property)
' [Dir1] [event-tail] ff12 792c00000000000000000000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (local_001a) = False Then GoTo @0x10  ' 保留標籤：target_mid_stmt；@0x2
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xc；Select dispatch 雙目標分支
    Select Case local_001a
    Case 0
        Me.method_vt30()  ' @0x1c；vtable offset 0x30 method，名稱未定
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x22
    Case 1
        local_0020 = MsgBox("Delete Highlighted File(s)?", ((32 + 4) + 256), "Diskers")  ' @0x38
        If ((local_0020 = 6)) Then  ' @0x84
            var_seg16_0028 = (var_seg16_0024.prop_0c + "\")  ' @0x92
            var_seg16_002a = var_seg16_0028  ' @0xb0
            local_002c = InStr(var_seg16_0028, "\\")  ' @0xba
            If (local_002c) Then  ' @0xd8
                var_seg16_0028 = (Mid$(var_seg16_0028, 1, local_002c) & Mid$(var_seg16_0028, (local_002c + 2)))  ' @0xe2
                var_seg16_002a = var_seg16_0024.prop_0c  ' @0x10a
            End If
            For local_002e = 0 To (var_seg16_0024.prop_14 - 1)  ' @0x11e
                If (var_seg16_0024.prop_25(local_002e)) Then  ' @0x13c
                    Kill (var_seg16_002a + var_seg16_0024.prop_16(local_002e))  ' @0x154
                End If
            Next local_002e  ' @0x176
            local_0034 = MhDiskInfo(global_0030, local_001e)  ' @0x182；間接呼叫 id2 模板命中 desc=0xc8
            var_seg16_0024.method_4()  ' @0x19c
            Me.prop_00 = (("Diskette Contents: Free space on Diskette is " & Format$(local_001e.field_00d2, "#,##0")) & " bytes")  ' @0x1ba
        End If
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((ctl_5((0)).prop_13 = -1)) Then  ' @0x23c
        local_003a = 1  ' @0x25a
    End If
    If ((ctl_5(1).prop_13 = -1)) Then  ' @0x266
        local_003a = 2  ' @0x284
    End If
    local_003a = 1  ' @0x290
    var_seg16_003e = MhGetVolumeName(local_003a)  ' @0x298；間接呼叫 id2 模板命中 desc=0xbf0
    If (((Len(var_seg16_003e) = (0)) And (MhECode() <> 0))) Then  ' @0x2ae；間接呼叫 id2 模板命中 desc=0x8a8
        MsgBox "Unable to determine volume name.", 0, -1  ' @0x2d6
    End If
    var_seg16_0042 = ("Current volume name: " & var_seg16_003e)  ' @0x30c
    var_seg16_0042 = ((var_seg16_0042 & Chr$(13)) & "Enter new volume name:")  ' @0x336
    var_seg16_0044 = UCase$(InputBox(var_seg16_0042, -1, -1))  ' @0x36a
    If (Len(var_seg16_0044)) Then  ' @0x37e
        local_0048 = MhSetVolumeName(local_003a, var_seg16_0044)  ' @0x38c；間接呼叫 id2 模板命中 desc=0xe90
        If (local_0048) Then  ' @0x3a6
            var_seg16_004a = "Unable to set new volume name."  ' @0x3b0
        Else
            var_seg16_004a = ("The volume is now named " & var_seg16_0044)  ' @0x3e4
        End If
        var_seg16_003e = MhGetVolumeName(local_003a)  ' @0x416；間接呼叫 id2 模板命中 desc=0xbf0
        If (((Len(var_seg16_003e) = (0)) And (MhECode() <> 0))) Then  ' @0x42c；間接呼叫 id2 模板命中 desc=0x8a8
            var_seg16_004e.prop_00 = "< unknown >"  ' @0x454
        Else
            var_seg16_0052 = LTrim$(var_seg16_003e)  ' @0x47a
            If (Len(var_seg16_0052)) Then  ' @0x486
                var_seg16_004e.prop_00 = var_seg16_003e  ' @0x494
            Else
                var_seg16_004e.prop_00 = " [ none ] "  ' @0x4aa
            End If
        End If
        MsgBox var_seg16_004a, 0, -1  ' @0x4d2
    End If
End Sub

Sub Dir1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_0024.prop_0c = var_seg16_0056.prop_0c  ' @0x4ea
End Sub

Sub Contents_Proc3(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；部分型別未分類，Variant 推定明標）
    local_005e = seg4_Proc22(var_seg16_005a)  ' @0x504；間接呼叫 id2 模板命中 desc=0x1408
    If ((var_seg16_005e > 0)) Then  ' @0x522
        var_seg16_006e = seg4_Proc7(var_seg16_005a, var_seg16_0060, var_seg16_0062, var_seg16_0064, var_seg16_0066, var_seg16_0068, var_seg16_006a, local_005e)  ' @0x532；間接呼叫 id2 模板命中 desc=0x1130
        var_seg16_0072 = seg4_Proc6(var_seg16_005a, "FileDescription", Me, local_005e)  ' @0x560；間接呼叫 id2 模板命中 desc=0x10f8
        var_seg16_0074 = (((((((((((RTrim$(var_seg16_0072) & " (File Ver:") & LTrim$(var_seg16_0060)) & " ") & " Product Ver:") & LTrim$(var_seg16_0062)) & " ") & " OS:") & LTrim$(var_seg16_0066)) & " ") & LTrim$(var_seg16_0064)) & ")")  ' @0x5a6
        var_seg16_0078.prop_00 = var_seg16_0074  ' @0x640
    Else
        var_seg16_0078.prop_00 = ""  ' @0x656
    End If
End Sub

Sub File1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_007e.field_020a = 63  ' @0x678
    global_0084.prop_08 = 11  ' @0x686
    var_seg16_0086 = (var_seg16_0024.prop_0c + "\")  ' @0x696
    var_seg16_0088 = var_seg16_0086  ' @0x6b4
    local_008a = InStr(var_seg16_0086, "\\")  ' @0x6be
    If (local_008a) Then  ' @0x6dc
        var_seg16_0086 = (Mid$(var_seg16_0086, 1, local_008a) & Mid$(var_seg16_0086, (local_008a + 2)))  ' @0x6e6
        var_seg16_0088 = var_seg16_0024.prop_0c  ' @0x70e
    End If
    var_seg16_0086 = (var_seg16_0086 & LTrim$(var_seg16_0024.prop_16(var_seg16_0024.prop_15)))  ' @0x722
    For local_008c = 0 To (var_seg16_0024.prop_14 - 1)  ' @0x744
        If (var_seg16_0024.prop_25(local_008c)) Then  ' @0x762
            local_0080 = (local_0080 + 1)  ' @0x778
            If ((local_0080 > 1)) Then  ' @0x786
                GoTo Label_07ae  ' 保留標籤：user_goto_or_exit_unknown；@0x794
            End If
        End If
    Next local_008c  ' @0x7a2
    Label_07ae:  ' 保留標籤（結構化證據不足）
    If (local_0080) = False Then GoTo @0x7bc  ' 保留標籤：target_mid_stmt；@0x7ae
    GoTo Label_0a98  ' 保留標籤：branch_semantics_unverified；@0x7b8；Select dispatch 雙目標分支
    Select Case local_0080
    Case 1
        var_seg16_0090(2).prop_00 = "File Size"  ' @0x7c8
        local_0096 = MhFileInformation(local_007e, var_seg16_0086)  ' @0x7ec；間接呼叫 id2 模板命中 desc=0xcd0
        var_seg16_009a = MhFileIntToTime(local_007e)  ' @0x80c；間接呼叫 id2 模板命中 desc=0xc60
        var_seg16_009e = MhFileIntToDate(local_007e.field_021a)  ' @0x826；間接呼叫 id2 模板命中 desc=0xc28
        var_seg16_00a2 = seg4_Proc3(var_seg16_009e)  ' @0x840；間接呼叫 id2 模板命中 desc=0xfe0
        var_seg16_00a6 = seg4_Proc4(var_seg16_009a)  ' @0x852；間接呼叫 id2 模板命中 desc=0x1018
        var_seg16_00aa((0)).prop_00 = var_seg16_009e  ' @0x864
        var_seg16_00aa(1).prop_00 = var_seg16_009a  ' @0x87a
        var_seg16_00aa(2).prop_00 = Format$(local_007e.field_0222, "#,##0")  ' @0x890
        local_0096 = MhGetFileAttr(var_seg16_0086, local_00ae)  ' @0x8bc；間接呼叫 id2 模板命中 desc=0xbb8
        If (local_0096) Then  ' @0x8dc
            var_seg16_00aa(3).prop_00 = ""  ' @0x8e6
        Else
            var_seg16_00aa(3).prop_00 = MhFileAttributesShort(local_00ae)  ' @0x908；間接呼叫 id2 模板命中 desc=0xb80
        End If
        Call Contents_Proc3(var_seg16_0086)  ' @0x92e
    Case Else
        Select Case Contents_Proc3(var_seg16_0086)
        Case Is > 1
            var_seg16_0090(2).prop_00 = "Combined Size"  ' @0x94a
            var_seg16_00aa((0)).prop_00 = ""  ' @0x972
            var_seg16_00aa(1).prop_00 = ""  ' @0x98e
            var_seg16_00aa(3).prop_00 = ""  ' @0x9aa
            local_00b4 = 0  ' @0x9c6
            For local_008c = 0 To (var_seg16_0024.prop_14 - 1)  ' @0x9d0
                If (var_seg16_0024.prop_25(local_008c)) Then  ' @0x9ee
                    var_seg16_0086 = (var_seg16_0088 & LTrim$(var_seg16_0024.prop_16(local_008c)))  ' @0xa04
                    local_0096 = MhFileInformation(local_007e, var_seg16_0086)  ' @0xa24；間接呼叫 id2 模板命中 desc=0xcd0
                    local_00b4 = (var_seg16_00b4 + local_007e.field_0222)  ' @0xa44
                End If
            Next local_008c  ' @0xa5c
            var_seg16_00aa(2).prop_00 = Format$(var_seg16_00b4, "#,##0")  ' @0xa68
        End Select
    End Select
    Label_0a98:  ' 保留標籤（結構化證據不足）
    global_0084.prop_08 = (0)  ' @0xa98
End Sub

Sub File1_PathChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg16_0024.prop_14 > (0))) Then  ' @0xaae
        var_seg16_0024.prop_15 = (0)  ' @0xac2
    Else
        For local_00b6 = 0 To 3  ' @0xad6
            var_seg16_00aa((0)).prop_00 = ""  ' @0xae6
        Next local_00b6  ' @0xb02
    End If
End Sub

Sub Form_Deactivate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Me.method_vt30()  ' @0xb1a；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (local_00b8) = False Then GoTo @0xb36  ' 保留標籤：target_mid_stmt；@0xb28
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xb32；Select dispatch 雙目標分支
    Select Case local_00b8
    Case 46
        Call Command1_Click(1)  ' @0xb44
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00bc = 1  ' @0xb62
    Me.prop_05 = (0)  ' @0xb6a
    Me.prop_06 = (0)  ' @0xb76
    Call seg4_Proc15()  ' @0xb82
    DoEvents  ' @0xb8a
    var_seg16_00c0.prop_02 = -1  ' @0xb8e
End Sub

Sub Form_Paint()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (var_seg16_0024.prop_09) Then  ' @0xba4
        Call seg5_Proc2(Me, var_seg16_0056, 0)  ' @0xbb2
        Call seg5_Proc2(Me, var_seg16_0024, 0)  ' @0xbce
    End If
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_00bc = 0  ' @0xbf6
    Call seg4_Proc23()  ' @0xbfe
    Set var_seg16_00c8 = Nothing  ' @0xc06
End Sub

Sub Label3_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (local_00ca) = False Then GoTo @0xc26  ' 保留標籤：target_mid_stmt；@0xc18
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xc22；Select dispatch 雙目標分支
    Select Case local_00ca
    Case 3
        global_0084.prop_08 = 11  ' @0xc32
        var_seg16_00cc = var_seg16_0024.prop_0c  ' @0xc42
        var_seg16_00cc = (var_seg16_00cc & LTrim$(var_seg16_0024.prop_16(var_seg16_0024.prop_15)))  ' @0xc52
        local_00d0 = MhGetFileAttr(var_seg16_00cc, local_00ce)  ' @0xc74；間接呼叫 id2 模板命中 desc=0xbb8
        var_seg16_00d2 = (("Full attributes for " & var_seg16_00cc) & ": ")  ' @0xc94
        var_seg16_00d2 = (var_seg16_00d2 & MhFileAttributesFull(local_00ce))  ' @0xccc；間接呼叫 id2 模板命中 desc=0xb48
        global_0084.prop_08 = (0)  ' @0xce8
        MsgBox var_seg16_00d2, 48, "File Attributes"  ' @0xcf6
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Timer1_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_00c8.ctl_9.prop_09 = (0))) Then  ' @0xd2a
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg16_00c0.prop_02 = (0)  ' @0xd4c
        var_seg16_00dc.method_4()  ' @0xd5a
        var_seg16_004e.prop_00 = ""  ' @0xd78
        var_seg16_00e2((0)).method_4()  ' @0xd8e
        var_seg16_004e.method_4()  ' @0xdb2
        var_seg16_00e6 = var_seg16_0024.prop_0c  ' @0xdd0
        Select Case UCase$(Mid$(var_seg16_00e6, 1, 1))  ' @0xde0；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_0e3e  ' 保留標籤：branch_semantics_unverified；@0xdf6；Select dispatch 雙目標分支
        Select Case UCase$(Mid$(var_seg16_00e6, 1, 1))
        Case "A"
            local_00e8 = 1  ' @0xe0e
        Case "B"
            local_00e8 = 2  ' @0xe2e
        End Select
        Label_0e3e:  ' 保留標籤（結構化證據不足）
        var_seg16_00ea = MhGetVolumeName(local_00e8)  ' @0xe3e；間接呼叫 id2 模板命中 desc=0xbf0
        If (((Len(var_seg16_00ea) = (0)) And (MhECode() <> 0))) Then  ' @0xe54；間接呼叫 id2 模板命中 desc=0x8a8
            var_seg16_004e.prop_00 = "< unknown >"  ' @0xe7c
            var_seg16_004e.method_4()  ' @0xe9c
        Else
            var_seg16_00ec = LTrim$(var_seg16_00ea)  ' @0xec0
            If (Len(var_seg16_00ec)) Then  ' @0xecc
                var_seg16_004e.prop_00 = var_seg16_00ea  ' @0xeda
                var_seg16_004e.method_4()  ' @0xeea
            Else
                var_seg16_004e.prop_00 = " [ none ] "  ' @0xf0e
                var_seg16_004e.method_4()  ' @0xf2e
            End If
        End If
        local_00ee = MhDiskInfo(global_0030, local_00d8)  ' @0xf54；間接呼叫 id2 模板命中 desc=0xc8
        Me.prop_00 = (("Diskette Contents: Free space on Diskette is " & Format$(local_00d8.field_00d2, "#,##0")) & " bytes")  ' @0xf6e
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

