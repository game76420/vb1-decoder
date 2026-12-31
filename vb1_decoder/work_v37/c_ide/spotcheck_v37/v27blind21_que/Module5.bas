Attribute VB_Name = "Module5"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/6)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（GLB） ===
    ' ENDPROC  ' @02e7

Sub Main()  ' desc=1524
    ' PROCENTRY 參數描述子  ' @02fa
    If (Version = 25) Then  ' @0306
        Registered = True  ' @0316
        GoTo @0338  ' @0322
    Else
    Registered = False  ' @0328
    ' End If/Else 標記（kind35）  ' @0334
    Opening.Show(1)  ' @0338
    OpenWinIni()  ' @034a
    Files_Box.Show(1)  ' @0352
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0364
    ' ENDPROC  ' @0368
End Sub

Sub OpenWinIni()  ' desc=1570
    ' PROCENTRY 參數描述子  ' @037b
    On Error GoTo @0463 ' 推測  ' @0389
    Found = False  ' @038f
    Open "Win.ini" For mode1 As #1 ' Open（推測）  ' @0399
    Do While (Not EOF(1))  ' @03b5
        Print #1, Que ' Print#（推測）  ' @03c1
        If (Que = "[Que]") Then  ' @03d3
            Found = True  ' @03ed
            Print #1, WordPath ' Print#（推測）  ' @03f7
            Print #1, ExcelPath ' Print#（推測）  ' @0407
            Exit Do  ' @0417
            ' End If/Else 標記（kind35）  ' @041d
    Loop  ' @0421
    DoEvents  ' @0429
    If (Found = False) Then  ' @0435
        Setup.Show(1)  ' @0445
        ' End If/Else 標記（kind35）  ' @0457
    Exit Sub  ' @045b
    Path = CurDir$  ' @046b
    If (Right$(Path, 7) <> "WINDOWS") Then  ' @0473
        Beep()  ' @0497
        MsgBox("Unable to find the Win.ini file. Make sure that Que.exe is installed the Windows Subdirectory.", 16)  ' @04a5
        End ' 1337 清理跳轉（推測）  ' @051d
        ' End If/Else 標記（kind35）  ' @0521
        Resume Next ' 4a8f（推測）  ' @0525
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @0529
End Sub

