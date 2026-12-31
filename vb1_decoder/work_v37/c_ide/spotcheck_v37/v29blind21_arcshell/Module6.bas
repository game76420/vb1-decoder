Attribute VB_Name = "Module6"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/7)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てGLB ===
    Dim comdir As String  ' @039f
    Dim comfile As String  ' @03af
    ' ENDPROC  ' @03c5

Sub Main()  ' desc=2866
    ' PROCENTRY 把计磞瓃  ' @03d8
    comdir = "c:\"  ' @03e4
    If (Not (Command$ = "")) Then ParsePath(Command$)  ' @03f6
    form1.Dir1.path = comdir  ' @041c
    form1.dir2.path = comdir  ' @0430
    If (Command$ = "") Then  ' @0444
        form1.option1.value = (-1)  ' @0456
        form1.file1.pattern = "*.zip"  ' @046a
        GoTo @0500  ' @0488
    Else
    ext = FindExt()  ' @048e
    form1.file1.filename = comfile  ' @049c
    File = ((form1.Dir1.path & "\") & form1.file1.filename)  ' @04b0
    form1.label3.caption = FileSize(File)  ' @04e0
    ' End If/Else 夹癘kind35  ' @04fc
    bar("Welcome to ArcShell!")  ' @0500
    form1.Show()  ' @052e
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0540
End Sub

Sub ParsePath(filespec)  ' desc=2912
    ' PROCENTRY 把计磞瓃  ' @0555
    If (filespec = "") Then  ' @0569
        Exit Sub  ' @057d
        ' End If/Else 夹癘kind35  ' @0583
    length = Len(filespec)  ' @0587
    BS = CountBS(filespec)  ' @0597
    newfile = filespec  ' @05a9
    count = 0  ' @05b3
    Index = 0  ' @05bb
    While 1  ' @05c3
        current = Asc(newfile)  ' @05cb
        If (current = 92) Then  ' @05d7
            count = (count + 1)  ' @05e7
            ' End If/Else 夹癘kind35  ' @05f5
        Index = (Index + 1)  ' @05f9
        If (count = BS) Then  ' @0607
            comdir = Left$(filespec, (Index - 1))  ' @0617
            comfile = Right$(filespec, (length - Index))  ' @062d
            Exit While  ' @0645
            GoTo @066d  ' @064b
    Else
        newfile = Right$(filespec, (length - Index))  ' @0651
        ' End If/Else 夹癘kind35  ' @0669
    Wend  ' @066d
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0673
End Sub

Function FindExt()  ' desc=2958
    ' PROCENTRY 把计磞瓃  ' @0688
    ext = Right$(Command$, 3)  ' @0694
    Select Case ext  ' @06a2
        Case "ZIP"  ' @06ac
            form1.option1.value = (-1)  ' @06c6
            QuelleExt = "zip"  ' @06da
        Case "ARC"  ' @06ec
            form1.option2.value = (-1)  ' @0706
            QuelleExt = "arc"  ' @071a
        Case "LZH"  ' @072c
            form1.option3.value = (-1)  ' @0746
            QuelleExt = "lzh"  ' @075a
        Case "ARJ"  ' @076c
            form1.option4.value = (-1)  ' @0786
            QuelleExt = "arj"  ' @079a
    End Select  ' @07ac
    FindExt = ext  ' @07b4
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @07be
End Function

Function FileSize(File)  ' desc=3004
    ' PROCENTRY 把计磞瓃  ' @07d3
    Open File For mode1 As #1 ' Open崩代  ' @07e7
    FlSize = LOF(1)  ' @07f5
    DoEvents  ' @07ff
    FilSize = FlSize  ' @0807
    FileSize = FilSize  ' @0813
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @081d
End Function

Function CountBS(pathname)  ' desc=3050
    ' PROCENTRY 把计磞瓃  ' @0832
    count = 0  ' @0846
    newpath = pathname  ' @084e
    newlen = Len(pathname)  ' @0858
    While (Not (newlen = 0))  ' @0868
        current = Asc(newpath)  ' @0878
        If (current = 92) Then  ' @0884
            count = (count + 1)  ' @0894
            ' End If/Else 夹癘kind35  ' @08a2
        newlen = (newlen - 1)  ' @08a6
        newpath = Right$(pathname, newlen)  ' @08b4
    Wend  ' @08c6
    CountBS = count  ' @08cc
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @08d6
End Function

Sub bar(message)  ' desc=3096
    ' PROCENTRY 把计磞瓃  ' @08eb
    If (Not (form1.label4.caption = message)) Then  ' @08ff
        form1.label4.caption = message  ' @091b
        ' End If/Else 夹癘kind35  ' @092f
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0933
End Sub

