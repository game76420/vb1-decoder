VERSION 5.00
Begin VB.Form Form1
   BackColor       =   &H00FFFFFF&
   Caption         =   "ArcShell"
   BeginProperty Font
      Name            =   "Courier"
      Size            =   9.6
      Charset         =   0   ' [generated]
      Weight          =   700   ' [inferred from flag]
      Underline       =   0
      Italic          =   0
      Strikethrough   =   0
   EndProperty
   ForeColor       =   &H00000000&
   Height          =   4500
   Icon            =   "Form1.frx":0000
   Left            =   1236
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   1956
   Width           =   7380
   Begin VB.Label Label2
      BackColor       =   &H00FFFFFF&
      Caption         =   "Output Path"
      Height          =   252
      Left            =   4560
      TabIndex        =   1
      Top             =   240
      Width           =   1092
   End
   Begin VB.Label Label1
      BackColor       =   &H00FFFFFF&
      Caption         =   "Source File Name"
      Height          =   252
      Left            =   1152
      TabIndex        =   0
      Top             =   288
      Width           =   1572
   End
   Begin VB.Label Label3
      BackColor       =   &H00FFFFFF&
      Caption         =   ""
      Height          =   192
      Left            =   2784
      TabIndex        =   13
      Top             =   480
      Width           =   1020
   End
   Begin VB.DirListBox Dir1
      BackColor       =   &H00FFFFFF&
      Height          =   1944
      Left            =   96
      TabIndex        =   5
      Top             =   672
      Width           =   1836
   End
   Begin VB.FileListBox File1
      BackColor       =   &H00FFFFFF&
      Height          =   1944
      Left            =   1920
      TabIndex        =   4
      Top             =   672
      Width           =   1812
   End
   Begin VB.DirListBox Dir2
      BackColor       =   &H00FFFFFF&
      Height          =   1944
      Left            =   4128
      TabIndex        =   6
      Top             =   672
      Width           =   1812
   End
   Begin VB.OptionButton Option1
      BackColor       =   &H00FFFFFF&
      Caption         =   "ZIP"
      ForeColor       =   &H00000000&
      Height          =   492
      Left            =   6336
      TabIndex        =   7
      Top             =   672
      Width           =   732
   End
   Begin VB.OptionButton Option2
      BackColor       =   &H00FFFFFF&
      Caption         =   "ARC"
      ForeColor       =   &H00000000&
      Height          =   492
      Left            =   6336
      TabIndex        =   9
      Top             =   1248
      Width           =   732
   End
   Begin VB.OptionButton Option3
      BackColor       =   &H00FFFFFF&
      Caption         =   "LZH"
      ForeColor       =   &H00000000&
      Height          =   492
      Left            =   6336
      TabIndex        =   8
      Top             =   1824
      Width           =   684
   End
   Begin VB.OptionButton Option4
      BackColor       =   &H00FFFFFF&
      Caption         =   "ARJ"
      Height          =   492
      Left            =   6336
      TabIndex        =   11
      Top             =   2400
      Width           =   684
   End
   Begin VB.DriveListBox Drive1
      BackColor       =   &H00FFFFFF&
      Height          =   288
      Left            =   96
      TabIndex        =   10
      Top             =   3072
      Width           =   2316
   End
   Begin VB.CommandButton Command1
      Caption         =   "OK"
      Default         =   -1   'True
      Height          =   492
      Left            =   2688
      TabIndex        =   2
      Top             =   3456
      Width           =   1260
   End
   Begin VB.CommandButton Command2
      Caption         =   "Done"
      Height          =   492
      Left            =   4320
      TabIndex        =   3
      Top             =   3456
      Width           =   1212
   End
   Begin VB.Label Label4
      AutoSize        =   -1   'True
      BackColor       =   &H00FFFFFF&
      Caption         =   "Welcome to ArcShell!"
      Height          =   192
      Left            =   96
      TabIndex        =   13
      Top             =   4128
      Width           =   1788
   End
   Begin VB.Menu Menu_File
      Caption         =   "File"
      Index           =   1
      Begin VB.Menu Menu_Configure
         Caption         =   "Configure"
         Index           =   8
      End
      Begin VB.Menu Menu_Line2
         Caption         =   "-"
         Index           =   7
      End
      Begin VB.Menu Menu_Exit
         Caption         =   "Exit"
         Index           =   2
      End
   End
   Begin VB.Menu Menu_Help
      Caption         =   "Help"
      Index           =   4
      Begin VB.Menu Menu_Huh
         Caption         =   "Contents"
         Index           =   5
      End
      Begin VB.Menu Menu_Line
         Caption         =   "-"
         Index           =   6
      End
      Begin VB.Menu Menu_About
         Caption         =   "About"
         Index           =   3
      End
   End
End
Attribute VB_Name = "Form1"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form1] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form1] [structural] prop_43 = 0 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Menu_File] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Menu_Line2] [structural] prop_6 = 255 (separator flag, encoded as Caption "-")
' [Menu_Help] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Menu_Line] [structural] prop_6 = 255 (separator flag, encoded as Caption "-")

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てForm1 ===
    ' PROCENTRY 把计磞瓃  ' @174b
    End ' 1337 睲瞶铬锣崩代  ' @1757
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @175b

Sub File1_DblClick()  ' desc=304
    ' PROCENTRY 把计磞瓃  ' @1770
    If (Command$ = "") Then Command1_Click()  ' @177c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1794
End Sub

Sub Drive1_Change()  ' desc=350
    ' PROCENTRY 把计磞瓃  ' @17a9
    dir1.path = Drive1.Drive  ' @17b5
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @17c7
End Sub

Sub Option2_Click()  ' desc=396
    ' PROCENTRY 把计磞瓃  ' @17dc
    bar("Changing the compression method also changes the file mask.")  ' @17e8
    file1.pattern = "*.arc"  ' @183e
    QuelleExt = "arc"  ' @1858
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @186a
End Sub

Sub Option3_Click()  ' desc=442
    ' PROCENTRY 把计磞瓃  ' @187f
    bar("Changing the compression method also changes the file mask.")  ' @188b
    file1.pattern = "*.lzh"  ' @18e1
    QuelleExt = "lzh"  ' @18fb
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @190d
End Sub

Sub Option4_Click()  ' desc=488
    ' PROCENTRY 把计磞瓃  ' @1922
    bar("Changing the compression method also changes the file mask.")  ' @192e
    file1.pattern = "*.arj"  ' @1984
    QuelleExt = "arj"  ' @199e
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @19b0
End Sub

Sub Option1_Click()  ' desc=534
    ' PROCENTRY 把计磞瓃  ' @19c5
    bar("Changing the compression method also changes the file mask.")  ' @19d1
    file1.pattern = "*.zip"  ' @1a27
    QuelleExt = "zip"  ' @1a41
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1a53
End Sub

Sub Menu_Exit_Click(Index)  ' desc=580
    ' PROCENTRY 把计磞瓃  ' @1a68
    End ' 1337 睲瞶铬锣崩代  ' @1a7c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1a80
End Sub

Sub Menu_About_Click(Index)  ' desc=626
    ' PROCENTRY 把计磞瓃  ' @1a95
    bar("Please register ArcShell!")  ' @1aa9
    form2.Show(1)  ' @1add
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1aef
End Sub

Sub File1_Click()  ' desc=672
    ' PROCENTRY 把计磞瓃  ' @1b04
    bar("Select input file.")  ' @1b10
    File = ((dir1.path & "\") & file1.filename)  ' @1b3c
    If (dir1.path = "c:\") Then  ' @1b64
        File = (dir1.path + file1.filename)  ' @1b82
        ' End If/Else 夹癘kind35  ' @1b9c
    If (dir1.path = "a:\") Then  ' @1ba0
        File = (dir1.path + file1.filename)  ' @1bbe
        ' End If/Else 夹癘kind35  ' @1bd8
    If (dir1.path = "b:\") Then  ' @1bdc
        File = (dir1.path + file1.filename)  ' @1bfa
        ' End If/Else 夹癘kind35  ' @1c14
    FilSize = FileSize(File)  ' @1c18
    label3.caption = FilSize  ' @1c2a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1c3a
End Sub

Sub Form_Click()  ' desc=718
    ' PROCENTRY 把计磞瓃  ' @1c4f
    bar("Just clicking on the background doesn't do much.")  ' @1c5b
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1ca5
End Sub

Sub Label1_Click()  ' desc=764
    ' PROCENTRY 把计磞瓃  ' @1cba
    bar("Clicking on the labels is not very productive.")  ' @1cc6
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1d0e
End Sub

Sub Label2_Click()  ' desc=810
    ' PROCENTRY 把计磞瓃  ' @1d23
    bar("Clicking on the labels is not very productive.")  ' @1d2f
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1d77
End Sub

Sub Label4_Click()  ' desc=856
    ' PROCENTRY 把计磞瓃  ' @1d8c
    bar("Clicking on the labels is not very productive.")  ' @1d98
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1de0
End Sub

Sub Dir1_Click()  ' desc=902
    ' PROCENTRY 把计磞瓃  ' @1df5
    bar("Move through directory structure to locate source file.")  ' @1e01
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1e53
End Sub

Sub Dir2_Click()  ' desc=948
    ' PROCENTRY 把计磞瓃  ' @1e68
    bar("Move through the directory structure to find destination directory.")  ' @1e74
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1ed2
End Sub

Sub Label3_Click()  ' desc=994
    ' PROCENTRY 把计磞瓃  ' @1ee7
    If (Not (label3.caption = "")) Then  ' @1ef3
        bar("This is the size of the input file (in bytes).")  ' @1f0f
        GoTo @1fbb  ' @1f57
    Else
    bar("When you get around to selecting a file, its size will go here.")  ' @1f5d
    ' End If/Else 夹癘kind35  ' @1fb7
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1fbb
End Sub

Sub File1_PatternChange()  ' desc=1040
    ' PROCENTRY 把计磞瓃  ' @1fd0
    label3.caption = ""  ' @1fdc
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1ff0
End Sub

Sub launch(fil)  ' desc=1086
    ' PROCENTRY 把计磞瓃  ' @2005
    Cmnd = 256  ' @2019
    If option1.value Then  ' @2027
        valid = GetPrivateProfileString("zip", "command", "", Cmnd, 256, "c:\windows\arcshell.ini")  ' @2035
        If (Not (valid = 0)) Then  ' @20c5
            Cmnd = Left$(Cmnd, valid)  ' @20d5
            fil  ' @20e7
            GoTo @2137  ' @2113
    Else
        fil  ' @2119
        ' End If/Else 夹癘kind35  ' @2133
        GoTo @2493  ' @2137
        ' End If/Else 夹癘kind35  ' @213d
    If option2.value Then  ' @2141
        valid = GetPrivateProfileString("arc", "command", "", Cmnd, 256, "c:\windows\arcshell.ini")  ' @214f
        If (Not (valid = 0)) Then  ' @21df
            Cmnd = Left$(Cmnd, valid)  ' @21ef
            fil  ' @2201
            GoTo @2251  ' @222d
    Else
        fil  ' @2233
        ' End If/Else 夹癘kind35  ' @224d
        GoTo @2493  ' @2251
        ' End If/Else 夹癘kind35  ' @2257
    If option3.value Then  ' @225b
        valid = GetPrivateProfileString("lzh", "command", "e", Cmnd, 256, "c:\windows\arcshell.ini")  ' @2269
        If (Not (valid = 0)) Then  ' @22fb
            Cmnd = Left$(Cmnd, valid)  ' @230b
            fil  ' @231d
            GoTo @236d  ' @2349
    Else
        fil  ' @234f
        ' End If/Else 夹癘kind35  ' @2369
        GoTo @2493  ' @236d
        ' End If/Else 夹癘kind35  ' @2373
    If option4.value Then  ' @2377
        valid = GetPrivateProfileString("arj", "command", "e", Cmnd, 256, "c:\windows\arcshell.ini")  ' @2385
        If (Not (valid = 0)) Then  ' @2417
            Cmnd = Left$(Cmnd, valid)  ' @2427
            fil  ' @2439
            GoTo @2489  ' @2465
    Else
        fil  ' @246b
        ' End If/Else 夹癘kind35  ' @2485
        GoTo @2493  ' @2489
    Label_248f:
    ' End If/Else 夹癘kind35  ' @248f
    success = RuntimeFn_9(fil, 7)  ' @2499
    If success Then  ' @24af
        bar("Successfully launched un-archiving program.")  ' @24b9
        GoTo @2579  ' @24ff
    Else
    bar("Error launching un-archiving program.  Do you have the right one?  Is it in your path?")  ' @2505
    ' End If/Else 夹癘kind35  ' @2575
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @2579
End Sub

Sub Option1_DblClick()  ' desc=1132
    ' PROCENTRY 把计磞瓃  ' @258e
    file1.filename = ""  ' @259a
    file1.pattern = "*.zip"  ' @25ae
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @25c8
End Sub

Sub Option2_DblClick()  ' desc=1178
    ' PROCENTRY 把计磞瓃  ' @25dd
    file1.filename = ""  ' @25e9
    file1.pattern = "*.arc"  ' @25fd
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @2617
End Sub

Sub Option3_DblClick()  ' desc=1224
    ' PROCENTRY 把计磞瓃  ' @262c
    file1.filename = ""  ' @2638
    file1.pattern = "*.lzh"  ' @264c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @2666
End Sub

Sub Option4_DblClick()  ' desc=1270
    ' PROCENTRY 把计磞瓃  ' @267b
    file1.filename = ""  ' @2687
    file1.pattern = "*.arj"  ' @269b
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @26b5
End Sub

Sub Menu_Huh_Click(Index)  ' desc=1316
    ' PROCENTRY 把计磞瓃  ' @26ca
    If (form3.windowstate = 1) Then  ' @26de
        form3.windowstate = 0  ' @26f2
        Exit Sub  ' @2700
        ' End If/Else 夹癘kind35  ' @2706
    bar("Click on a topic, or press Done.")  ' @270a
    form3.Show()  ' @2744
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @2756
End Sub

Function FileSize(File)  ' desc=1362
    ' PROCENTRY 把计磞瓃  ' @276b
    Open File For mode1 As #1 ' Open崩代  ' @277f
    FlSize = LOF(1)  ' @278d
    DoEvents  ' @2797
    FilSize = FlSize  ' @279f
    FileSize = FilSize  ' @27ab
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @27b5
End Function

Sub Menu_Configure_Click(Index)  ' desc=1408
    ' PROCENTRY 把计磞瓃  ' @27ca
    bar("Configure ArcShell to use whatever decompression programs you want.")  ' @27de
    form5.Show()  ' @283c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @284e
End Sub

Sub Form_Unload(Cancel)  ' desc=1454
    ' PROCENTRY 把计磞瓃  ' @2863
    End ' 1337 睲瞶铬锣崩代  ' @2877
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @287b
End Sub

Sub bar(message)  ' desc=1500
    ' PROCENTRY 把计磞瓃  ' @2890
    If (Not (form1.label4.caption = message)) Then  ' @28a4
        form1.label4.caption = message  ' @28c0
        ' End If/Else 夹癘kind35  ' @28d4
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @28d8
End Sub

