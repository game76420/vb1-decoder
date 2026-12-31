' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata 6/None)

Function seg6_Proc0(ByVal arg1 As String) As Integer  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    local_0016 = FreeFile()  ' @0x2
    local_000e = Dir$(var_seg6_000a)  ' @0xa
    Open var_seg6_000a For mode_32 As #local_0016  ' @0x16
    local_0014.field_0016 = 1  ' @0x24
    local_0018 = dispatch_guess()  ' partial @0x36；DISPATCH_82_GUESS 身分推定（Tier B）
    If ((local_0014.field_19ea <> -1698247209)) Then  ' @0x46
        local_000c = _llseek(local_0018, 0, 0)  ' @0x5c；間接呼叫 id2 模板命中 desc=0x958
    End If
    local_001a = GlobalAlloc(var_seg6_0020, var_seg6_000e)  ' @0x7c；間接呼叫 id2 模板命中 desc=0x990
    local_0010 = GlobalLock(local_001a)  ' @0x96；間接呼叫 id2 模板命中 desc=0x9c8
    local_000c = _hread(local_0018, var_seg6_0010, var_seg6_000e)  ' @0xac；間接呼叫 id2 模板命中 desc=0x920
    Close #local_0016  ' @0xca
    local_000c = GlobalUnlock(local_001a)  ' @0xd4；間接呼叫 id2 模板命中 desc=0xa00
    local_001c = SetMetafileBits(local_001a)  ' @0xec；間接呼叫 id2 模板命中 desc=0x8b0
    If ((local_001c = 0)) Then  ' @0x102
        local_000c = GlobalFree(local_001a)  ' @0x110；間接呼叫 id2 模板命中 desc=0xa38
    End If
    local_0008 = local_001c  ' @0x12c
End Function

Sub seg6_Proc1(arg1 As Integer, ByVal arg2 As Single, ByVal arg3 As Single, ByVal arg4 As Single, ByVal arg5 As Single)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子 frame offset tiling（參數數/順序證實；型別存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    global_0046 = seg6_Proc0(var_seg6_0040(local_002e))  ' @0x13e；間接呼叫 id2 模板命中 desc=0x1340
    global_004a.prop_08 = 11  ' @0x156
    global_004e.prop_12 = 1  ' @0x166
    global_004e.Print ""  ' @0x174
    global_004e.prop_12 = 3  ' @0x18a
    local_0038 = global_004e.prop_0b  ' @0x198
    local_003e = SaveDC(global_004e.prop_0b)  ' @0x1a8；間接呼叫 id2 模板命中 desc=0x840
    local_003a = SetMapMode(local_0038, 8)  ' @0x1c4；間接呼叫 id2 模板命中 desc=0x798
    local_003c = SetViewPortExt(local_0038, (local_0032 * 3#), (local_0030 * 3#))  ' @0x1dc；間接呼叫 id2 模板命中 desc=0x7d0
    local_003c = setviewportorg(local_0038, local_0034, local_0036)  ' @0x206；間接呼叫 id2 模板命中 desc=0x808
    local_003a = PlayMetaFile(local_0038, global_0046)  ' @0x228；間接呼叫 id2 模板命中 desc=0x1e8
    local_003a = RestoreDC(local_0038, local_003e)  ' @0x242；間接呼叫 id2 模板命中 desc=0x878
    global_004a.prop_08 = (0)  ' @0x25c
    If ((global_0046 <> 0)) Then  ' @0x26a
        local_005e = DeleteMetaFile(global_0046)  ' @0x278；間接呼叫 id2 模板命中 desc=0x8e8
    End If
End Sub

