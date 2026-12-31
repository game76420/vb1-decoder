' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 6/None)

Function seg6_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If (global_0008) = False Then GoTo @0x10  ' 保留標籤：target_mid_stmt；@0x2
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0xc；Select dispatch 雙目標分支
    Select Case global_0008
    Case global_000a
        local_0010 = (23 * 3)  ' @0x1e
    Case global_000c
        local_0010 = (12 * 3)  ' @0x3e
    Case global_000e
        local_0010 = (4 * 3)  ' @0x5e
    End Select
    Label_end:  ' 保留標籤（程序尾/清理）
End Function

Sub seg6_Proc1(arg1 As Integer)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    var_seg6_0008 = local_0012  ' @0x7a
End Sub

