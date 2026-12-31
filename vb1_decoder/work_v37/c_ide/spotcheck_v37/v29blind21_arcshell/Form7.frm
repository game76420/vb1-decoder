VERSION 5.00
Begin VB.Form Form7
   Caption         =   "Details"
   Height          =   1452
   Left            =   2460
   LinkTopic       =   "Form7"
   ScaleMode       =   1
   Top             =   3360
   Width           =   6456
   Begin VB.Frame Frame1
      Caption         =   "Extraction Command"
      Height          =   972
      Left            =   120
      TabIndex        =   0
      Top             =   120
      Width           =   3012
      Begin VB.OptionButton Option1
         Caption         =   "None"
         Height          =   372
         Left            =   120
         TabIndex        =   1
         Top             =   360
         Width           =   732
      End
      Begin VB.OptionButton Option2
         Caption         =   ""
         Height          =   372
         Left            =   1200
         TabIndex        =   2
         Top             =   360
         Width           =   252
      End
      Begin VB.TextBox Text1
         Height          =   372
         Left            =   1560
         TabIndex        =   3
         Top             =   360
         Width           =   1092
      End
   End
   Begin VB.CheckBox Check1
      Caption         =   "Supports destination directory?"
      Height          =   492
      Left            =   3360
      TabIndex        =   4
      Top             =   120
      Width           =   2892
   End
   Begin VB.CommandButton Command1
      Caption         =   "OK"
      Height          =   372
      Left            =   3600
      TabIndex        =   5
      Top             =   840
      Width           =   1092
   End
   Begin VB.CommandButton Command2
      Caption         =   "Cancel"
      Height          =   372
      Left            =   5160
      TabIndex        =   6
      Top             =   840
      Width           =   1092
   End
End
Attribute VB_Name = "Form7"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form7] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form7] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Form7] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form7] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form7] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てForm7 ===
    Dim Cmnd As String  ' @0693
    Dim Dest As String  ' @06a3
    Dim HaveLoaded As Integer  ' @06b3

Sub Option2_Click()  ' desc=4224
    ' PROCENTRY 把计磞瓃  ' @06d4
    text1.enabled = (-1)  ' @06e0
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @06f0
End Sub

Sub Option1_Click()  ' desc=4270
    ' PROCENTRY 把计磞瓃  ' @0705
    text1.enabled = 0  ' @0711
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @071f
End Sub

Sub Command2_Click()  ' desc=4316
    ' PROCENTRY 把计磞瓃  ' @0734
    form7.Show/SetFocus ' よ猭 kind24崩代  ' @0740
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0748
End Sub

Sub Command1_Click()  ' desc=4362
    ' PROCENTRY 把计磞瓃  ' @075d
    CommType = form6.caption  ' @0769
    If option2.value Then  ' @0779
        Cmnd = text1.text  ' @0787
        GoTo @07af  ' @0797
    Else
    Cmnd = ""  ' @079d
    ' End If/Else 夹癘kind35  ' @07ab
    If check1.value Then  ' @07af
        Dest = "yes"  ' @07bd
        GoTo @07e9  ' @07cf
    Else
    Dest = "no"  ' @07d5
    ' End If/Else 夹癘kind35  ' @07e5
    valid = WritePrivateProfileString(CommType, "command", Cmnd, "c:\windows\arcshell.ini")  ' @07e9
    valid = WritePrivateProfileString(CommType, "destdir", Dest, "c:\windows\arcshell.ini")  ' @0857
    form7.Show/SetFocus ' よ猭 kind24崩代  ' @08c5
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @08cd
End Sub

Sub Form_Load()  ' desc=4408
    ' PROCENTRY 把计磞瓃  ' @08e2
    HaveLoaded = 0  ' @08ee
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @08f6
End Sub

Sub proc_4454()  ' desc=4454
    ' PROCENTRY 把计磞瓃  ' @090b
    If (Not (HaveLoaded = 1)) Then  ' @0917
        Cmnd = 256  ' @0927
        Dest = 256  ' @0935
        CommType = form6.caption  ' @0943
        Select Case CommType  ' @0953
            Case "zip"  ' @095d
                DCmnd = ""  ' @0977
            Case "arc"  ' @0985
                DCmnd = ""  ' @099f
            Case "lzh"  ' @09ad
                DCmnd = "e"  ' @09c7
            Case "arj"  ' @09d7
                DCmnd = "e"  ' @09f1
        End Select  ' @0a01
        valid = GetPrivateProfileString(CommType, "destdir", "yes", Dest, 256, "c:\windows\arcshell.ini")  ' @0a09
        Dest = Left$(Dest, valid)  ' @0a91
        valid = GetPrivateProfileString(CommType, "command", DCmnd, Cmnd, 256, "c:\windows\arcshell.ini")  ' @0aa3
        Cmnd = Left$(Cmnd, valid)  ' @0b1f
        If (valid = 0) Then  ' @0b31
            option1.value = 1  ' @0b3f
            GoTo @0b75  ' @0b4d
    Else
        option2.value = 1  ' @0b53
        text1.text = Cmnd  ' @0b61
        ' End If/Else 夹癘kind35  ' @0b71
        If (Dest = "yes") Then  ' @0b75
            check1.value = 1  ' @0b8d
            GoTo @0bb3  ' @0b9b
    Else
        check1.value = 0  ' @0ba1
        ' End If/Else 夹癘kind35  ' @0baf
        HaveLoaded = 1  ' @0bb3
        ' End If/Else 夹癘kind35  ' @0bbb
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0bc1
End Sub

Sub bar(message)  ' desc=4500
    ' PROCENTRY 把计磞瓃  ' @0bd6
    If (Not (form1.label4.caption = message)) Then  ' @0bea
        form1.label4.caption = message  ' @0c06
        ' End If/Else 夹癘kind35  ' @0c1a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0c1e
End Sub

Sub Form_Unload(Cancel)  ' desc=4546
    ' PROCENTRY 把计磞瓃  ' @0c33
    bar("Configure ArcShell to use whatever decompression programs you want.")  ' @0c47
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0ca5
End Sub

