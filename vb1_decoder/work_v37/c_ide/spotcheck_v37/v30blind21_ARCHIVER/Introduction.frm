VERSION 5.00
Begin VB.Form Introduction
   Caption         =   "Form1"
   Height          =   5925
   Left            =   690
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   915
   Width           =   7875
   Begin VB.PictureBox Picture1
      BorderStyle     =   0
      Height          =   2415
      Left            =   1560
      Picture         =   "Introduction.frx":0000
      ScaleMode       =   1
      TabIndex        =   0
      TabStop         =   0   'False
      Top             =   120
      Width           =   5295
   End
   Begin VB.Frame Frame1
      BackColor       =   &H00FFFFFF&
      Caption         =   "License"
      ForeColor       =   &H00008000&
      Height          =   1455
      Left            =   120
      TabIndex        =   1
      Top             =   2640
      Width           =   7575
      Begin VB.Label Label7
         Alignment       =   2
         BackColor       =   &H00FFFFFF&
         Caption         =   "This program is licensed for limited evaluation purposes only. If you continue to use this software past this evaluation period (30 days), you are required to purchase a registered copy.  If you have any questions about your rights, contact us.  "
         ForeColor       =   &H00FF0000&
         Height          =   855
         Left            =   360
         TabIndex        =   2
         Top             =   240
         Width           =   6855
      End
      Begin VB.Label Label8
         Alignment       =   2
         BackColor       =   &H00FFFFFF&
         Caption         =   "By using this software, I accept the terms of this license."
         ForeColor       =   &H00808000&
         Height          =   255
         Left            =   600
         TabIndex        =   3
         Top             =   1080
         Width           =   6495
      End
   End
   Begin VB.Label Label5
      BackColor       =   &H00FFFFFF&
      Caption         =   "Copyright (C) 1988-1992 Miller-Ware Development"
      ForeColor       =   &H00800080&
      Height          =   255
      Left            =   1920
      TabIndex        =   4
      Top             =   4200
      Width           =   4455
   End
   Begin VB.Label Label1
      BackColor       =   &H00FFFFFF&
      Caption         =   "11103 Aries Drive, Orlando, FL  32837-9181"
      ForeColor       =   &H00800080&
      Height          =   255
      Left            =   2160
      TabIndex        =   5
      Top             =   4440
      Width           =   3855
   End
   Begin VB.Label Label2
      BackColor       =   &H00FFFFFF&
      Caption         =   "All Rights Reserved."
      ForeColor       =   &H00800080&
      Height          =   255
      Left            =   3120
      TabIndex        =   6
      Top             =   4680
      Width           =   1815
   End
   Begin VB.CommandButton Command2
      Caption         =   "Reject &Terms"
      Height          =   495
      Left            =   240
      TabIndex        =   7
      Top             =   5160
      Width           =   2055
   End
   Begin VB.CommandButton Command1
      Caption         =   "&Accept Terms"
      Height          =   495
      Left            =   2880
      TabIndex        =   8
      Top             =   5160
      Width           =   2055
   End
   Begin VB.CommandButton Command3
      Caption         =   "&Register"
      Default         =   -1   'True
      Height          =   495
      Left            =   5520
      TabIndex        =   9
      Top             =   5160
      Width           =   2055
   End
End
Attribute VB_Name = "Introduction"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Introduction] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Introduction] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Introduction] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てIntroduction ===
    ' ENDPROC  ' @e9bb

Sub Form_Load()  ' desc=7316
    ' PROCENTRY 把计磞瓃  ' @e9cc
    Introduction.caption = ((("Version No. " & VersionNo) & " / ") & RegistrationNo)  ' @e9d8
    Randomize ' thunk id1a崩代  ' @ea12
    Number = Sqr(((2# * Rnd) + 1#))  ' @ea16
    If (Number = 1) Then  ' @ea2a
        Command1.Left = 2880  ' @ea38
        Command2.Left = 240  ' @ea48
        GoTo @ea82  ' @ea58
    Else
    Command2.Left = 2880  ' @ea5e
    Command1.Left = 240  ' @ea6e
    ' End If/Else 夹癘kind35  ' @ea7e
    screen.MousePointer = DEFAULT  ' @ea82
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @ea92
End Sub

Sub Command2_Click()  ' desc=7362
    ' PROCENTRY 把计磞瓃  ' @eaa7
    DoEvents  ' @eab3
    End ' 1337 睲瞶铬锣崩代  ' @eab9
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @eabd
End Sub

Sub Command1_Click()  ' desc=7408
    ' PROCENTRY 把计磞瓃  ' @ead2
    screen.MousePointer = HOURGLASS  ' @eade
    Introduction.Show/SetFocus ' よ猭 kind24崩代  ' @eaee
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @eaf6
End Sub

Sub Command3_Click()  ' desc=7454
    ' PROCENTRY 把计磞瓃  ' @eb0b
    screen.MousePointer = HOURGLASS  ' @eb17
    Register.Show(1)  ' @eb27
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @eb39
End Sub

