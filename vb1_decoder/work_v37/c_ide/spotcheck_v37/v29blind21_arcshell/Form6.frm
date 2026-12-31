VERSION 5.00
Begin VB.Form Form6
   BorderStyle     =   3
   Caption         =   "CommDlg Approximation"
   Height          =   4224
   Left            =   1740
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2328
   Width           =   7860
   Begin VB.Label Label2
      Caption         =   "Directories:"
      Height          =   252
      Left            =   3360
      TabIndex        =   2
      Top             =   240
      Width           =   972
   End
   Begin VB.CommandButton Command1
      Caption         =   "OK"
      Height          =   372
      Left            =   6360
      TabIndex        =   6
      Top             =   240
      Width           =   1212
   End
   Begin VB.Label Label1
      Caption         =   "Filename:"
      Height          =   252
      Left            =   240
      TabIndex        =   8
      Top             =   720
      Width           =   852
   End
   Begin VB.Label Label3
      Caption         =   "c:\windows"
      Height          =   255
      Left            =   3360
      TabIndex        =   3
      Top             =   720
      Width           =   2655
   End
   Begin VB.CommandButton Command2
      Caption         =   "Cancel"
      Height          =   372
      Left            =   6360
      TabIndex        =   7
      Top             =   840
      Width           =   1212
   End
   Begin VB.FileListBox File1
      Height          =   1944
      Left            =   240
      Pattern         =   "*.exe;*.com"
      TabIndex        =   1
      Top             =   1080
      Width           =   2652
   End
   Begin VB.DirListBox Dir1
      Height          =   1932
      Left            =   3360
      TabIndex        =   0
      Top             =   1080
      Width           =   2652
   End
   Begin VB.Label Label5
      Caption         =   "Drives:"
      Height          =   252
      Left            =   3360
      TabIndex        =   5
      Top             =   3240
      Width           =   612
   End
   Begin VB.DriveListBox Drive1
      Height          =   288
      Left            =   3360
      TabIndex        =   4
      Top             =   3600
      Width           =   2652
   End
End
Attribute VB_Name = "Form6"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form6] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form6] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Form6] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form6] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form6] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てForm6 ===
    ' ENDPROC  ' @0686

Sub Dir1_Change()  ' desc=3940
    ' PROCENTRY 把计磞瓃  ' @0697
    file1.path = dir1.path  ' @06a3
    label3.caption = dir1.path  ' @06b5
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @06c7
End Sub

Sub Drive1_Change()  ' desc=3986
    ' PROCENTRY 把计磞瓃  ' @06dc
    dir1.path = drive1.drive  ' @06e8
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @06fa
End Sub

Sub Command1_Click()  ' desc=4032
    ' PROCENTRY 把计磞瓃  ' @070f
    Select Case form6.caption  ' @071b
        Case "zip"  ' @0729
            form5.text1.text = ((dir1.path & "\") & file1.filename)  ' @0745
        Case "arc"  ' @0777
            form5.text2.text = ((dir1.path & "\") & file1.filename)  ' @0793
        Case "lzh"  ' @07c5
            form5.text3.text = ((dir1.path & "\") & file1.filename)  ' @07e1
        Case "arj"  ' @0813
            form5.text4.text = ((dir1.path & "\") & file1.filename)  ' @082f
    End Select  ' @0861
    form6.Show/SetFocus ' よ猭 kind24崩代  ' @0869
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0871
End Sub

Sub Command2_Click()  ' desc=4078
    ' PROCENTRY 把计磞瓃  ' @0886
    form6.Show/SetFocus ' よ猭 kind24崩代  ' @0892
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @089a
End Sub

Sub File1_DblClick()  ' desc=4124
    ' PROCENTRY 把计磞瓃  ' @08af
    Command1_Click()  ' @08bb
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @08c3
End Sub

