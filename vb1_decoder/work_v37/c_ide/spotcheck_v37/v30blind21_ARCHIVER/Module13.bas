Attribute VB_Name = "Module13"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/14)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てGLB ===
    ' ENDPROC  ' @04d5

Sub DfltPrgmLocations()  ' desc=6096
    ' PROCENTRY 把计磞瓃  ' @04e6
    If (Right$(CurDir$, 1) <> "\") Then  ' @04f2
        z = "\"  ' @050c
        GoTo @0534  ' @051c
    Else
    z = ""  ' @0522
    ' End If/Else 夹癘kind35  ' @0530
    PkzipLocation = ((CurDir$ & z) & "PKZIP.EXE")  ' @0534
    PkunzipLocation = ((CurDir$ & z) & "PKUNZIP.EXE")  ' @0556
    Zip2exeLocation = ((CurDir$ & z) & "ZIP2EXE.EXE")  ' @057a
    PkzipfixLocation = ((CurDir$ & z) & "PKZIPFIX")  ' @059e
    LhaLocation = ((CurDir$ & z) & "LHA.EXE")  ' @05be
    ArjLocation = ((CurDir$ & z) & "ARJ.EXE")  ' @05de
    ScanLocation = ((CurDir$ & z) & "SCAN.EXE")  ' @05fe
    VirxLocation = ((CurDir$ & z) & "VIRX.EXE")  ' @061e
    ArceLocation = ((CurDir$ & z) & "ARCE.EXE")  ' @063e
    ZooLocation = ((CurDir$ & z) & "ZOO.EXE")  ' @065e
    ListLocation = "Windows NotePad"  ' @067e
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @069c
End Sub

Sub ConfigPrgmLocations(FileNum)  ' desc=6142
    ' PROCENTRY 把计磞瓃  ' @06b1
    Print #1, PkzipLocation ' Print#崩代  ' @06c5
    Print #1, PkunzipLocation ' Print#崩代  ' @06d7
    Print #1, Zip2exeLocation ' Print#崩代  ' @06e9
    Print #1, PkzipfixLocation ' Print#崩代  ' @06fb
    Print #1, LhaLocation ' Print#崩代  ' @070d
    Print #1, ArjLocation ' Print#崩代  ' @071f
    Print #1, ScanLocation ' Print#崩代  ' @0731
    Print #1, VirxLocation ' Print#崩代  ' @0743
    Print #1, ArceLocation ' Print#崩代  ' @0755
    Print #1, ZooLocation ' Print#崩代  ' @0767
    Print #1, ListLocation ' Print#崩代  ' @0779
    CheckName = Dir$(PkzipLocation)  ' @078d
    If (Len(CheckName) <> 0) Then Pkzipfile = True  ' @0799
    CheckName = Dir$(PkunzipLocation)  ' @07b5
    If (Len(CheckName) <> 0) Then Pkunzipfile = True  ' @07c1
    CheckName = Dir$(Zip2exeLocation)  ' @07dd
    If (Len(CheckName) <> 0) Then Zip2exefile = True  ' @07e9
    CheckName = Dir$(PkzipfixLocation)  ' @0805
    If (Len(CheckName) <> 0) Then Pkzipfixfile = True  ' @0811
    CheckName = Dir$(LhaLocation)  ' @082d
    If (Len(CheckName) <> 0) Then Lhafile = True  ' @0839
    CheckName = Dir$(ArjLocation)  ' @0855
    If (Len(CheckName) <> 0) Then Arjfile = True  ' @0861
    CheckName = Dir$(ScanLocation)  ' @087d
    If (Len(CheckName) <> 0) Then Scanfile = True  ' @0889
    CheckName = Dir$(VirxLocation)  ' @08a5
    If (Len(CheckName) <> 0) Then Virxfile = True  ' @08b1
    CheckName = Dir$(ArceLocation)  ' @08cd
    If (Len(CheckName) <> 0) Then Arcefile = True  ' @08d9
    CheckName = Dir$(ZooLocation)  ' @08f5
    If (Len(CheckName) <> 0) Then ZooFile = True  ' @0901
    CheckName = Dir$(ListLocation)  ' @091d
    If (Len(CheckName) <> 0) Then ListFile = True  ' @0929
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0947
End Sub

Sub ExistConfig()  ' desc=2466
    ' PROCENTRY 把计磞瓃  ' @095c
    On Error Resume Next ' 崩代  ' @0968
    oldconfig = 0  ' @096e
    CheckName = Dir$("CONFIG.DAT")  ' @0976
    If (Len(CheckName) <> 0) Then  ' @0990
        FileNum = FreeFile  ' @09a6
        ConfigFile = True  ' @09ae
        Open "config.dat" For mode1 As #FileNum ' Open崩代  ' @09b8
        Print #1, vers ' Print#崩代  ' @09d4
        DoEvents  ' @09e6
        ' End If/Else 夹癘kind35  ' @09f0
    If ((vers >= 2#) And (ConfigFile = True)) Then  ' @09f4
        Open "config.dat" For mode1 As #FileNum ' Open崩代  ' @0a0e
        Print #1, vers ' Print#崩代  ' @0a2a
        ConfigPrgmLocations(FileNum)  ' @0a3c
        Print #1, Viewer ' Print#崩代  ' @0a4e
        ConfigColors(FileNum)  ' @0a60
        Print #1, AutoPause ' Print#崩代  ' @0a72
        DoEvents  ' @0a84
    ElseIf ((vers < 2#) And (ConfigFile = True)) Then  ' @0a8e
        ConfigFile = False  ' @0aac
        "Config.Dat"  ' @0ab6
        ' End If/Else 夹癘kind35  ' @0acc
    x = DoEvents()  ' @0ad0
    If (ConfigFile = False) Then  ' @0ae0
        DfltPrgmLocations()  ' @0af0
        DfltColors()  ' @0af8
        AutoPause = False  ' @0b00
        ' End If/Else 夹癘kind35  ' @0b0a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0b0e
End Sub

Sub ConfigColors(FileNum)  ' desc=6188
    ' PROCENTRY 把计磞瓃  ' @0b23
    For x = 0 To 3  ' @0b39
        Print #1, CRed(x) ' Print#崩代  ' @0b49
        Print #1, CGreen(x) ' Print#崩代  ' @0b61
        Print #1, CBlue(x) ' Print#崩代  ' @0b79
    Next ' セ砰铬 @0b49  ' @0b91
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0b9d
End Sub

Sub DfltColors()  ' desc=6234
    ' PROCENTRY 把计磞瓃  ' @0bb2
    CRed(0) = 255  ' @0bc2
    CGreen(0) = 255  ' @0bd0
    CBlue(0) = 255  ' @0bde
    CRed(1) = 0  ' @0bf0
    CGreen(1) = 128  ' @0bfc
    CBlue(1) = 128  ' @0c0a
    CRed(2) = 255  ' @0c1c
    CGreen(2) = 255  ' @0c2a
    CBlue(2) = 0  ' @0c38
    CRed(3) = 0  ' @0c48
    CGreen(3) = 255  ' @0c54
    CBlue(3) = 255  ' @0c62
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0c70
End Sub

