VERSION 5.00
Begin VB.Form About_Box
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "The Que for Windows"
   ControlBox      =   0   'False
   BeginProperty Font
      Name            =   "Helv"
      Size            =   12
      Charset         =   0   ' [generated]
      Weight          =   700   ' [inferred from flag]
      Underline       =   0
      Italic          =   0
      Strikethrough   =   0
   EndProperty
   Height          =   3720
   Left            =   1260
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1605
   Width           =   6615
   Begin VB.Label Label1
      BackColor       =   &H00C0C0C0&
      Caption         =   "The Print Que for Windows"
      BeginProperty Font
         Name            =   "Tms Rmn"
         Size            =   13.5
         Charset         =   0   ' [generated]
         Weight          =   400   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   375
      Left            =   1800
      TabIndex        =   2
      Top             =   360
      Width           =   3495
   End
   Begin VB.PictureBox Picture1
      AutoSize        =   -1   'True
      BackColor       =   &H00C0C0C0&
      BorderStyle     =   0
      Height          =   480
      Left            =   360
      Picture         =   "About_Box.frx":0000
      ScaleMode       =   1
      TabIndex        =   1
      Top             =   480
      Width           =   480
   End
   Begin VB.Label Label4
      BackColor       =   &H00C0C0C0&
      Caption         =   "Version 1.2"
      Height          =   255
      Left            =   2760
      TabIndex        =   6
      Top             =   840
      Width           =   1215
   End
   Begin VB.Label Label3
      BackColor       =   &H00C0C0C0&
      Caption         =   "  from"
      BeginProperty Font
         Name            =   "Tms Rmn"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   375
      Left            =   2760
      TabIndex        =   4
      Top             =   1440
      Width           =   735
   End
   Begin VB.Label Label2
      BackColor       =   &H00C0C0C0&
      Caption         =   "   ArGin     Software"
      BeginProperty Font
         Name            =   "Tms Rmn"
         Size            =   18
         Charset         =   0   ' [generated]
         Weight          =   400   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   855
      Left            =   2400
      TabIndex        =   3
      Top             =   2040
      Width           =   1455
   End
   Begin VB.Label Label5
      BackColor       =   &H00C0C0C0&
      Caption         =   "   This Program is        Licensed to      ArGin Software"
      Height          =   735
      Left            =   240
      TabIndex        =   5
      Top             =   2760
      Visible         =   0   'False
      Width           =   1695
   End
   Begin VB.CommandButton Command1
      Caption         =   "OK"
      Height          =   375
      Left            =   3840
      TabIndex        =   0
      Top             =   3120
      Width           =   2295
   End
End
Attribute VB_Name = "About_Box"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [About_Box] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [About_Box] [no-picture] Icon sentinel len=-1 (not set at design time)
' [About_Box] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てAbout_Box ===
    ' ENDPROC  ' @072c

Sub Command1_Click()  ' desc=1278
    ' PROCENTRY 把计磞瓃  ' @073d
    About_Box.Show/SetFocus ' よ猭 kind24崩代  ' @0749
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0751
End Sub

Sub Form_Load()  ' desc=1324
    ' PROCENTRY 把计磞瓃  ' @0766
    If (Registered = False) Then  ' @0772
        About_Box.prop_00e8 = "The Que for Windows - Unregistered Version"  ' @0784
        ' End If/Else 夹癘kind35  ' @07c6
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @07ca
End Sub

