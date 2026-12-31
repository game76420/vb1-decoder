Attribute VB_Name = "Module4"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/5)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（GLB） ===
    ' ENDPROC  ' @017b

Function Error_Handler(errVal)  ' desc=1424
    ' PROCENTRY 參數描述子  ' @018c
    Const MB_EXCLAIM = 48  ' @01a0
    msgType = MB_EXCLAIM  ' @01ae
    Select Case errVal  ' @01b8
        Case 68  ' @01c2
            Beep()  ' @01d4
            Msg = (("Insert a disk in drive " & Files_Box.DiskDrive.Drive) & " and close the door.")  ' @01e2
        Case 57  ' @0238
            Msg = "Internal disk error."  ' @024a
            msgType = (MB_EXCLAIM + 4)  ' @026c
        Case 61  ' @027a
            Msg = "Disk is full. Continue?"  ' @028c
            msgType = 35  ' @02b2
        Case 64, 52  ' @02bc
            Msg = "That filename is illegal."  ' @02da
        Case 76  ' @0302
            Msg = "That path does not exist."  ' @0314
        Case 54  ' @033c
            Msg = "can not open your file for that access."  ' @034e
        Case 55  ' @0384
            Msg = "This file is already open."  ' @0396
        Case 62  ' @03be
            Msg = "This file has a nonstandard end of file marker."  ' @03d0
            Msg = (Msg & "or an attempt was made to read beyond")  ' @040e
            Msg = (Msg & "the end of the file.")  ' @0448
        Case Else  ' @0470
            Error_Handler = 3  ' @0478
            Exit Function  ' @0480
    End Select  ' @0486
    Response = MsgBox(Msg, msgType, "Disk Error")  ' @048e
    Select Case Response  ' @04b8
        Case 1, 4, 7  ' @04c2
            Error_Handler = 0  ' @04e6
        Case 5  ' @04ee
            Error_Handler = 1  ' @04fe
        Case 2, 3, 6  ' @0506
            Error_Handler = 2  ' @052a
        Case Else  ' @0532
            Error_Handler = 3  ' @053a
    End Select  ' @0542
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @054a
End Function

