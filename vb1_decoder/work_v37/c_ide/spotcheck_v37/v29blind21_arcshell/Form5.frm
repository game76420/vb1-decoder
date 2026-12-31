VERSION 5.00
Begin VB.Form Form5
   Caption         =   "ArcShell Configuration"
   Height          =   4320
   Left            =   2088
   LinkTopic       =   "Form5"
   ScaleMode       =   1
   Top             =   1560
   Width           =   6108
   Begin VB.Label Label1
      Caption         =   "Program to use for .zip files:"
      Height          =   255
      Left            =   240
      TabIndex        =   0
      Top             =   120
      Width           =   2715
   End
   Begin VB.CommandButton Command1
      Caption         =   "Browse"
      Height          =   372
      Left            =   4440
      TabIndex        =   8
      Top             =   360
      Width           =   1092
   End
   Begin VB.TextBox Text1
      Height          =   372
      Left            =   240
      TabIndex        =   1
      Text            =   "pkunzip.exe"
      Top             =   480
      Width           =   3612
   End
   Begin VB.Label Label2
      Caption         =   "Program to use for .arc files:"
      Height          =   255
      Left            =   240
      TabIndex        =   2
      Top             =   1080
      Width           =   2715
   End
   Begin VB.CommandButton Command3
      Caption         =   "Configure"
      Height          =   372
      Left            =   4440
      TabIndex        =   10
      Top             =   1080
      Width           =   1092
   End
   Begin VB.TextBox Text2
      Height          =   372
      Left            =   240
      TabIndex        =   3
      Text            =   "arce.com"
      Top             =   1440
      Width           =   3612
   End
   Begin VB.CommandButton Command2
      Caption         =   "Cancel"
      Height          =   372
      Left            =   4440
      TabIndex        =   9
      Top             =   1800
      Width           =   1092
   End
   Begin VB.Label Label3
      Caption         =   "Program to use for .lzh files:"
      Height          =   255
      Left            =   240
      TabIndex        =   4
      Top             =   2040
      Width           =   2715
   End
   Begin VB.TextBox Text3
      Height          =   372
      Left            =   240
      TabIndex        =   5
      Text            =   "lha.exe"
      Top             =   2400
      Width           =   3612
   End
   Begin VB.CommandButton Command4
      Caption         =   "OK"
      Height          =   372
      Left            =   4440
      TabIndex        =   11
      Top             =   2520
      Width           =   1092
   End
   Begin VB.Label Label4
      Caption         =   "Program to use for .arj files:"
      Height          =   255
      Left            =   240
      TabIndex        =   6
      Top             =   3000
      Width           =   2715
   End
   Begin VB.TextBox Text4
      Height          =   372
      Left            =   240
      TabIndex        =   7
      Text            =   "arj.exe"
      Top             =   3360
      Width           =   3612
   End
End
Attribute VB_Name = "Form5"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form5] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form5] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Form5] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form5] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form5] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てForm5 ===
    Dim Save1 As String  ' @094b
    Dim Save2 As String  ' @095b
    Dim Save3 As String  ' @096b
    Dim Save4 As String  ' @097b

Sub Text1_LostFocus()  ' desc=3196
    ' PROCENTRY 把计磞瓃  ' @099c
    form6.caption = "zip"  ' @09a8
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @09c0
End Sub

Sub Text2_LostFocus()  ' desc=3242
    ' PROCENTRY 把计磞瓃  ' @09d5
    form6.caption = "arc"  ' @09e1
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @09f9
End Sub

Sub Text3_LostFocus()  ' desc=3288
    ' PROCENTRY 把计磞瓃  ' @0a0e
    form6.caption = "lzh"  ' @0a1a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0a32
End Sub

Sub Text4_LostFocus()  ' desc=3334
    ' PROCENTRY 把计磞瓃  ' @0a47
    form6.caption = "arj"  ' @0a53
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0a6b
End Sub

Sub Text1_GotFocus()  ' desc=3380
    ' PROCENTRY 把计磞瓃  ' @0a80
    text1.selstart = 0  ' @0a8c
    text1.sellength = Len(text1.text)  ' @0a9a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0ab2
End Sub

Sub Text2_GotFocus()  ' desc=3426
    ' PROCENTRY 把计磞瓃  ' @0ac7
    text2.selstart = 0  ' @0ad3
    text2.sellength = Len(text2.text)  ' @0ae1
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0af9
End Sub

Sub Text3_GotFocus()  ' desc=3472
    ' PROCENTRY 把计磞瓃  ' @0b0e
    text3.selstart = 0  ' @0b1a
    text3.sellength = Len(text3.text)  ' @0b28
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0b40
End Sub

Sub Text4_GotFocus()  ' desc=3518
    ' PROCENTRY 把计磞瓃  ' @0b55
    text4.selstart = 0  ' @0b61
    text4.sellength = Len(text4.text)  ' @0b6f
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0b87
End Sub

Sub Command1_Click()  ' desc=3564
    ' PROCENTRY 把计磞瓃  ' @0b9c
    form6.file1.pattern = "*.exe;*.com"  ' @0ba8
    form6.dir1.path = "c:\"  ' @0bcc
    form6.Show()  ' @0be8
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0bfa
End Sub

Sub Command2_Click()  ' desc=3610
    ' PROCENTRY 把计磞瓃  ' @0c0f
    text1.text = Prog1  ' @0c1b
    text2.text = Prog2  ' @0c2b
    text3.text = Prog3  ' @0c3b
    text4.text = Prog4  ' @0c4b
    form5.Show/SetFocus ' よ猭 kind24崩代  ' @0c5b
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0c63
End Sub

Sub Form_Load()  ' desc=3656
    ' PROCENTRY 把计磞瓃  ' @0c78
    Prog1 = 256  ' @0c84
    Prog2 = 256  ' @0c92
    Prog3 = 256  ' @0ca0
    Prog4 = 256  ' @0cae
    valid = GetPrivateProfileString("zip", "program", "pkunzip.exe", Prog1, 256, "c:\windows\arcshell.ini")  ' @0cbc
    Prog1 = Left$(Prog1, valid)  ' @0d58
    valid = GetPrivateProfileString("arc", "program", "arce.com", Prog2, 256, "c:\windows\arcshell.ini")  ' @0d6a
    Prog2 = Left$(Prog2, valid)  ' @0e02
    valid = GetPrivateProfileString("lzh", "program", "lha.exe", Prog3, 256, "c:\windows\arcshell.ini")  ' @0e14
    Prog3 = Left$(Prog3, valid)  ' @0eac
    valid = GetPrivateProfileString("arj", "program", "arj.exe", Prog4, 256, "c:\windows\arcshell.ini")  ' @0ebe
    Prog4 = Left$(Prog4, valid)  ' @0f56
    text1.text = Prog1  ' @0f68
    text2.text = Prog2  ' @0f78
    text3.text = Prog3  ' @0f88
    text4.text = Prog4  ' @0f98
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0fa8
End Sub

Sub Command3_Click()  ' desc=3702
    ' PROCENTRY 把计磞瓃  ' @0fbd
    bar("Configuration information specific to each compression program.")  ' @0fc9
    form7.Show(1)  ' @1023
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1035
End Sub

Sub Command4_Click()  ' desc=3748
    ' PROCENTRY 把计磞瓃  ' @104a
    For x = 1 To 4  ' @1056
        Select Case x  ' @1066
            Case 1  ' @1070
                Program = text1.text  ' @1080
                CompType = "zip"  ' @1090
            Case 2  ' @10a2
                Program = text2.text  ' @10b2
                CompType = "arc"  ' @10c2
            Case 3  ' @10d4
                Program = text3.text  ' @10e4
                CompType = "lzh"  ' @10f4
            Case 4  ' @1106
                Program = text4.text  ' @1116
                CompType = "arj"  ' @1126
        End Select  ' @1138
        valid = WritePrivateProfileString(CompType, "program", Program, "c:\windows\arcshell.ini")  ' @1140
    Next ' セ砰铬 @1066  ' @11ae
    form5.Show/SetFocus ' よ猭 kind24崩代  ' @11ba
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @11c2
End Sub

Sub Form_Unload(Cancel)  ' desc=3794
    ' PROCENTRY 把计磞瓃  ' @11d7
    bar("")  ' @11eb
    form1.Method_38() ' よ猭絏崩代  ' @1205
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1215
End Sub

Sub bar(message)  ' desc=3840
    ' PROCENTRY 把计磞瓃  ' @122a
    If (Not (form1.label4.caption = message)) Then  ' @123e
        form1.label4.caption = message  ' @125a
        ' End If/Else 夹癘kind35  ' @126e
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1272
End Sub

