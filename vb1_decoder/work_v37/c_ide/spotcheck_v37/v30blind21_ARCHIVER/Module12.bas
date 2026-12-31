Attribute VB_Name = "Module12"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/13)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（GLB） ===
    Dim SelectFile As Integer  ' @0d66
    Dim LzhHsz As Static/Currency  ' @0d76
    Dim LzhNsz As Long  ' @0d88
    Dim LzhFnl As Static/Currency  ' @0d98
    ' ENDPROC  ' @0daa

Sub Arj_Head()  ' desc=3548
    ' PROCENTRY 參數描述子  ' @0dbd
    On Error GoTo @1009 ' 推測  ' @0dc9
    FileCount = 0  ' @0dcf
    FileNum1 = FreeFile  ' @0dd7
    Open SelectedFile For mode32 As #FileNum1 ' Open（推測）  ' @0ddf
    FileNum2 = FreeFile  ' @0def
    Open "temp.dat" For mode2 As #FileNum2 ' Open（推測）  ' @0df7
    x  ' @0e15
    If EOF(FileNum1) Then  ' @0e1d
        HeaderID  ' @0e29
        If (HeaderID = "EA60") Then  ' @0e3d
            BasicHeader  ' @0e57
            If (BasicHeader <= 0) Then  ' @0e6f
                Exit Do  ' @0e7d
                ' End If/Else 標記（kind35）  ' @0e83
            FirstHeader = " "  ' @0e87
            FirstHeader  ' @0e9d
            FileSpecPos  ' @0eb5
            File_Name = " "  ' @0ed1
            File_Name  ' @0eef
            If (x > 1#) Then  ' @0f11
                x  ' @0f1f
                x  ' @0f31
                File_Name = Right$(File_Name, 12)  ' @0f45
                y = InStr(File_Name, Chr$(0))  ' @0f59
                File_Name = Left$(File_Name, y)  ' @0f6b
                x  ' @0f7d
                If (Len(File_Name) > 0) Then  ' @0f8f
                    FileCount = (FileCount + 1)  ' @0fa3
                    Close/Input# 段 ['FileNum2', 'File_Name'] ' 檔案敘述（推測）  ' @0fb1
                    ' End If/Else 標記（kind35）  ' @0fc5
                    ' End If/Else 標記（kind35）  ' @0fc9
                ' End If/Else 標記（kind35）  ' @0fcd
        x  ' @0fd1
        Loop  ' @0fdf
    DoEvents  ' @0fe5
    DoEvents  ' @0fef
    On Error GoTo 0 ' 推測  ' @0ff9
    Exit Sub  ' @0fff
    Action = FileErrors(Err)  ' @100f
    Select Case Action  ' @1023
        Case 0  ' @102d
            Err = 0 ' 4a95 錯誤清理（推測）  ' @103d
        Case 1  ' @1041
            Resume Next ' 4a8f（推測）  ' @1051
        Case 2  ' @1055
            Exit Sub  ' @1065
        Case Else  ' @106b
            Err  ' @1073
    End Select  ' @1079
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1081
End Sub

Sub FileInfo()  ' desc=5766
    ' PROCENTRY 參數描述子  ' @1096
    If (Right$(SelectedFile, 3) = "zip") Then  ' @10a2
        If (Pkunzipfile = False) Then  ' @10c0
            File = "PKUNZIP.EXE"  ' @10d0
            NoFile()  ' @10ea
            GoTo @113c  ' @10f2
    Else
        a = ((((PkunzipLocation & " ") & SelectedFile) & " -v ") & ">> temp.dat")  ' @10f8
        ' End If/Else 標記（kind35）  ' @1138
    ElseIf (Right$(SelectedFile, 3) = "lzh") Then  ' @113c
        If (Lhafile = False) Then  ' @115e
            File = "LHA.EXE"  ' @116e
            NoFile()  ' @1184
            GoTo @11ca  ' @118c
    Else
        a = (((LhaLocation & " l ") & SelectedFile) & " >> temp.dat")  ' @1192
        ' End If/Else 標記（kind35）  ' @11c6
    ElseIf (Right$(SelectedFile, 3) = "arj") Then  ' @11ca
        If (Arjfile = False) Then  ' @11ec
            File = "ARJ.EXE"  ' @11fc
            NoFile()  ' @1212
            GoTo @1258  ' @121a
    Else
        a = (((ArjLocation & " l ") & SelectedFile) & " >> temp.dat")  ' @1220
        ' End If/Else 標記（kind35）  ' @1254
        ' End If/Else 標記（kind35）  ' @1258
    On Error GoTo @12c2 ' 推測  ' @125c
    FileNum = FreeFile  ' @1262
    Open "arch.bat" For mode8 As #FileNum ' Open（推測）  ' @126a
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @1284
    DoEvents  ' @1298
    On Error GoTo 0 ' 推測  ' @12a2
    x = DoEvents()  ' @12a8
    Exit Sub  ' @12b8
    Action = FileErrors(Err)  ' @12c8
    Select Case Action  ' @12dc
        Case 0  ' @12e6
            Err = 0 ' 4a95 錯誤清理（推測）  ' @12f6
        Case 1  ' @12fa
            Resume Next ' 4a8f（推測）  ' @130a
        Case 2  ' @130e
            Exit Sub  ' @131e
        Case Else  ' @1324
            Err  ' @132c
    End Select  ' @1332
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @133a
End Sub

Sub Decompress()  ' desc=5812
    ' PROCENTRY 參數描述子  ' @134f
    On Error GoTo @166d ' 推測  ' @135b
    FileNum = FreeFile  ' @1363
    Open "detail.bat" For mode2 As #FileNum ' Open（推測）  ' @136b
    DoEvents  ' @1387
    (CurDir$ & "\work\*.*")  ' @1391
    (CurDir$ & "\work")  ' @13ab
    If (Right$(SelectedFile, 3) = "zip") Then  ' @13c1
        If (Pkunzipfile = False) Then  ' @13df
            File = "PKUNZIP.EXE"  ' @13ef
            NoFile()  ' @1409
            GoTo @1455  ' @1411
    Else
        a = (((((PkunzipLocation & " ") & UnZipSwitchOptions) & SelectedFile) & " \work\ ") & ArchiveSelectFileName)  ' @1417
        ' End If/Else 標記（kind35）  ' @1451
    ElseIf (Right$(SelectedFile, 3) = "lzh") Then  ' @1455
        If (Lhafile = False) Then  ' @1477
            File = "LHA.EXE"  ' @1487
            NoFile()  ' @149d
            GoTo @14e5  ' @14a5
    Else
        a = ((((LhaLocation & " e ") & SelectedFile) & " \work\ ") & ArchiveSelectFileName)  ' @14ab
        ' End If/Else 標記（kind35）  ' @14e1
    ElseIf (Right$(SelectedFile, 3) = "arj") Then  ' @14e5
        If (Lhafile = False) Then  ' @1507
            File = "ARJ.EXE"  ' @1517
            NoFile()  ' @152d
            GoTo @1585  ' @1535
    Else
        x = DoEvents()  ' @153b
        a = ((((ArjLocation & " e ") & SelectedFile) & " \work\ ") & ArchiveSelectFileName)  ' @154b
        ' End If/Else 標記（kind35）  ' @1581
        ' End If/Else 標記（kind35）  ' @1585
    FileNum = FreeFile  ' @158b
    Open "detail.bat" For mode8 As #FileNum ' Open（推測）  ' @1593
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @15af
    DoEvents  ' @15c3
    x = DoEvents()  ' @15cd
    VirusCheck()  ' @15df
    x = DoEvents()  ' @15e7
    ShellRoutine("detail.bat")  ' @15fb
    (CurDir$ & "\work\*.*")  ' @1621
    ViewerShell("temp.dat")  ' @163b
    On Error GoTo 0 ' 推測  ' @165d
    Exit Sub  ' @1663
    Action = FileErrors(Err)  ' @1673
    Select Case Action  ' @1687
        Case 0  ' @1691
            Err = 0 ' 4a95 錯誤清理（推測）  ' @16a1
        Case 1  ' @16a5
            Resume Next ' 4a8f（推測）  ' @16b5
        Case 2  ' @16b9
            Exit Sub  ' @16c9
        Case Else  ' @16cf
            Err  ' @16d7
    End Select  ' @16dd
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @16e5
End Sub

Sub NoFile()  ' desc=5858
    ' PROCENTRY 參數描述子  ' @16fa
    Msg = (("The file " & File) & " can not be found.  ")  ' @1706
    Msg = (Msg & "Because of this, Archiver is unable ")  ' @1742
    Msg = (Msg & "to the complete the procedure attempted.  ")  ' @177a
    Msg = (((Msg & "Please verify ") & File) & " is in the ")  ' @17b8
    Msg = (Msg & "ARCHIVER directory.")  ' @17f6
    MsgBox(Msg, 32, "Where's the File?")  ' @181e
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @184e
End Sub

Sub VirusCheck()  ' desc=5904
    ' PROCENTRY 參數描述子  ' @1863
    If (VirusSwitch = 1) Then  ' @1871
        If (Scanfile = False) Then  ' @187f
            File = "SCAN.EXE"  ' @188f
            NoFile()  ' @18a5
            GoTo @18d1  ' @18ad
    Else
        a = ((ScanLocation & " ") & CurDir$)  ' @18b3
        ' End If/Else 標記（kind35）  ' @18cd
    ElseIf (VirusSwitch = 2) Then  ' @18d1
        If (Virxfile = False) Then  ' @18e3
            File = "VIRX.EXE"  ' @18f3
            NoFile()  ' @1909
            GoTo @1935  ' @1911
    Else
        a = ((VirxLocation & " ") & CurDir$)  ' @1917
        ' End If/Else 標記（kind35）  ' @1931
        ' End If/Else 標記（kind35）  ' @1935
    x = DoEvents()  ' @193b
    On Error GoTo @19b3 ' 推測  ' @194b
    FileNum = FreeFile  ' @1951
    Open "detail.bat" For mode8 As #FileNum ' Open（推測）  ' @1959
    Close/Input# 段 ['FileNum', 'a'] ' 檔案敘述（推測）  ' @1975
    DoEvents  ' @1989
    On Error GoTo 0 ' 推測  ' @1993
    x = DoEvents()  ' @1999
    Exit Sub  ' @19a9
    Action = FileErrors(Err)  ' @19b9
    Select Case Action  ' @19cd
        Case 0  ' @19d7
            Err = 0 ' 4a95 錯誤清理（推測）  ' @19e7
        Case 1  ' @19eb
            Resume Next ' 4a8f（推測）  ' @19fb
        Case 2  ' @19ff
            Exit Sub  ' @1a0f
        Case Else  ' @1a15
            Err  ' @1a1d
    End Select  ' @1a23
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1a2b
End Sub

Sub ArchInfo()  ' desc=2650
    ' PROCENTRY 參數描述子  ' @1a40
    On Error GoTo @1b1e ' 推測  ' @1a4c
    If (NoSelected > 0) Then  ' @1a52
        SelectFile = FreeFile  ' @1a62
        Open "Selected.Dat" For mode1 As #SelectFile ' Open（推測）  ' @1a6a
        If EOF(SelectFile) Then  ' @1a88
            Print #1, SelectedFile ' Print#（推測）  ' @1a94
            FileInfo()  ' @1aa6
            Loop  ' @1aae
        AutoPauseRoutine()  ' @1ab4
        ShellRoutine("arch.bat")  ' @1abc
        DoEvents  ' @1ade
        ViewerShell("temp.dat")  ' @1ae8
        ' End If/Else 標記（kind35）  ' @1b0a
    On Error GoTo 0 ' 推測  ' @1b0e
    Exit Sub  ' @1b14
    Action = FileErrors(Err)  ' @1b24
    Select Case Action  ' @1b38
        Case 0  ' @1b42
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1b52
        Case 1  ' @1b56
            Resume Next ' 4a8f（推測）  ' @1b66
        Case 2  ' @1b6a
            Exit Sub  ' @1b7a
        Case Else  ' @1b80
            Err  ' @1b88
    End Select  ' @1b8e
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1b96
End Sub

Sub ViewPrint()  ' desc=5950
    ' PROCENTRY 參數描述子  ' @1bab
    On Error GoTo @1e7f ' 推測  ' @1bb7
    ArchiveSelect.Show(1)  ' @1bbd
    If ((TooLong = False) And (CancelFlag = False)) Then  ' @1bcf
        Decompress()  ' @1beb
        x = DoEvents()  ' @1bf3
        ViewerShell("temp.dat")  ' @1c03
        If (TooLong = False) Then  ' @1c27
            CheckName = Dir$(ArchiveSelectFileName)  ' @1c37
            If (Len(CheckName) <> 0) Then  ' @1c43
                Dir$(CheckName)  ' @1c57
                ' End If/Else 標記（kind35）  ' @1c61
                ' End If/Else 標記（kind35）  ' @1c65
            ' End If/Else 標記（kind35）  ' @1c69
    If (TooLong = True) Then  ' @1c6d
        Msg = "ARCHIVER is unable to determine the file type "  ' @1c7d
        Msg = (Msg & "of the file you requested to VIEW.  This ")  ' @1cb9
        Msg = (Msg & "could be caused by file encryption or the inclusion of path ")  ' @1cf7
        Msg = (Msg & "names in the archive.  If the Archive Info option ")  ' @1d47
        Msg = (Msg & "shows an unusual path name, this is the reason. ARCHIVER ")  ' @1d8d
        Msg = (Msg & "is unable to View or Print files of this type.")  ' @1ddb
        MsgBox(Msg, 32, "Unidentified File Type")  ' @1e1d
        TooLong = False  ' @1e51
        ' End If/Else 標記（kind35）  ' @1e5b
    x = DoEvents()  ' @1e5f
    On Error GoTo 0 ' 推測  ' @1e6f
    Exit Sub  ' @1e75
    Action = FileErrors(Err)  ' @1e85
    Select Case Action  ' @1e99
        Case 0  ' @1ea3
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1eb3
        Case 1  ' @1eb7
            Resume Next ' 4a8f（推測）  ' @1ec7
        Case 2  ' @1ecb
            Exit Sub  ' @1edb
        Case Else  ' @1ee1
            Err  ' @1ee9
    End Select  ' @1eef
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1ef7
End Sub

Sub Zip_Head()  ' desc=3456
    ' PROCENTRY 參數描述子  ' @1f0c
    On Error GoTo @20be ' 推測  ' @1f18
    FileNum1 = FreeFile  ' @1f1e
    Open SelectedFile For mode32 As #FileNum1 ' Open（推測）  ' @1f26
    FileNum2 = FreeFile  ' @1f36
    Open "temp.dat" For mode2 As #FileNum2 ' Open（推測）  ' @1f3e
    FileCount = 0  ' @1f5a
    length  ' @1f62
    x  ' @1f70
    If (x >= length) Then  ' @1f78
        Signature1  ' @1f88
        Signature2  ' @1f9e
        If ((Signature2 = 1027) And (Signature1 = 19280)) Then  ' @1fb8
            (x + 18)  ' @1fd4
            size  ' @1ff2
            File_Name = " "  ' @2010
            File_Name  ' @2028
            Close/Input# 段 ['FileNum2', 'File_Name'] ' 檔案敘述（推測）  ' @2046
            FileCount = (FileCount + 1)  ' @205a
            x  ' @2068
            ' End If/Else 標記（kind35）  ' @2082
        x  ' @2086
        Loop  ' @2094
    DoEvents  ' @209a
    DoEvents  ' @20a4
    On Error GoTo 0 ' 推測  ' @20ae
    Exit Sub  ' @20b4
    Action = FileErrors(Err)  ' @20c4
    Select Case Action  ' @20d8
        Case 0  ' @20e2
            Err = 0 ' 4a95 錯誤清理（推測）  ' @20f2
        Case 1  ' @20f6
            Resume Next ' 4a8f（推測）  ' @2106
        Case 2  ' @210a
            Exit Sub  ' @211a
        Case Else  ' @2120
            Err  ' @2128
    End Select  ' @212e
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2136
End Sub

Sub Lha_Head()  ' desc=3502
    ' PROCENTRY 參數描述子  ' @214b
    On Error GoTo @22b9 ' 推測  ' @2157
    FileCount = 0  ' @215d
    x  ' @2165
    FileNum1 = FreeFile  ' @216d
    Open SelectedFile For mode32 As #FileNum1 ' Open（推測）  ' @2175
    FileNum2 = FreeFile  ' @2185
    Open "temp.dat" For mode2 As #FileNum2 ' Open（推測）  ' @218d
    length  ' @21a9
    If (x >= length) Then  ' @21b7
        x  ' @21c7
        LzhNsz  ' @21dd
        (x + 21)  ' @21f7
        File_Name = " "  ' @2215
        File_Name  ' @222f
        FileCount = (FileCount + 1)  ' @224d
        Close/Input# 段 ['FileNum2', 'File_Name'] ' 檔案敘述（推測）  ' @225b
        x  ' @226f
        Loop  ' @228f
    DoEvents  ' @2295
    DoEvents  ' @229f
    On Error GoTo 0 ' 推測  ' @22a9
    Exit Sub  ' @22af
    Action = FileErrors(Err)  ' @22bf
    Select Case Action  ' @22d3
        Case 0  ' @22dd
            Err = 0 ' 4a95 錯誤清理（推測）  ' @22ed
        Case 1  ' @22f1
            Resume Next ' 4a8f（推測）  ' @2301
        Case 2  ' @2305
            Exit Sub  ' @2315
        Case Else  ' @231b
            Err  ' @2323
    End Select  ' @2329
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2331
End Sub

Function FileErrors(errVal)  ' desc=5996
    ' PROCENTRY 參數描述子  ' @2346
    MsgType = MB_EXCLAIM  ' @2360
    Select Case errVal  ' @236a
        Case Err_DeviceUnavailable  ' @2374
            Msg = "That device appears unavailable - try again?"  ' @2386
            MsgType = (MB_EXPLAIN + 37)  ' @23c0
        Case Err_DiskNotready  ' @23d4
            Msg = "Insert a disk into the drive and close the door."  ' @23e6
        Case Err_DeviceIO  ' @2424
            Msg = "Internal disk error."  ' @2436
            MsgType = (MB_EXCLAIM + 4)  ' @2458
        Case Err_DiskFull  ' @2466
            Msg = "Disk is full. Continue?"  ' @2478
            MsgType = 35  ' @249e
        Case Err_BadFilename, Err_BadFilenameOrNumber  ' @24a8
            Msg = "That filename is illegal."  ' @24c6
        Case Err_PathDoesNotExist  ' @24ee
            Msg = "That path does not exist."  ' @2500
        Case Err_BadFileMode  ' @2528
            Msg = "Can not open the file for that type of access."  ' @253a
        Case Err_FileAlreadyOpen  ' @2576
            Msg = "This file is already open."  ' @2588
        Case Err_InputPastEndOfFile  ' @25b0
            Msg = "This file has a non-standard end-of-file marker, "  ' @25c2
            Msg = (Msg & "or an attempt was made to read beyond ")  ' @2602
            Msg = (Msg & "the end-of-file marker.")  ' @263c
        Case Else  ' @2668
            FileErrors = 3  ' @2670
            Exit Function  ' @2678
    End Select  ' @267e
    response = MsgBox(Msg, MsgType, "ARCHIVER Error")  ' @2686
    Select Case response  ' @26b4
        Case 1, 4  ' @26be
            FileErrors = 0  ' @26d8
        Case 5  ' @26e0
            FileErrors = 1  ' @26f0
        Case 2, 3  ' @26f8
            FileErrors = 2  ' @2712
        Case Else  ' @271a
            FileErrors = 3  ' @2722
    End Select  ' @272a
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @2732
End Function

