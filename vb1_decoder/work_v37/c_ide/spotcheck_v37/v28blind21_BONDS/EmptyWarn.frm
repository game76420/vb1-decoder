VERSION 5.00
Begin VB.Form EmptyWarn
   Caption         =   "Bond Tracker"
   ControlBox      =   0   'False
   Height          =   1488
   Icon            =   "EmptyWarn.frx":0000
   Left            =   2112
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2652
   Width           =   6576
   Begin VB.Label Label1
      Caption         =   "Please enter all necessary data to record bond."
      BeginProperty Font
         Name            =   "Helv"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00800000&
      Height          =   372
      Left            =   480
      TabIndex        =   1
      Top             =   192
      Width           =   5772
   End
   Begin VB.CommandButton Command1
      Caption         =   "OK"
      Height          =   492
      Left            =   2304
      TabIndex        =   0
      Top             =   768
      Width           =   1332
   End
End
Attribute VB_Name = "EmptyWarn"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [EmptyWarn] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [EmptyWarn] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てEmptyWarn ===
    ' ENDPROC  ' @0518

Sub Command1_Click()  ' desc=6418
    ' PROCENTRY 把计磞瓃  ' @052b
    EmptyWarn.Method_32() ' よ猭絏崩代  ' @0537
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0547
End Sub

Sub Form_Load()  ' desc=6464
    ' PROCENTRY 把计磞瓃  ' @055c
    If (WindowState = 0) Then  ' @0568
        Me.Move(((Screen.prop_009f - EmptyWarn.prop_009f) / 2#), ((Screen.prop_00a8 - EmptyWarn.prop_00a8) / 2#))  ' @0578
        ' End If/Else 夹癘kind35  ' @05c8
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @05ce
End Sub

