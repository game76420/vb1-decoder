VERSION 5.00
Begin VB.Form Form2
   BackColor       =   &H00800000&
   BorderStyle     =   3
   Caption         =   ""
   ControlBox      =   0   'False
   ForeColor       =   &H00FFFFFF&
   Height          =   2784
   Left            =   3240
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2316
   Width           =   4488
   Begin VB.Label Label1
      Alignment       =   2
      BackColor       =   &H00800000&
      Caption         =   "Arcshell v.12, by Erick Hammersmark"
      ForeColor       =   &H00FFFFFF&
      Height          =   210
      Left            =   600
      TabIndex        =   0
      Top             =   240
      Width           =   3330
   End
   Begin VB.Label Label3
      Alignment       =   2
      BackColor       =   &H00800000&
      Caption         =   "If you like this program, please register it by sending $5 to the address below."
      ForeColor       =   &H00C0C0C0&
      Height          =   588
      Left            =   960
      TabIndex        =   2
      Top             =   576
      Width           =   2604
   End
   Begin VB.Label Label2
      BackColor       =   &H00800000&
      Caption         =   "Erick Hammersmark     18540 1/2 Densmore Ave N Seattle, Wa   98133"
      ForeColor       =   &H00008000&
      Height          =   585
      Left            =   1080
      TabIndex        =   3
      Top             =   1320
      Width           =   2580
   End
   Begin VB.CommandButton Command1
      Caption         =   "OK"
      Default         =   -1   'True
      Height          =   492
      Left            =   1728
      TabIndex        =   1
      Top             =   2112
      Width           =   876
   End
End
Attribute VB_Name = "Form2"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form2] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form2] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Form2] [structural] prop_43 = 0 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form2] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てForm2 ===
    ' ENDPROC  ' @036f

Sub Command1_Click()  ' desc=1600
    ' PROCENTRY 把计磞瓃  ' @0380
    form2.Show/SetFocus ' よ猭 kind24崩代  ' @038c
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0394
End Sub

Sub bar(message)  ' desc=1646
    ' PROCENTRY 把计磞瓃  ' @03a9
    If (Not (form1.label4.caption = message)) Then  ' @03bd
        form1.label4.caption = message  ' @03d9
        ' End If/Else 夹癘kind35  ' @03ed
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @03f1
End Sub

Sub Form_Unload(Cancel)  ' desc=1692
    ' PROCENTRY 把计磞瓃  ' @0406
    bar("")  ' @041a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0434
End Sub

Sub Form_Load()  ' desc=1738
    ' PROCENTRY 把计磞瓃  ' @0449
    address = (((("Erick Hammersmark" & Chr$(13)) & "18540 1/2 Densmore Ave N") & Chr$(13)) & "Seattle, WA   98133")  ' @0455
    form2.label2.caption = address  ' @04c5
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @04d9
End Sub

