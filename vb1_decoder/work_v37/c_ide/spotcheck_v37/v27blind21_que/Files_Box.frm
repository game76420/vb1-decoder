VERSION 5.00
Begin VB.Form Files_Box
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "The Print Que for Windows"
   BeginProperty Font
      Name            =   "Helv"
      Size            =   8.25
      Charset         =   0   ' [generated]
      Weight          =   400   ' [inferred from flag]
      Underline       =   0
      Italic          =   0
      Strikethrough   =   0
   EndProperty
   Height          =   4080
   Icon            =   "Files_Box.frx":0000
   Left            =   1185
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   1485
   Width           =   8250
   Begin VB.Label Label2
      BackColor       =   &H00C0C0C0&
      Caption         =   "       Select &Drive"
      Height          =   255
      Left            =   240
      TabIndex        =   0
      Top             =   360
      Width           =   1935
   End
   Begin VB.Label Label4
      BackColor       =   &H00C0C0C0&
      Caption         =   "     Select &Files"
      Height          =   255
      Left            =   2520
      TabIndex        =   4
      Top             =   360
      Width           =   1575
   End
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "       Files in &Que"
      Height          =   255
      Left            =   4320
      TabIndex        =   6
      Top             =   360
      Width           =   1695
   End
   Begin VB.CommandButton AddButton
      Caption         =   "&Add"
      Height          =   495
      Left            =   6480
      TabIndex        =   8
      Top             =   360
      Width           =   1215
   End
   Begin VB.DriveListBox DiskDrive
      Height          =   315
      Left            =   240
      TabIndex        =   1
      Top             =   720
      Width           =   1935
   End
   Begin VB.FileListBox FileList
      Height          =   2565
      Left            =   2520
      Pattern         =   "*.doc;*.xls;*.xlc"
      TabIndex        =   5
      Top             =   720
      Width           =   1575
   End
   Begin VB.ListBox Que
      Height          =   1980
      Left            =   4440
      TabIndex        =   7
      Top             =   840
      Width           =   1695
   End
   Begin VB.CommandButton DeleteButton
      Caption         =   "Dele&te"
      Height          =   495
      Left            =   6480
      TabIndex        =   9
      Top             =   1080
      Width           =   1215
   End
   Begin VB.Label Label3
      BackColor       =   &H00C0C0C0&
      Caption         =   "    Select Di&rectory"
      Height          =   255
      Left            =   240
      TabIndex        =   2
      Top             =   1320
      Width           =   1935
   End
   Begin VB.DirListBox DirectoryList
      Height          =   2055
      Left            =   240
      TabIndex        =   3
      Top             =   1680
      Width           =   1935
   End
   Begin VB.CommandButton QueButton
      Caption         =   "&Start Que"
      Height          =   495
      Left            =   6480
      TabIndex        =   10
      Top             =   1800
      Width           =   1215
   End
   Begin VB.CommandButton AboutButton
      BackColor       =   &H00400040&
      Caption         =   "A&bout"
      Height          =   495
      Left            =   6480
      TabIndex        =   11
      Top             =   2520
      Width           =   1215
   End
   Begin VB.Label Label5
      BackColor       =   &H00C0C0C0&
      Caption         =   "   This Program is        Licensed to      ArGin Software"
      Height          =   735
      Left            =   4440
      TabIndex        =   14
      Top             =   3120
      Visible         =   0   'False
      Width           =   1695
   End
   Begin VB.CommandButton ExitButton
      Caption         =   "E&xit"
      Height          =   495
      Left            =   6480
      TabIndex        =   12
      Top             =   3240
      Width           =   1215
   End
   Begin VB.ListBox List1
      BackColor       =   &H00C0C0C0&
      ForeColor       =   &H00C0C0C0&
      Height          =   225
      Left            =   5280
      TabIndex        =   14
      Top             =   4440
      Width           =   135
   End
End
Attribute VB_Name = "Files_Box"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Files_Box] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Files_Box] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

Declare Function GetFocus Lib "User" () As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）
' [declare unresolved] Declare Function FindCaptions Lib "wndfind.dll" (ByVal ? As Integer, ByVal ? As String) As Integer
Declare Function GetActiveWindow Lib "User" () As Integer
' [declare evidence] 名稱/參數名符號表、型別碼/回傳碼記錄內；ByVal=arg flag bit4（推定強證據）；回傳型別=flags 低 nibble（推定強證據）；無 Alias 欄（推定無別名）

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（Files_Box） ===
    ' PROCINIT 模組初始化標記  ' @14c9
    ' Declare 記錄（見 Declare 清單）  ' @14d3
    ' Declare 記錄（見 Declare 清單）  ' @14e5
    ' Declare 記錄（見 Declare 清單）  ' @150d
    Dim Found As Integer  ' @151f

Sub DiskDrive_Change()  ' desc=166
    ' PROCENTRY 參數描述子  ' @1540
    On Error GoTo @1570 ' 推測  ' @154c
    DirectoryList.Path = DiskDrive.Drive  ' @1552
    On Error GoTo 0 ' 推測  ' @1564
    Exit Sub  ' @156a
    Action = Error_Handler(Err)  ' @1576
    Select Case Action  ' @158a
        Case 0  ' @1594
            Err = 0 ' 4a95 錯誤清理（推測）  ' @15a4
        Case 1  ' @15a8
            Resume Next ' 4a8f（推測）  ' @15b8
        Case 2  ' @15bc
            Exit Sub  ' @15cc
        Case Else  ' @15d2
            Err  ' @15da
    End Select  ' @15e0
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @15ea
End Sub

Sub DirectoryList_Change()  ' desc=212
    ' PROCENTRY 參數描述子  ' @15ff
    On Error GoTo @162f ' 推測  ' @160b
    FileList.Path = DirectoryList.Path  ' @1611
    On Error GoTo 0 ' 推測  ' @1623
    Exit Sub  ' @1629
    Action = Error_Handler(Err)  ' @1635
    Select Case Action  ' @1649
        Case 0  ' @1653
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1663
        Case 1  ' @1667
            Resume Next ' 4a8f（推測）  ' @1677
        Case 2  ' @167b
            Exit Sub  ' @168b
        Case Else  ' @1691
            Err  ' @1699
    End Select  ' @169f
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @16a9
End Sub

Sub FileList_DblClick()  ' desc=258
    ' PROCENTRY 參數描述子  ' @16be
    Addlist()  ' @16ca
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @16d2
End Sub

Sub AboutButton_Click()  ' desc=304
    ' PROCENTRY 參數描述子  ' @16e7
    About_Box.Show(1)  ' @16f3
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1705
End Sub

Sub Addlist()  ' desc=350
    ' PROCENTRY 參數描述子  ' @171a
    If (PrintNumber < Version) Then  ' @1726
        On Error GoTo @1904 ' 推測  ' @1738
        Que.Method_4(FileList.FileName) ' 方法碼推測  ' @173e
        If (Right$(DirectoryList.Path, 1) = "\") Then  ' @175a
            PrintFile(PrintNumber) = (DirectoryList.Path + FileList.FileName)  ' @177e
            GoTo @17da  ' @17a0
    Else
        PrintFile(PrintNumber) = ((DirectoryList.Path & "\") & FileList.FileName)  ' @17a6
        ' End If/Else 標記（kind35）  ' @17d6
        PrintNumber = (PrintNumber + 1#)  ' @17da
        On Error GoTo 0 ' 推測  ' @17e8
        GoTo @18fe  ' @17ee
    Else
    Beep()  ' @17f4
    If (Registered = False) Then  ' @1802
        MsgBox((("A Maximum of " & Version) & " files can be put in The Que. Register this software to increase the capacity."))  ' @1814
        GoTo @18fa  ' @189a
    Else
    MsgBox((("A Maximum of " & Version) & " files can be put in The Que."))  ' @18a0
    ' End If/Else 標記（kind35）  ' @18f6
    ' End If/Else 標記（kind35）  ' @18fa
    Exit Sub  ' @18fe
    Action = Error_Handler(Err)  ' @190a
    Select Case Action  ' @191e
        Case 0  ' @1928
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1938
        Case 1  ' @193c
            Resume Next ' 4a8f（推測）  ' @194c
        Case 2  ' @1950
            Exit Sub  ' @1960
        Case Else  ' @1966
            Err  ' @196e
    End Select  ' @1974
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @197e
End Sub

Sub FileList_KeyPress(KeyAscii)  ' desc=396
    ' PROCENTRY 參數描述子  ' @1993
    If (KeyAscii = 13) Then Addlist()  ' @19a7
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @19bd
End Sub

Sub DirectoryList_KeyPress(KeyAscii)  ' desc=442
    ' PROCENTRY 參數描述子  ' @19d2
    If (KeyAscii = 13) Then  ' @19e6
        On Error GoTo @1a2a ' 推測  ' @19f6
        DirectoryList.Path = DirectoryList.List(DirectoryList.ListIndex)  ' @19fc
        On Error GoTo 0 ' 推測  ' @1a1a
        ' End If/Else 標記（kind35）  ' @1a20
    Exit Sub  ' @1a24
    Action = Error_Handler(Err)  ' @1a30
    Select Case Action  ' @1a44
        Case 0  ' @1a4e
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1a5e
        Case 1  ' @1a62
            Resume Next ' 4a8f（推測）  ' @1a72
        Case 2  ' @1a76
            Exit Sub  ' @1a86
        Case Else  ' @1a8c
            Err  ' @1a94
    End Select  ' @1a9a
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1aa4
End Sub

Sub AddButton_Click()  ' desc=488
    ' PROCENTRY 參數描述子  ' @1ab9
    Addlist()  ' @1ac5
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1acd
End Sub

Sub DiskDrive_KeyPress(KeyAscii)  ' desc=534
    ' PROCENTRY 參數描述子  ' @1ae2
    If (KeyAscii = 13) Then  ' @1af6
        On Error GoTo @1b3c ' 推測  ' @1b06
        DiskDrive.Drive = DiskDrive.List(DiskDrive.ListIndex)  ' @1b0c
        ' End If/Else 標記（kind35）  ' @1b2a
    On Error GoTo 0 ' 推測  ' @1b2e
    Exit Sub  ' @1b34
    Action = Error_Handler(Err)  ' @1b42
    Select Case Action  ' @1b56
        Case 0  ' @1b60
            Err = 0 ' 4a95 錯誤清理（推測）  ' @1b70
        Case 1  ' @1b74
            Resume Next ' 4a8f（推測）  ' @1b84
        Case 2  ' @1b88
            Exit Sub  ' @1b98
        Case Else  ' @1b9e
            Err  ' @1ba6
    End Select  ' @1bac
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1bb4
End Sub

Sub QueButton_Click()  ' desc=580
    ' PROCENTRY 參數描述子  ' @1bc9
    If (Registered = False) Then  ' @1bd5
        AddButton.Caption = "This"  ' @1be7
        DeleteButton.Caption = "is an"  ' @1bff
        QueButton.Caption = "Unregistered"  ' @1c19
        AboutButton.Caption = "Version"  ' @1c39
        ExitButton.Caption = ""  ' @1c55
        Worker()  ' @1c69
        AddButton.Caption = "&Add Files"  ' @1c71
        DeleteButton.Caption = "Dele&te Files"  ' @1c8f
        QueButton.Caption = "&Start Que"  ' @1cb1
        AboutButton.Caption = "A&bout"  ' @1ccf
        ExitButton.Caption = "E&xit"  ' @1ce9
        GoTo @1d15  ' @1d03
    Else
    Worker()  ' @1d09
    ' End If/Else 標記（kind35）  ' @1d11
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1d17
End Sub

Sub Worker()  ' desc=626
    ' PROCENTRY 參數描述子  ' @1d2c
    Running = True  ' @1d3a
    On Error GoTo @1f30 ' 推測  ' @1d44
    RuntimeFn_0("Print Manager")  ' @1d4a
    If (Running = True) Then  ' @1d6e
        MsgBox("The Windows Print Manager is running.  If printing is completed close the Print Manager and restart The Que.")  ' @1d7e
        Running = False  ' @1e00
        End ' 1337 清理跳轉（推測）  ' @1e0a
        ' End If/Else 標記（kind35）  ' @1e0e
    On Error GoTo 0 ' 推測  ' @1e12
    WFound = False  ' @1e18
    MSWORD()  ' @1e24
    EFound = False  ' @1e30
    MSEXCEL()  ' @1e3c
    If (EFound = True) Then  ' @1e44
        For I = 0 To Found  ' @1e56
            List1.Method_6(0) ' 方法碼推測  ' @1e68
    Next ' 本體跳回 @1e68  ' @1e7c
        ' End If/Else 標記（kind35）  ' @1e88
    For I = 0 To (PrintNumber - 1#)  ' @1e8e
        Que.Method_6(0) ' 方法碼推測  ' @1ea6
        PrintFile(I) = ""  ' @1eb8
    Next ' 本體跳回 @1ea6  ' @1ecc
    PrintNumber = 0#  ' @1ed8
    Done = 0  ' @1ee0
    Done = MsgBox("The Que has completed your Printing.")  ' @1ee8
    End ' 1337 清理跳轉（推測）  ' @1f24
    Exit Sub  ' @1f28
    Running = False  ' @1f36
    Resume Next ' 4a8f（推測）  ' @1f40
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @1f46
End Sub

