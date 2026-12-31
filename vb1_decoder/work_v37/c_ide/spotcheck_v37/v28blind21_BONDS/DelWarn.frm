VERSION 5.00
Begin VB.Form DelWarn
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Bond Tracker"
   Height          =   1716
   Icon            =   "DelWarn.frx":0000
   Left            =   1800
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2520
   Width           =   6360
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "Are you sure you want to delete this entry?"
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   16.2
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00000000&
      Height          =   492
      Left            =   120
      TabIndex        =   0
      Top             =   240
      Width           =   6132
   End
   Begin VB.CommandButton Command1
      Caption         =   "Yes"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   492
      Left            =   1320
      TabIndex        =   1
      Top             =   840
      Width           =   1452
   End
   Begin VB.CommandButton Command2
      Caption         =   "No"
      BeginProperty Font
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   492
      Left            =   3360
      TabIndex        =   2
      Top             =   840
      Width           =   1452
   End
End
Attribute VB_Name = "DelWarn"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [DelWarn] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [DelWarn] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [DelWarn] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [DelWarn] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てDelWarn ===
    ' ENDPROC  ' @059c

Sub Command2_Click()  ' desc=3770
    ' PROCENTRY 把计磞瓃  ' @05af
    Height = 0#  ' @05bb
    DelWarn.Method_32() ' よ猭絏崩代  ' @05c3
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @05d3
End Sub

Sub Command1_Click()  ' desc=3816
    ' PROCENTRY 把计磞瓃  ' @05e8
    Height = 1#  ' @05f4
    DelWarn.Method_32() ' よ猭絏崩代  ' @05fc
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @060c
End Sub

Sub Form_Load()  ' desc=3862
    ' PROCENTRY 把计磞瓃  ' @0621
    If (WindowState = 0) Then  ' @062d
        Me.Move(((Screen.prop_00bd - DelWarn.prop_00bd) / 2#), ((Screen.prop_00c6 - DelWarn.prop_00c6) / 2#))  ' @063d
        ' End If/Else 夹癘kind35  ' @068d
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0693
End Sub

