VERSION 5.00
Begin VB.Form Form3
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   1
   Caption         =   "Click on a topic"
   ForeColor       =   &H00000000&
   Height          =   3240
   Icon            =   "Form3.frx":0000
   Left            =   3060
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   2220
   Width           =   4956
   Begin VB.Label Label1
      BackColor       =   &H00FFFFFF&
      Caption         =   "What is ArcShell?"
      ForeColor       =   &H00C000C0&
      Height          =   195
      Left            =   150
      MousePointer    =   10
      TabIndex        =   0
      Top             =   150
      Width           =   4830
   End
   Begin VB.Label Label2
      Caption         =   "What do I need to run ArcShell?"
      ForeColor       =   &H00808080&
      Height          =   195
      Left            =   150
      MousePointer    =   10
      TabIndex        =   1
      Top             =   450
      Width           =   5010
   End
   Begin VB.Label Label4
      Caption         =   "ArcShell will run my decompression program, but it won't do anything until I give it the focus."
      ForeColor       =   &H00FF0000&
      Height          =   495
      Left            =   150
      MousePointer    =   10
      TabIndex        =   2
      Top             =   750
      Width           =   4725
   End
   Begin VB.Label Label5
      BackColor       =   &H00FFFFFF&
      Caption         =   "Where can I get the latest version of ArcShell?"
      ForeColor       =   &H0000FF00&
      Height          =   255
      Left            =   150
      MousePointer    =   10
      TabIndex        =   3
      Top             =   1200
      Width           =   6405
   End
   Begin VB.Label Label7
      Caption         =   "What about registering this program?"
      ForeColor       =   &H00C0C0C0&
      Height          =   255
      Left            =   150
      MousePointer    =   10
      TabIndex        =   4
      Top             =   1500
      Width           =   3585
   End
   Begin VB.Label Label6
      BackColor       =   &H00FFFFFF&
      Caption         =   "Where are the ""joke"" buttons of versions .01 - .04?"
      ForeColor       =   &H00000080&
      Height          =   255
      Left            =   150
      MousePointer    =   10
      TabIndex        =   7
      Top             =   1800
      Width           =   4785
   End
   Begin VB.Label Label8
      Caption         =   "About the author."
      Height          =   255
      Left            =   150
      MousePointer    =   10
      TabIndex        =   6
      Top             =   2100
      Width           =   2295
   End
   Begin VB.CommandButton Command1
      Caption         =   "Done"
      Height          =   375
      Left            =   1800
      TabIndex        =   5
      Top             =   2700
      Width           =   1095
   End
End
Attribute VB_Name = "Form3"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form3] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form3] [structural] prop_43 = 0 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form3] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form3] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Form3] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てForm3 ===
    ' ENDPROC  ' @08a1

Sub Command1_Click()  ' desc=1838
    ' PROCENTRY 把计磞瓃  ' @08b2
    form3.Show/SetFocus ' よ猭 kind24崩代  ' @08be
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @08c6
End Sub

Sub Form_Unload(Cancel)  ' desc=1884
    ' PROCENTRY 把计磞瓃  ' @08db
    bar("")  ' @08ef
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0909
End Sub

Sub bar(message)  ' desc=1930
    ' PROCENTRY 把计磞瓃  ' @091e
    If (Not (form1.prop_00dd.prop_00c9 = message)) Then  ' @0932
        form1.prop_00dd.prop_00c9 = message  ' @094e
        ' End If/Else 夹癘kind35  ' @0962
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0966
End Sub

Sub Label1_Click()  ' desc=1976
    ' PROCENTRY 把计磞瓃  ' @097b
    form4.prop_011e.prop_00c9 = "ArcShell is a front-end for pkunzip,lha,arce,and arj.  These are decompression programs, programs that extract program and data files from archive files."  ' @0987
    form4.Show()  ' @0a39
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0a4b
End Sub

Sub Label2_Click()  ' desc=2022
    ' PROCENTRY 把计磞瓃  ' @0a60
    form4.prop_011e.prop_00c9 = "For ArcShell to work properly, you must have at least one kind of decompression program.  The defaults are:  pkunzip.exe, lha.exe, arce.com, and/or arj.exe.  You must also set your _default.pif file to allow background execution."  ' @0a6c
    form4.Show()  ' @0b6a
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0b7c
End Sub

Sub Label3_Click()  ' desc=2068
    ' PROCENTRY 把计磞瓃  ' @0b91
    form4.prop_011e.prop_00c9 = "Sorry, I don't know how to write a Help file, and this is the best I could come up with!"  ' @0b9d
    form4.Show()  ' @0c0d
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0c1f
End Sub

Sub Label4_Click()  ' desc=2114
    ' PROCENTRY 把计磞瓃  ' @0c34
    form4.prop_011e.prop_00c9 = "The problem is probably in your _default.pif file.  You need to check the 'background' box under the 'execution:' heading."  ' @0c40
    form4.Show()  ' @0cd2
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0ce4
End Sub

Sub Label5_Click()  ' desc=2160
    ' PROCENTRY 把计磞瓃  ' @0cf9
    form4.prop_011e.prop_00c9 = "I upload the latest version of ArcShell to wuarchive.wustl.edu, in /pub/MSDOS_UPLOADS, and ftp.cica.indiana.edu, in /pub/pc/win3/uploads."  ' @0d05
    form4.Show()  ' @0da7
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0db9
End Sub

Sub Label6_Click()  ' desc=2206
    ' PROCENTRY 把计磞瓃  ' @0dce
    form4.prop_011e.prop_00c9 = "I have removed the extraneous stuff in an effort to make ArcShell 'more professional'.  I have also removed all references to this software as 'wimpy' (thanks to Peter Westley for this tip.)"  ' @0dda
    form4.Show()  ' @0eb0
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0ec2
End Sub

Sub Label7_Click()  ' desc=2252
    ' PROCENTRY 把计磞瓃  ' @0ed7
    form4.prop_011e.prop_00c9 = "To register, just send $5 to the address in the About box.  This will entitle you to free techincal support, the source code, and all future versions of ArcShell."  ' @0ee3
    form4.Show()  ' @0f9d
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @0faf
End Sub

Sub Label8_Click()  ' desc=2298
    ' PROCENTRY 把计磞瓃  ' @0fc4
    form4.prop_011e.prop_00c9 = "My name is Erick Hammersmark.  I can be reached at ehammrs@u.washington.edu."  ' @0fd0
    form4.Show()  ' @1034
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @1046
End Sub

