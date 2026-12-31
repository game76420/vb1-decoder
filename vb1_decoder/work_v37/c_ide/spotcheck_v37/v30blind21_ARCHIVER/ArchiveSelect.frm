VERSION 5.00
Begin VB.Form ArchiveSelect
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   ""
   ControlBox      =   0   'False
   Height          =   3135
   Left            =   2745
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1725
   Width           =   4620
   Begin VB.ListBox List1
      ForeColor       =   &H00C00000&
      Height          =   2955
      Left            =   120
      TabIndex        =   0
      Top             =   120
      Width           =   1815
   End
   Begin VB.Label Label1
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "The files included in the compressed file are shown in the list on the left."
      ForeColor       =   &H000000FF&
      Height          =   615
      Left            =   2040
      TabIndex        =   3
      Top             =   240
      Width           =   2535
   End
   Begin VB.CommandButton Command1
      Caption         =   "&OK"
      Default         =   -1   'True
      Height          =   375
      Left            =   2160
      TabIndex        =   1
      Top             =   1200
      Width           =   975
   End
   Begin VB.CommandButton Command2
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   3480
      TabIndex        =   2
      Top             =   1200
      Width           =   975
   End
   Begin VB.Label Label2
      Alignment       =   2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Select the file you wish to process."
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   2040
      TabIndex        =   4
      Top             =   2040
      Width           =   2535
   End
End
Attribute VB_Name = "ArchiveSelect"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ArchiveSelect] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ArchiveSelect] [no-picture] Icon sentinel len=-1 (not set at design time)
' [ArchiveSelect] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てArchiveSelect ===
    ' ENDPROC  ' @05bc

Sub Command1_Click()  ' desc=3318
    ' PROCENTRY 把计磞瓃  ' @05cf
    Screen.MousePointer = HOURGLASS  ' @05db
    If (List1.Text = "") Then  ' @05eb
        CancelFlag = TRUE  ' @0605
        GoTo @0633  ' @060f
    Else
    ArchiveSelectFileName = List1.Text  ' @0615
    CancelFlag = FALSE  ' @0625
    ' End If/Else 夹癘kind35  ' @062f
    ArchiveSelect.Show/SetFocus ' よ猭 kind24崩代  ' @0633
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @063b
End Sub

Sub Command2_Click()  ' desc=3364
    ' PROCENTRY 把计磞瓃  ' @0650
    Screen.MousePointer = HOURGLASS  ' @065c
    CancelFlag = TRUE  ' @066c
    ArchiveSelect.Show/SetFocus ' よ猭 kind24崩代  ' @0676
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @067e
End Sub

Sub Form_Load()  ' desc=3410
    ' PROCENTRY 把计磞瓃  ' @0693
    ArchiveSelect.Caption = SelectedFile  ' @069f
    If (Right$(SelectedFile, 3) = "zip") Then  ' @06b1
        Zip_Head()  ' @06cf
    ElseIf (Right$(SelectedFile, 3) = "lzh") Then  ' @06d7
        Lha_Head()  ' @06f9
    ElseIf (Right$(SelectedFile, 3) = "arj") Then  ' @0701
        Arj_Head()  ' @0723
        ' End If/Else 夹癘kind35  ' @072b
    On Error GoTo @0811 ' 崩代  ' @072f
    FileNum = FreeFile  ' @0735
    Open "temp.dat" For mode1 As #FileNum ' Open崩代  ' @073d
    If EOF(FileNum) Then  ' @0757
        Print #1, File_Name ' Print#崩代  ' @0763
        ArchiveSelect.List1.Method_4(File_Name) ' よ猭絏崩代  ' @0775
        Loop  ' @0793
    DoEvents  ' @0799
    On Error GoTo 0 ' 崩代  ' @07a5
    If ((List1.ListCount = 0) Or (TooLong = TRUE)) Then  ' @07ab
        CancelFlag = TRUE  ' @07cb
        GoTo @07f7  ' @07d5
    Else
    CancelFlag = FALSE  ' @07db
    List1.ListIndex = 0  ' @07e5
    ' End If/Else 夹癘kind35  ' @07f3
    Screen.MousePointer = DEFAULT  ' @07f7
    Exit Sub  ' @0807
    Action = FileErrors(Err)  ' @0817
    Select Case Action  ' @082b
        Case 0  ' @0835
            Err = 0 ' 4a95 岿粇睲瞶崩代  ' @0845
        Case 1  ' @0849
            Resume Next ' 4a8f崩代  ' @0859
        Case 2  ' @085d
            Exit Sub  ' @086d
        Case Else  ' @0873
            Err  ' @087b
    End Select  ' @0881
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0889
End Sub

