VERSION 2.00
Begin Form ViewRecords
   Caption         =   "View Records"
   Height          =   5430
   Left            =   210
   LinkMode        =   1
   LinkTopic       =   "Form3"
   ScaleMode       =   1
   Top             =   1905
   Width           =   9255
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ViewRecords] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ViewRecords] [event-tail] ff23 000000000000000000000000b1190000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ViewRecords] [no-picture] Icon sentinel len=-1 (not set at design time)
' [ViewRecords] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

Sub ViewRecords_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If ((var_seg9_001a < 1#)) Then  ' @0x2
        var_seg9_001a = 1#  ' @0x10
    End If
    If ((var_seg9_001e > global_0022)) Then  ' @0x1c
        var_seg9_001e = global_0022  ' @0x2e
    End If
    frame_words.method_vt28()  ' @0x3e
    For var_seg9_010e = var_seg9_001a To var_seg9_001e  ' @0x44
        Call seg5_Proc0()  ' @0x5c
        global_0028.Print var_seg9_002a(0)  ' @0x64
        global_0028.Print Tab(8);
        global_0028.Print "";
        global_0028.Print Left$(var_seg9_002a(1), 15)
        global_0028.Print Tab(30);
        global_0028.Print "";
        global_0028.Print Left$(var_seg9_002a(3), 15)
        global_0028.Print Tab(50);
        global_0028.Print "";
        global_0028.Print Left$(var_seg9_002a(5), 13)
        global_0028.Print Tab(68);
        global_0028.Print "";
        global_0028.Print Left$(var_seg9_002a(6), 2)
        global_0028.Print Tab(74);
        global_0028.Print "";
        global_0028.Print Left$(var_seg9_002a(7), 10)
        global_0028.Print Tab(88);
        global_0028.Print "";
        global_0028.Print var_seg9_002a(10)
    Next var_seg9_0024  ' @0x106
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg9_001a = 1#  ' @0x11a
    var_seg9_001e = 30  ' @0x122
    Call ViewRecords_Proc0()  ' @0x12e
End Sub

Sub ViewRecords_Proc2()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If ((var_seg9_001a = 0#)) Then  ' @0x13e
        var_seg9_001a = 1#  ' @0x14c
    Else
        var_seg9_001a = (var_seg9_001a + 30)  ' @0x15a
    End If
    var_seg9_001e = (var_seg9_001a + 30)  ' @0x170
    Call ViewRecords_Proc0()  ' @0x182
End Sub

Sub ViewRecords_Proc3()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If ((var_seg9_001a <= 30)) Then  ' @0x192
        var_seg9_001a = 1#  ' @0x1a4
    Else
        var_seg9_001a = (30 - var_seg9_001a)  ' @0x1b2
    End If
    var_seg9_001e = (var_seg9_001a + 30)  ' @0x1c8
    Call ViewRecords_Proc0()  ' @0x1da
End Sub

Sub ViewRecords_Proc4()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_0030 = InputBox("Enter Index Title", -1, -1)  ' @0x1ea
    local_0032 = 8  ' @0x212
    local_0034 = FreeFile()  ' @0x21a
    Open global_0030 For mode_4 As #local_0034 Len = local_0032  ' @0x222
End Sub

