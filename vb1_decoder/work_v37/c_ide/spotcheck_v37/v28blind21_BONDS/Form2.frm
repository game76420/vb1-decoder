VERSION 5.00
Begin VB.Form Form2
   Caption         =   ""
   ControlBox      =   0   'False
   Height          =   0
   Icon            =   "Form2.frx":0000
   Left            =   2304
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3180
   Width           =   5556
End
Attribute VB_Name = "Form2"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form2] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form2] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（Form2） ===
    ' ENDPROC  ' @0462

Sub Form_Load()  ' desc=4722
    ' PROCENTRY 參數描述子  ' @0475
    If (WindowState = 0) Then  ' @0481
        Me.Move(((Screen.prop_0080 - Form2.prop_0080) / 2#), ((Screen.prop_0092 - Form2.prop_0092) / 2#))  ' @0491
        ' End If/Else 標記（kind35）  ' @04e1
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @04e7
End Sub

