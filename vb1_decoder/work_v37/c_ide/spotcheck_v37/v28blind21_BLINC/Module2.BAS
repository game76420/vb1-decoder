' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 5/None)

Sub seg5_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_0006 = ""  ' @0x2
    var_seg5_000e = ((global_0008 + ((global_000a - 1) * global_000c)) + 2)  ' @0x12
    var_seg5_0010 = (Int((global_000e / 1024)) + 1#)  ' @0x3a
    var_seg5_0012 = ((global_0010 * 1024) - global_000e)  ' @0x56
    var_seg5_0014 = (global_000c - global_0012)  ' @0x6e
    global_001a.field_0400 = global_0010  ' @0x80
    var_seg5_001c = global_0010  ' @0x92
    If ((global_0014 < 0)) Then  ' @0x9c
        global_0006 = Mid$(global_001a.field_string_0330, (1024 - global_0012))  ' @0xac
    Else
        global_0006 = Right$(global_001a.field_string_0330, (global_0012 + 1))  ' @0xce
        global_001a.field_0400 = (global_0010 + 1)  ' @0xe8
        global_0006 = (global_0006 & Left$(global_001a.field_string_0330, global_0014))  ' @0x100
    End If
    local_001e = 1  ' @0x11e
    For local_0022 = 0 To (global_0026 - 1)  ' @0x128
        var_seg5_002e(local_0022) = Mid$(global_0006, local_001e, var_seg5_0028(local_0022))  ' @0x142
        local_001e = (local_001e + var_seg5_0028(local_0022))  ' @0x16a
    Next local_0022  ' @0x184
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x190
    var_seg5_0034(0) = var_seg5_002e(0)  ' @0x196
    var_seg5_0034(1) = var_seg5_002e(1)  ' @0x1a8
    var_seg5_0034(2) = var_seg5_002e(2)  ' @0x1ba
    var_seg5_0034(3) = var_seg5_002e(3)  ' @0x1cc
    var_seg5_0034(4) = var_seg5_002e(4)  ' @0x1de
    var_seg5_0034(5) = var_seg5_002e(5)  ' @0x1f0
    var_seg5_0034(6) = var_seg5_002e(6)  ' @0x202
    var_seg5_0034(7) = var_seg5_002e(7)  ' @0x214
    var_seg5_0034(8) = var_seg5_002e(8)  ' @0x226
    var_seg5_0034(9) = var_seg5_002e(9)  ' @0x238
    var_seg5_0034(10) = var_seg5_002e(10)  ' @0x24a
    var_seg5_0034(11) = var_seg5_002e(11)  ' @0x25c
    var_seg5_0034(12) = var_seg5_002e(12)  ' @0x272
    var_seg5_0034(13) = var_seg5_002e(13)  ' @0x288
    var_seg5_0034(14) = var_seg5_002e(14)  ' @0x29e
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

