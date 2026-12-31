Attribute VB_Name = "Module14"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/15)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てGLB ===
    ' ENDPROC  ' @035a

Sub AutoPauseRoutine()  ' desc=2512
    ' PROCENTRY 把计磞瓃  ' @036b
    On Error GoTo @03f9 ' 崩代  ' @0377
    If (AutoPause = 1) Then  ' @037d
        FileNum = FreeFile  ' @038b
        Open "arch.bat" For mode8 As #FileNum ' Open崩代  ' @0393
        Close/Input# 琿 ['FileNum', '"PAUSE - AutoPause on!"'] ' 郎痹瓃崩代  ' @03ad
        DoEvents  ' @03db
        ' End If/Else 夹癘kind35  ' @03e5
    On Error GoTo 0 ' 崩代  ' @03e9
    Exit Sub  ' @03ef
    Action = FileErrors(Err)  ' @03ff
    Select Case Action  ' @0413
        Case 0  ' @041d
            Err = 0 ' 4a95 岿粇睲瞶崩代  ' @042d
        Case 1  ' @0431
            Resume Next ' 4a8f崩代  ' @0441
        Case 2  ' @0445
            Exit Sub  ' @0455
        Case Else  ' @045b
            Err  ' @0463
    End Select  ' @0469
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0471
End Sub

Sub ViewerShell(FiletoView)  ' desc=2696
    ' PROCENTRY 把计磞瓃  ' @0486
    If (Viewer = 0) Then  ' @049a
        x = RuntimeFn_9(("notepad.exe " & FiletoView), 1)  ' @04a8
        x = DoEvents()  ' @04d4
        ShellWindowHWnd = GetActiveWindow()  ' @04e4
        While IsWindow(ShellWindowHWnd)  ' @04f6
            x = DoEvents()  ' @050c
        Wend  ' @051c
    ElseIf (Viewer = 1) Then  ' @0522
        TimeOutPeriod = 30  ' @0534
        x = RuntimeFn_9(((ListLocation & " ") & FiletoView), 1)  ' @0540
        fTimeOut = False  ' @056a
        s = Timer  ' @0576
        Do  ' @057e
            x = DoEvents()  ' @0582
            hWndShelledWindow = GetActiveWindow()  ' @0592
            If ((Timer - s) >= TimeOutPeriod) Then fTimeOut = TRUE  ' @05a6
            If (hWndShelledWindow = MainMenu.hWnd) Then  ' @05c4
            If fTimeOut Then  ' @05da
                MsgBox("Timeout waiting for shelled application", 48)  ' @05e4
                CancelFlag = TRUE  ' @0626
                Exit Sub  ' @0630
                ' End If/Else 夹癘kind35  ' @0636
            While IsWindow(hWndShelledWindow)  ' @063c
                x = DoEvents()  ' @0654
        Wend  ' @0664
        x = DoEvents()  ' @066a
        ' End If/Else 夹癘kind35  ' @067a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @067e
End Sub

Sub ShellRoutine(Program)  ' desc=2558
    ' PROCENTRY 把计磞瓃  ' @0693
    TimeOutPeriod = 30  ' @06a7
    x = RuntimeFn_9(Program, 1)  ' @06b3
    fTimeOut = False  ' @06cb
    s = Timer  ' @06d7
    Do  ' @06df
        x = DoEvents()  ' @06e3
        hWndShelledWindow = GetActiveWindow()  ' @06f3
        If ((Timer - s) >= TimeOutPeriod) Then fTimeOut = TRUE  ' @0707
        If (hWndShelledWindow = MainMenu.hWnd) Then  ' @0725
        If fTimeOut Then  ' @073b
            MsgBox("Timeout waiting for shelled application", 48)  ' @0745
            CancelFlag = TRUE  ' @0787
            Exit Sub  ' @0791
            ' End If/Else 夹癘kind35  ' @0797
        While IsWindow(hWndShelledWindow)  ' @079d
            x = DoEvents()  ' @07b5
    Wend  ' @07c5
    x = DoEvents()  ' @07cb
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @07db
    ' ENDPROC  ' @07df
End Sub

Sub CreateBatchFile()  ' desc=2604
    ' PROCENTRY 把计磞瓃  ' @07f2
    On Error GoTo @0842 ' 崩代  ' @07fe
    FileNum = FreeFile  ' @0806
    Open "arch.bat" For mode2 As #FileNum ' Open崩代  ' @080e
    DoEvents  ' @0828
    On Error GoTo 0 ' 崩代  ' @0832
    Exit Sub  ' @0838
    Action = FileErrors(Err)  ' @0848
    Select Case Action  ' @085c
        Case 0  ' @0866
            Err = 0 ' 4a95 岿粇睲瞶崩代  ' @0876
        Case 1  ' @087a
            Resume Next ' 4a8f崩代  ' @088a
        Case 2  ' @088e
            Exit Sub  ' @089e
        Case Else  ' @08a4
            Err  ' @08ac
            ' Select dispatch 睲瞶/Case Branch @08ba獶 End Select セ砰  ' @08b2
            ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @08ba
    End Select  ' @08be
End Sub

