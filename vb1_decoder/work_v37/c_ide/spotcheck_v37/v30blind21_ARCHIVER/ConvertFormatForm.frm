VERSION 5.00
Begin VB.Form ConvertFormatForm
   BackColor       =   &H00C0C0C0&
   Caption         =   "File Format Conversion"
   Height          =   2235
   Left            =   2355
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1950
   Width           =   5055
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "File to Convert"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H000000C0&
      Height          =   375
      Left            =   120
      TabIndex        =   3
      Top             =   120
      Width           =   1935
   End
   Begin VB.TextBox Text1
      ForeColor       =   &H00FF0000&
      Height          =   375
      Left            =   120
      TabIndex        =   0
      Text            =   "Text1"
      Top             =   600
      Width           =   4815
   End
   Begin VB.Label Label2
      BackColor       =   &H00C0C0C0&
      Caption         =   "New Method"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H000000C0&
      Height          =   375
      Left            =   120
      TabIndex        =   4
      Top             =   1200
      Width           =   1815
   End
   Begin VB.CommandButton Command1
      Caption         =   "&OK"
      Default         =   -1   'True
      Height          =   375
      Left            =   3600
      TabIndex        =   1
      Top             =   1320
      Width           =   1215
   End
   Begin VB.ComboBox MethodTo
      ForeColor       =   &H00FF0000&
      Height          =   300
      Left            =   120
      Style           =   2
      TabIndex        =   5
      Text            =   ""
      Top             =   1680
      Width           =   1695
   End
   Begin VB.CommandButton Command2
      Cancel          =   -1   'True
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   3600
      TabIndex        =   2
      Top             =   1800
      Width           =   1215
   End
End
Attribute VB_Name = "ConvertFormatForm"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ConvertFormatForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ConvertFormatForm] [no-picture] Icon sentinel len=-1 (not set at design time)
' [ConvertFormatForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てConvertFormatForm ===
    ' ENDPROC  ' @03a4

Sub Form_Load()  ' desc=3126
    ' PROCENTRY 把计磞瓃  ' @03b7
    Text1.Text = SelectedFile  ' @03c3
    MethodTo.Method_4("PKZIP") ' よ猭絏崩代  ' @03d3
    MethodTo.Method_4("LHA") ' よ猭絏崩代  ' @03f3
    MethodTo.Method_4("ARJ") ' よ猭絏崩代  ' @0411
    MethodTo.Listindex = 0  ' @042f
    Screen.MousePointer = DEFAULT  ' @043d
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @044d
End Sub

Sub Command1_Click()  ' desc=3172
    ' PROCENTRY 把计磞瓃  ' @0462
    ConvertToMethod = MethodTo.Listindex  ' @046e
    ConvertFormatForm.Show/SetFocus ' よ猭 kind24崩代  ' @047e
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0486
End Sub

Sub Command2_Click()  ' desc=3218
    ' PROCENTRY 把计磞瓃  ' @049b
    CancelFlag = TRUE  ' @04a7
    ConvertFormatForm.Show/SetFocus ' よ猭 kind24崩代  ' @04b1
    x = DoEvents()  ' @04b9
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @04c9
End Sub

