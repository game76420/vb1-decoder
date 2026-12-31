VERSION 5.00
Begin VB.Form FileName
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   1
   Caption         =   "Target File Name"
   ControlBox      =   0   'False
   Height          =   1650
   Left            =   2535
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2160
   Width           =   4635
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Enter the name of the target file"
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   240
      TabIndex        =   3
      Top             =   240
      Width           =   3015
   End
   Begin VB.CommandButton Command1
      Caption         =   "&OK"
      Height          =   375
      Left            =   3480
      TabIndex        =   1
      Top             =   240
      Width           =   975
   End
   Begin VB.TextBox TgtFile
      ForeColor       =   &H000000FF&
      Height          =   375
      Left            =   240
      TabIndex        =   0
      Top             =   600
      Width           =   1335
   End
   Begin VB.Label Label3
      BackColor       =   &H00C0C0C0&
      Caption         =   "Label3"
      ForeColor       =   &H000000FF&
      Height          =   255
      Left            =   1680
      TabIndex        =   5
      Top             =   720
      Width           =   975
   End
   Begin VB.CommandButton Command2
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   3480
      TabIndex        =   2
      Top             =   720
      Width           =   975
   End
   Begin VB.Label Label2
      BackColor       =   &H00C0C0C0&
      Caption         =   "8 chars. max - no extension"
      ForeColor       =   &H00FF0000&
      Height          =   255
      Left            =   360
      TabIndex        =   4
      Top             =   1200
      Width           =   2655
   End
End
Attribute VB_Name = "FileName"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [FileName] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [FileName] [no-picture] Icon sentinel len=-1 (not set at design time)
' [FileName] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（FileName） ===
    ' ENDPROC  ' @0411

Sub Form_Load()  ' desc=2888
    ' PROCENTRY 參數描述子  ' @0424
    count = 0#  ' @0430
    If (ProcedureNumber = 5) Then  ' @0438
        Label3.Caption = ".EXE"  ' @0446
        GoTo @04e6  ' @045e
    Else
    If (MethodNo = 0) Then  ' @0464
        Label3.Caption = ".ZIP"  ' @0472
    ElseIf (MethodNo = 1) Then  ' @048a
        Label3.Caption = ".LZH"  ' @049c
    ElseIf (MethodNo = 2) Then  ' @04b4
        Label3.Caption = ".ARJ"  ' @04c6
        ' End If/Else 標記（kind35）  ' @04de
        ' End If/Else 標記（kind35）  ' @04e2
    Screen.MousePointer = DEFAULT  ' @04e6
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @04f6
End Sub

Sub Command1_Click()  ' desc=2934
    ' PROCENTRY 參數描述子  ' @050b
    Screen.MousePointer = HOURGLASS  ' @0517
    If (Len(TgtFile.Text) > 8) Then  ' @0527
        TargetFileName = Left$(TgtFile.Text, 8)  ' @053f
        GoTo @056f  ' @0555
    Else
    TargetFileName = TgtFile.Text  ' @055b
    ' End If/Else 標記（kind35）  ' @056b
    If (TargetFileName = "") Then CancelFlag = TRUE  ' @056f
    count = 0#  ' @058b
    FileName.Show/SetFocus ' 方法 kind24（推測）  ' @0593
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @059b
End Sub

Sub Command2_Click()  ' desc=2980
    ' PROCENTRY 參數描述子  ' @05b0
    Screen.MousePointer = HOURGLASS  ' @05bc
    CancelFlag = TRUE  ' @05cc
    FileName.Show/SetFocus ' 方法 kind24（推測）  ' @05d6
    count = 0#  ' @05de
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @05e6
End Sub

Sub TgtFile_KeyPress(KeyAscii)  ' desc=3026
    ' PROCENTRY 參數描述子  ' @05fb
    c = Chr$(KeyAscii)  ' @060f
    If (KeyAscii = 13) Then  ' @061b
        Command1_Click()  ' @062b
        ' End If/Else 標記（kind35）  ' @0633
    If (Chr$(35) Or (c > Chr$(39))) Then  ' @0637
        If (Chr$(40) Or (c > Chr$(41))) Then  ' @065b
            If (Chr$(48) Or (c > Chr$(57))) Then  ' @067f
                If (Chr$(64) Or (c > Chr$(90))) Then  ' @06a3
                    If (Chr$(94) Or (c > Chr$(123))) Then  ' @06c7
                        If (Chr$(125) Or (c > Chr$(126))) Then  ' @06eb
                            If (((c <> Chr$(33)) And (c <> Chr$(45))) And (c <> Chr$(8))) Then  ' @070f
                                KeyAscii = 0  ' @0743
                                Beep()  ' @074d
                                ' End If/Else 標記（kind35）  ' @075d
                                ' End If/Else 標記（kind35）  ' @0763
                            ' End If/Else 標記（kind35）  ' @0767
                        ' End If/Else 標記（kind35）  ' @076b
                    ' End If/Else 標記（kind35）  ' @076f
                ' End If/Else 標記（kind35）  ' @0773
        GoTo @078d  ' @0777
    Else
    c = c  ' @077d
    ' End If/Else 標記（kind35）  ' @0789
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @078d
End Sub

