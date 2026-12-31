VERSION 5.00
Begin VB.Form Register
   BorderStyle     =   3
   Caption         =   "SHAREWARE REGISTRATION"
   ControlBox      =   0   'False
   Height          =   5100
   Icon            =   "Register.frx":0000
   Left            =   1728
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   2124
   Width           =   7632
   Begin VB.Label Label1
      Alignment       =   2
      Caption         =   "Bond Tracker is being brought to you as ""shareware"". It is not ""free software"", ""freeware"" or ""public domain "" software."
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   645
      Left            =   150
      TabIndex        =   0
      Top             =   150
      Width           =   7365
   End
   Begin VB.Label Label2
      Alignment       =   2
      Caption         =   "You may use it as it is indefinitely. You are encouraged to pass it along to your friends, business associates, computer buddies, etc."
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   648
      Left            =   120
      TabIndex        =   1
      Top             =   840
      Width           =   7212
   End
   Begin VB.Label Label3
      Alignment       =   2
      Caption         =   " However, if you would like to rid yourself of this nagging notice, then I only ask that you send a very small user fee to the address below. I will return to you a valid registration number."
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Height          =   912
      Left            =   120
      TabIndex        =   2
      Top             =   1560
      Width           =   7188
   End
   Begin VB.Label Label4
      Alignment       =   2
      Caption         =   "To register, send check or money order made out to Linda Perry for only $6.00 for a registration number to:"
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   12
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00000000&
      Height          =   672
      Left            =   240
      TabIndex        =   3
      Top             =   2520
      Width           =   7272
   End
   Begin VB.Label Label9
      Alignment       =   2
      Caption         =   "Only $6.00 !!"
      BeginProperty Font
         Name            =   "Gazette"
         Size            =   18
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H000000FF&
      Height          =   912
      Left            =   480
      TabIndex        =   8
      Top             =   3240
      Width           =   1512
   End
   Begin VB.Label Label5
      Alignment       =   2
      Caption         =   "Full Sail Software"
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   13.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   300
      Index           =   0
      Left            =   2280
      TabIndex        =   4
      Top             =   3240
      Width           =   3108
   End
   Begin VB.Label Label10
      Alignment       =   2
      Caption         =   "Only $6.00 !!"
      BeginProperty Font
         Name            =   "Gazette"
         Size            =   18
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H000000FF&
      Height          =   912
      Left            =   5760
      TabIndex        =   9
      Top             =   3240
      Width           =   1512
   End
   Begin VB.Label Label6
      Alignment       =   2
      Caption         =   "6324 Canyon Circle"
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   13.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   300
      Left            =   2280
      TabIndex        =   5
      Top             =   3600
      Width           =   3108
   End
   Begin VB.Label Label7
      Alignment       =   2
      Caption         =   "Fort Worth, Texas 76133"
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   13.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00FF0000&
      Height          =   300
      Left            =   2280
      TabIndex        =   6
      Top             =   3960
      Width           =   3108
   End
   Begin VB.Label Label8
      Alignment       =   2
      Caption         =   "Thank You!!"
      BeginProperty Font
         Name            =   "Times New Roman"
         Size            =   24
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      ForeColor       =   &H00800000&
      Height          =   492
      Left            =   960
      TabIndex        =   7
      Top             =   4440
      Width           =   2892
   End
   Begin SSCommand Command2
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      Caption         =   "Continue"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   10.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   492
      Left            =   4080
      Outline         =   255   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      TabIndex        =   10   ' [inferred VBX prop name]
      Top             =   4440
      Width           =   1932
   End
End
Attribute VB_Name = "Register"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Register] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Register] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Register] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Register] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command2] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [Command2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Command2] [no-picture] Picture sentinel len=0 (not set at design time)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てRegister ===
    ' ENDPROC  ' @0a2c

Sub Command2_Click()  ' desc=5244
    ' PROCENTRY 把计磞瓃  ' @0a3f
    Register.Method_32() ' よ猭絏崩代  ' @0a4b
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0a5f
End Sub

Sub Command1_Click()  ' desc=5290
    ' PROCENTRY 把计磞瓃  ' @0a74
    SetRate.prop_0095.prop_009e = ""  ' @0a80
    SetRate.prop_00a6.prop_009e = ""  ' @0a98
    Register.Method_32() ' よ猭絏崩代  ' @0ab0
    If (Zoom = "On") Then ExplodeForm(SetRate, (-1)) Else SetRate.Show()  ' @0ac0
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0afe
End Sub

Sub Form_Load()  ' desc=5336
    ' PROCENTRY 把计磞瓃  ' @0b13
    If (WindowState = 0) Then  ' @0b1f
        Me.Move(((Screen.prop_00ec - Register.prop_00ec) / 2#), ((Screen.prop_00f5 - Register.prop_00f5) / 2#))  ' @0b2f
        ' End If/Else 夹癘kind35  ' @0b7f
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0b87
End Sub

