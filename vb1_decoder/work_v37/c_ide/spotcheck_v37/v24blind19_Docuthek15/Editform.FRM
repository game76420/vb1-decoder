VERSION 2.00
Begin Form Editform
   BackColor       =   &H00FFFFFF&
   Caption         =   "Data Edit and Indexing"
   ClientHeight    =   6405
   ClientLeft      =   5025
   ClientTop       =   975
   ClientWidth     =   5070
   ClipControls    =   0   'False
   Height          =   6405
   HelpContextID   =   101
   Icon            =   Editform.FRX:0000
   Left            =   5025
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Tag             =   "Edit"
   Top             =   975
   Width           =   5070
   Begin TextBox Filenamebox
      Height          =   285
      Left            =   2820
      MaxLength       =   8
      TabIndex        =   44
      TabStop         =   0   'False
      Top             =   720
      Width           =   1455
   End
   Begin CheckBox Autodub
      Caption         =   "Auto-Dub"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   195
      Left            =   2820
      TabIndex        =   43
      TabStop         =   0   'False
      Top             =   240
      Width           =   1155
   End
   Begin CheckBox Autodelete
      Caption         =   "Auto-Delete"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   195
      Left            =   1560
      TabIndex        =   41
      TabStop         =   0   'False
      Top             =   240
      Width           =   1335
   End
   Begin ListBox Asciilist
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   2430
      Left            =   120
      TabIndex        =   40
      Top             =   900
      Visible         =   0   'False
      Width           =   915
   End
   Begin Frame Frame1
      BackColor       =   &H00FFFFFF&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00C00000&
      Height          =   1095
      Left            =   60
      TabIndex        =   16
      Top             =   360
      Width           =   4275
      Begin CommandButton Dubbutton
         Caption         =   "&Dub"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   315
         Left            =   3720
         TabIndex        =   42
         TabStop         =   0   'False
         Top             =   690
         Width           =   495
      End
      Begin CommandButton Nextnumberbox
         Caption         =   "&Increment"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   315
         Left            =   2760
         TabIndex        =   39
         TabStop         =   0   'False
         Top             =   690
         Width           =   915
      End
      Begin CommandButton Confirmbutton
         Caption         =   "Commit &Append"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   315
         Index           =   1
         Left            =   1380
         TabIndex        =   17
         TabStop         =   0   'False
         Top             =   690
         Width           =   1275
      End
      Begin CommandButton Confirmbutton
         Caption         =   "Commit &New"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   315
         Index           =   0
         Left            =   60
         TabIndex        =   22
         TabStop         =   0   'False
         Top             =   690
         Width           =   1275
      End
      Begin Label Label1
         BackStyle       =   0
         Caption         =   "Directory"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   195
         Left            =   60
         TabIndex        =   35
         Top             =   150
         Width           =   1335
      End
      Begin Label Dirbox
         BorderStyle     =   1
         Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
         Height          =   285
         Left            =   60
         TabIndex        =   36
         Top             =   360
         Width           =   2595
      End
      Begin Label Fileboxlabel
         BackStyle       =   0
         Caption         =   "File Name "
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   195
         Left            =   2760
         TabIndex        =   37
         Top             =   150
         Width           =   1455
      End
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   15
      Left            =   1500
      TabIndex        =   15
      Top             =   6030
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   14
      Left            =   1500
      TabIndex        =   14
      Top             =   5730
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   13
      Left            =   1500
      TabIndex        =   13
      Top             =   5430
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   12
      Left            =   1500
      TabIndex        =   12
      Top             =   5130
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   285
      Index           =   11
      Left            =   1500
      TabIndex        =   11
      Top             =   4830
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   285
      Index           =   10
      Left            =   1500
      TabIndex        =   10
      Top             =   4530
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   9
      Left            =   1500
      TabIndex        =   9
      Top             =   4230
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   8
      Left            =   1500
      TabIndex        =   8
      Top             =   3930
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   7
      Left            =   1500
      TabIndex        =   7
      Top             =   3630
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      BackColor       =   &H00FFFFFF&
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   6
      Left            =   1500
      TabIndex        =   6
      Top             =   3330
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   5
      Left            =   1500
      TabIndex        =   5
      Top             =   3030
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   4
      Left            =   1500
      TabIndex        =   4
      Top             =   2730
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   3
      Left            =   1500
      TabIndex        =   3
      Top             =   2430
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   2
      Left            =   1500
      TabIndex        =   2
      Top             =   2130
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   1
      Left            =   1500
      TabIndex        =   1
      Top             =   1830
      Visible         =   0   'False
      Width           =   2400
   End
   Begin TextBox Entry
      DataSource      =   "Datacontrol"
      Height          =   288
      Index           =   0
      Left            =   1500
      TabIndex        =   0
      Top             =   1530
      Visible         =   0   'False
      Width           =   2400
   End
   Begin CommonDialog Dialogcontrol
      Height          =   30
      Left            =   7080
      Top             =   360
      Width           =   30
   End
   Begin Data Datacontrol
      Caption         =   "Data"
      Connect         =   0
      DatabaseName    =   0
      Exclusive       =   0   'False
      Height          =   270
      Left            =   7080
      Options         =   0
      ReadOnly        =   0   'False
      RecordSource    =   0
      Top             =   780
      Visible         =   0   'False
      Width           =   2052
   End
   Begin Label Actionbox
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   195
      Left            =   1560
      TabIndex        =   38
      Top             =   30
      Width           =   1935
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   11
      Left            =   5760
      Picture         =   Editform.FRX:0302
      Top             =   1980
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   10
      Left            =   5400
      Picture         =   Editform.FRX:0484
      Top             =   1980
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   9
      Left            =   5040
      Picture         =   Editform.FRX:0606
      Top             =   1980
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   8
      Left            =   4680
      Picture         =   Editform.FRX:0788
      Top             =   1980
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   7
      Left            =   5700
      Picture         =   Editform.FRX:090A
      Top             =   1560
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   6
      Left            =   5340
      Picture         =   Editform.FRX:0A8C
      Top             =   1560
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   5
      Left            =   4980
      Picture         =   Editform.FRX:0C0E
      Top             =   1560
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   4
      Left            =   4620
      Picture         =   Editform.FRX:0D90
      Top             =   1560
      Visible         =   0   'False
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   3
      Left            =   60
      Picture         =   Editform.FRX:0F12
      Top             =   15
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   2
      Left            =   420
      Picture         =   Editform.FRX:1094
      Top             =   15
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   1
      Left            =   1140
      Picture         =   Editform.FRX:1216
      Top             =   15
      Width           =   360
   End
   Begin Image Thebutton
      Height          =   330
      Index           =   0
      Left            =   780
      Picture         =   Editform.FRX:1398
      Top             =   15
      Width           =   360
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   0
      Left            =   120
      TabIndex        =   34
      Top             =   1560
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   11
      Left            =   120
      TabIndex        =   33
      Top             =   4860
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   15
      Left            =   120
      TabIndex        =   18
      Top             =   6060
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   14
      Left            =   120
      TabIndex        =   19
      Top             =   5760
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   13
      Left            =   120
      TabIndex        =   20
      Top             =   5460
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   12
      Left            =   120
      TabIndex        =   21
      Top             =   5160
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   10
      Left            =   120
      TabIndex        =   23
      Top             =   4560
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   9
      Left            =   120
      TabIndex        =   32
      Top             =   4260
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   8
      Left            =   120
      TabIndex        =   31
      Top             =   3960
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   7
      Left            =   120
      TabIndex        =   30
      Top             =   3660
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   6
      Left            =   120
      TabIndex        =   29
      Top             =   3360
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   5
      Left            =   120
      TabIndex        =   28
      Top             =   3060
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   4
      Left            =   120
      TabIndex        =   27
      Top             =   2760
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   3
      Left            =   120
      TabIndex        =   26
      Top             =   2460
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   2
      Left            =   120
      TabIndex        =   25
      Top             =   2160
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Label Thelabel
      Alignment       =   1
      BackColor       =   &H00FFFFFF&
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00800000&
      Height          =   240
      Index           =   1
      Left            =   120
      TabIndex        =   24
      Top             =   1860
      Visible         =   0   'False
      Width           =   1260
   End
   Begin Menu Filemenu
      Caption         =   "&File"
      Begin Menu fileupdate
         Caption         =   "&Update Record"
         Shortcut        =   ^U   ' [Ctrl+U]
      End
      Begin Menu mnuUpdatecommit
         Caption         =   "Update &AND Commit"
         Shortcut        =   +{F2}   ' [Shift+F2]
      End
      Begin Menu mnuUpCoNext
         Caption         =   "Update&+Commit+Next"
         Shortcut        =   +{DEL}   ' [Shift+Del]
      End
      Begin Menu Filerestore
         Caption         =   "&Restore Record"
      End
      Begin Menu dash29
         Caption         =   "-"
      End
      Begin Menu mnuFirstRecord
         Caption         =   "&First Record"
      End
      Begin Menu mnuNextRecord
         Caption         =   "&Next Record"
      End
      Begin Menu mnuPriorRecord
         Caption         =   "&Prior Record"
      End
      Begin Menu mnuLastRecord
         Caption         =   "&Last Record"
      End
      Begin Menu dash23
         Caption         =   "-"
      End
      Begin Menu Filedeleterecord
         Caption         =   "&Delete Record"
      End
      Begin Menu dash22
         Caption         =   "-"
      End
      Begin Menu Exitmenu
         Caption         =   "E&xit"
      End
   End
   Begin Menu Editmenu
      Caption         =   "&Edit"
      Begin Menu Editundo
         Caption         =   "&Undo"
         Shortcut        =   ^Z   ' [Ctrl+Z]
      End
      Begin Menu dash2
         Caption         =   "-"
      End
      Begin Menu Editcut
         Caption         =   "Cu&t"
         Shortcut        =   ^X   ' [Ctrl+X]
      End
      Begin Menu Editcopy
         Caption         =   "&Copy"
         Shortcut        =   ^C   ' [Ctrl+C]
      End
      Begin Menu Editpaste
         Caption         =   "&Paste"
         Shortcut        =   ^V   ' [Ctrl+V]
      End
      Begin Menu dash8
         Caption         =   "-"
      End
      Begin Menu clearscreenmenu
         Caption         =   "Clear &Screen"
      End
      Begin Menu dash10
         Caption         =   "-"
      End
      Begin Menu clonemenu
         Caption         =   "C&lone Record"
      End
      Begin Menu dash9
         Caption         =   "-"
      End
      Begin Menu hardreturnmenu
         Caption         =   "&Hard Return"
      End
      Begin Menu asciimenu
         Caption         =   "&ASCII Characters"
      End
      Begin Menu dash52
         Caption         =   "-"
      End
      Begin Menu mnuAutotext
         Caption         =   "AutoTe&xt"
         Shortcut        =   {F2}   ' [F2]
      End
      Begin Menu mnuRepeat
         Caption         =   "&Repeat "
         Shortcut        =   {F3}   ' [F3]
      End
      Begin Menu mnuCreateTemplate
         Caption         =   "Create Template"
      End
      Begin Menu mnuPostTemplate
         Caption         =   "Post Template"
         Shortcut        =   ^{F4}   ' [Ctrl+F4]
      End
      Begin Menu mnuIncr
         Caption         =   "&Increment ImageFile"
         Shortcut        =   ^I   ' [Ctrl+I]
      End
   End
   Begin Menu searchsubmenu
      Caption         =   "&Search"
   End
   Begin Menu menumenu
      Caption         =   "&Menu"
      Begin Menu mnuDatabase
         Caption         =   "&Database Selection"
         Shortcut        =   {F9}   ' [F9]
      End
      Begin Menu mnuSQLQuery
         Caption         =   "&Query"
         Shortcut        =   {F8}   ' [F8]
      End
      Begin Menu mnuImaging
         Caption         =   "&Imaging"
         Shortcut        =   ^{F1}   ' [Ctrl+F1]
      End
   End
   Begin Menu mnuWindows
      Caption         =   "&Windows"
      WindowList      =   -1   'True
   End
   Begin Menu helpmenu
      Caption         =   "&Help"
      Begin Menu helpsubmenu
         Caption         =   "Online &Help"
      End
      Begin Menu mnuTechInfo
         Caption         =   "&TechInfo"
      End
      Begin Menu mnuSupport
         Caption         =   "Technical &Support"
      End
   End
   Begin Menu popupchoicemenu
      Caption         =   "Popup"
      Visible         =   0   'False
      Begin Menu popup
         Caption         =   "Popup"
         Index           =   0
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Editform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Editform] [event-tail] ff23 00000000000000000000000091240000012500005924000000000000000000000000000000000000c92400000000 (raw, not a design property)
' [Editform] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Filenamebox] [event-tail] ff17 792300000000b1230000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Autodub] [event-tail] ff11 191f0000000000000000000000000000000000000000 (raw, not a design property)
' [Autodelete] [event-tail] ff11 e11e0000000000000000000000000000000000000000 (raw, not a design property)
' [Asciilist] [event-tail] ff12 711e00000000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Dubbutton] [event-tail] ff11 d9200000000000000000000000000000000000000000 (raw, not a design property)
' [Nextnumberbox] [event-tail] ff11 29290000000000000000000000000000000000000000 (raw, not a design property)
' [Confirmbutton] [event-tail] ff11 31200000000000000000000000000000000000000000 (raw, not a design property)
' [Confirmbutton] [event-tail] ff11 31200000000000000000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Dirbox] [event-tail] ff12 0000a1200000000000000000000000000000000000000000 (raw, not a design property)
' [Fileboxlabel] [event-tail] ff0  (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Entry] [event-tail] ff17 0000000000002922612299220000000000000000d122000000000000000000000000 (raw, not a design property)
' [Dialogcontrol] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [Dialogcontrol] [event-tail] ff0  (raw, not a design property)
' [Datacontrol] [event-tail] ff8 00000000692000000000000000000000 (raw, not a design property)
' [Actionbox] [event-tail] ff0  (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thebutton] [event-tail] ff7 c11f000000000000d129092a0000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Thelabel] [event-tail] ff12 0000412a0000000000000000000000000000000000000000 (raw, not a design property)
' [Filemenu] [event-tail] ff0  (raw, not a design property)
' [Filemenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [fileupdate] [event-tail] ff1 2124 (raw, not a design property)
' [fileupdate] [structural] prop_8 = 21 (Shortcut code, encoded as Shortcut line below)
' [mnuUpdatecommit] [event-tail] ff1 f128 (raw, not a design property)
' [mnuUpdatecommit] [structural] prop_8 = 50 (Shortcut code, encoded as Shortcut line below)
' [mnuUpCoNext] [event-tail] ff1 b928 (raw, not a design property)
' [mnuUpCoNext] [structural] prop_8 = 74 (Shortcut code, encoded as Shortcut line below)
' [Filerestore] [event-tail] ff1 e923 (raw, not a design property)
' [dash29] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuFirstRecord] [event-tail] ff1 5126 (raw, not a design property)
' [mnuNextRecord] [event-tail] ff1 3127 (raw, not a design property)
' [mnuPriorRecord] [event-tail] ff1 a127 (raw, not a design property)
' [mnuLastRecord] [event-tail] ff1 f926 (raw, not a design property)
' [dash23] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [Filedeleterecord] [event-tail] ff1 4123 (raw, not a design property)
' [dash22] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [Exitmenu] [event-tail] ff1 0923 (raw, not a design property)
' [Editmenu] [event-tail] ff1 8121 (raw, not a design property)
' [Editmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Editundo] [event-tail] ff1 f121 (raw, not a design property)
' [Editundo] [structural] prop_8 = 26 (Shortcut code, encoded as Shortcut line below)
' [dash2] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [Editcut] [event-tail] ff1 4921 (raw, not a design property)
' [Editcut] [structural] prop_8 = 24 (Shortcut code, encoded as Shortcut line below)
' [Editcopy] [event-tail] ff1 1121 (raw, not a design property)
' [Editcopy] [structural] prop_8 = 3 (Shortcut code, encoded as Shortcut line below)
' [Editpaste] [event-tail] ff1 b921 (raw, not a design property)
' [Editpaste] [structural] prop_8 = 22 (Shortcut code, encoded as Shortcut line below)
' [dash8] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [clearscreenmenu] [event-tail] ff1 891f (raw, not a design property)
' [dash10] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [clonemenu] [event-tail] ff1 f91f (raw, not a design property)
' [dash9] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [hardreturnmenu] [event-tail] ff1 3925 (raw, not a design property)
' [asciimenu] [event-tail] ff1 a91e (raw, not a design property)
' [dash52] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [mnuAutotext] [event-tail] ff1 a925 (raw, not a design property)
' [mnuAutotext] [structural] prop_8 = 28 (Shortcut code, encoded as Shortcut line below)
' [mnuRepeat] [event-tail] ff1 d927 (raw, not a design property)
' [mnuRepeat] [structural] prop_8 = 29 (Shortcut code, encoded as Shortcut line below)
' [mnuCreateTemplate] [event-tail] ff1 e125 (raw, not a design property)
' [mnuPostTemplate] [event-tail] ff1 6927 (raw, not a design property)
' [mnuPostTemplate] [structural] prop_8 = 41 (Shortcut code, encoded as Shortcut line below)
' [mnuIncr] [event-tail] ff1 c126 (raw, not a design property)
' [mnuIncr] [structural] prop_8 = 9 (Shortcut code, encoded as Shortcut line below)
' [searchsubmenu] [event-tail] ff1 9929 (raw, not a design property)
' [menumenu] [event-tail] ff0  (raw, not a design property)
' [menumenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [mnuDatabase] [event-tail] ff1 1926 (raw, not a design property)
' [mnuDatabase] [structural] prop_8 = 35 (Shortcut code, encoded as Shortcut line below)
' [mnuSQLQuery] [event-tail] ff1 1128 (raw, not a design property)
' [mnuSQLQuery] [structural] prop_8 = 34 (Shortcut code, encoded as Shortcut line below)
' [mnuImaging] [event-tail] ff1 8926 (raw, not a design property)
' [mnuImaging] [structural] prop_8 = 38 (Shortcut code, encoded as Shortcut line below)
' [mnuWindows] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [helpsubmenu] [event-tail] ff1 7125 (raw, not a design property)
' [mnuTechInfo] [event-tail] ff1 8128 (raw, not a design property)
' [mnuSupport] [event-tail] ff1 4928 (raw, not a design property)
' [popupchoicemenu] [event-tail] ff0  (raw, not a design property)
' [popupchoicemenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [popup] [event-tail] ff1 6129 (raw, not a design property)

Sub Asciilist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg8_0044 = "(none)")) Then  ' @0x2
        var_seg8_0044.prop_09 = (0)  ' @0x20
    Else
        local_004e = var_seg8_004a(var_seg8_0028).prop_19  ' @0x38
        var_seg8_004a(var_seg8_0028) = ((Left$(var_seg8_004a(var_seg8_0028), local_004e) & Chr$((var_seg8_0044.prop_13 + 160))) & Mid$(var_seg8_004a(var_seg8_0028), (local_004e + 1)))  ' @0x4e
        var_seg8_004a(var_seg8_0028).prop_19 = (local_004e + 1)  ' @0xb0
        var_seg8_0044.prop_09 = (0)  ' @0xcc
    End If
End Sub

Sub asciimenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xe2
    var_seg8_0044.prop_05 = 480  ' @0xe8
    var_seg8_0044.prop_04 = (0)  ' @0xf8
    var_seg8_0044.prop_09 = -1  ' @0x106
    var_seg8_0028 = var_seg8_0054.prop_06  ' @0x114
    If ((var_seg8_0044.prop_12 = (0))) Then  ' @0x124
        var_seg8_0044.method_2("(none)")  ' @0x138；method_2 推定 AddItem（Tier B 名稱）
        For var_seg8_0058 = 161 To 255  ' @0x16a
            var_seg8_0044.method_2((Chr$(32) & Chr$(local_0058)))  ' @0x182；method_2 推定 AddItem（Tier B 名稱）
        Next var_seg8_0058  ' @0x1ba
    End If
End Sub

Sub Autodelete_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_005c = Timer()  ' @0x1d2
    If ((var_seg8_0062 = 1)) Then  ' @0x1dc
        var_seg8_0062.prop_04 = QBColor(4)  ' @0x1ec
        MsgBox "Auto-Delete is activated.  The source files will be deleted automatically.", 49, "Auto-Delete"  ' @0x1fc
    Else
        var_seg8_0062.prop_04 = QBColor(0)  ' @0x272
    End If
End Sub

Sub Autodub_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0066 = Timer()  ' @0x28e
    If ((var_seg8_006c = 1)) Then  ' @0x298
        var_seg8_0074 = Editform_Proc4(var_seg8_004a(global_0070))  ' @0x2a8；間接呼叫 id2 模板命中 desc=0x1f50
    Else
        var_seg8_0074 = ""  ' @0x2d4
    End If
End Sub

Function Editform_Proc4(ByVal arg1 As String) As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7+heap 模板參數描述子掃描v2（唯一 seq，參數數/順序/槽寬證實；型別 tag/存取形分類證實）；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x3a0  ' @0x2f2
    var_seg8_007c = Left$(var_seg8_007c, (Len(var_seg8_007c) - 4))  ' @0x2f8
    For var_seg8_007e = 1 To 9  ' @0x318
        local_0082 = Right$(var_seg8_007c, local_007e)  ' @0x32c
        If ((Left$(local_0082, 1) = "\")) Then  ' @0x340
            local_0086 = Mid$(local_0082, 2)  ' @0x364
            GoTo Label_0390  ' 保留標籤：user_goto_or_exit_unknown；@0x37a
        End If
    Next var_seg8_007e  ' @0x384
    Label_0390:  ' 保留標籤（結構化證據不足）
    local_0078 = UCase$(local_0086)  ' @0x390
End Function

Sub clearscreenmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Thebutton_Click(0)  ' @0x3b6
End Sub

Sub clonemenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x3cc
    array_free_desc(var_seg8_008a)  ' @0x3d2
    For var_seg8_0090 = (0) To 15  ' @0x3dc
        var_seg8_008a(local_0090) = var_seg8_004a(local_0090)  ' @0x3f2
    Next var_seg8_0090  ' @0x40a
    var_seg8_0096.prop_15.method_37()  ' @0x416
    var_seg8_0096.prop_15.method_32()  ' @0x438
    var_seg8_0096.prop_15.method_29()  ' @0x45a
    For var_seg8_0090 = (0) To 15  ' @0x47c
        var_seg8_004a(local_0090) = var_seg8_008a(local_0090)  ' @0x492
    Next var_seg8_0090  ' @0x4aa
    var_seg8_004a((0)).method_19()  ' @0x4b6
End Sub

Sub Confirmbutton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x944  ' @0x4e2
    If ((LTrim$(var_seg8_0074) = "")) Then  ' @0x4e8
        MsgBox "Please enter file name.", 0, -1  ' @0x508
        var_seg8_0074.method_19()  ' @0x530
    ElseIf ((LTrim$(var_seg8_009c) = "")) Then  ' @0x558
        MsgBox "Please specify directory", 0, -1  ' @0x578
    Else
        On Error GoTo @0xfffe  ' @0x5ac
        local_00a0 = (((var_seg8_009c & var_seg8_0074) & ".") & var_seg8_009e)  ' @0x5b2
        Err = 0  ' @0x5d6
        local_00a4 = Dir$(local_00a0)  ' @0x5dc
        If ((local_00a4 > (0))) Then  ' @0x5ec
            local_00a8 = 1  ' @0x5fc
        End If
        On Error GoTo @0x944  ' @0x60a
        If ((local_009a = 0)) = False Then GoTo @0x6d2  ' 保留標籤：target_mid_stmt；@0x610
        If ((local_00a8 = 1)) = False Then GoTo Label_06ce  ' 保留標籤：external_entry_into_body；@0x61e
        If (((UCase$(var_seg8_009e) = "TIF") Or (local_00ac = "DCX"))) = False Then GoTo Label_06ce  ' 保留標籤：external_entry_into_body；@0x62e
        If ((MsgBox("File already exists.  OK to append as a NEW PAGE?", 33, -1) = 2)) = False Then GoTo Label_06ce  ' 保留標籤：external_entry_into_body；@0x666
        global_00b0 = 1  ' @0x6b4
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x6bc
        Label_06ce:  ' 保留標籤（結構化證據不足）
        GoTo Label_07f0  ' 保留標籤：branch_semantics_unverified；@0x6ce
        If ((local_009a = 1)) = False Then GoTo Label_07f0  ' 保留標籤：unreachable_part
        If (((UCase$(var_seg8_009e) <> "TIF") And (local_00ac <> "DCX"))) = False Then GoTo Label_0784  ' 保留標籤：external_entry_into_body；@0x6e0
        If ((MsgBox((("Pages not supported for " & UCase$(var_seg8_009e)) & " format."), 33, -1) = 2)) = False Then GoTo Label_0784  ' 保留標籤：external_entry_into_body；@0x718
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x776
        Label_0784:  ' 保留標籤（結構化證據不足）
        If ((local_00a8 = (0))) = False Then GoTo Label_07f0  ' 保留標籤：external_entry_into_body；@0x784
        If ((MsgBox("File does not exist.  OK to create new file?", 33, -1) = 2)) = False Then GoTo Label_07f0  ' 保留標籤：external_entry_into_body；@0x794
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x7de
        Label_07f0:  ' 保留標籤（結構化證據不足）
        Err = 0  ' @0x7f0
        global_00b4.prop_03 = (0)  ' @0x7f6
        global_00b4.prop_03 = (0)  ' @0x808
        global_00b4.prop_03 = (global_00b4.prop_03.prop_18 - 1)  ' @0x81a
        global_00b4.prop_03 = (global_00b4.prop_03.prop_19 - 1)  ' @0x83a
        global_00b4.prop_03 = 2  ' @0x85a
        global_00b4.prop_03 = 5  ' @0x86c
        global_00b4.prop_03 = 1  ' @0x87e
        global_00b4.prop_03 = local_00a0  ' @0x890
        If ((global_00b4.prop_03.prop_39 = (0))) Then  ' @0x8a2
            var_seg8_004a(global_0070) = local_00a0  ' @0x8ba
            global_00b4.prop_03 = local_00a0  ' @0x8cc
            global_00b4.prop_00 = local_00a0  ' @0x8de
            global_00b8.method_vt30()  ' @0x8ec；vtable offset 0x30 method，名稱未定
        Else
            MsgBox global_00b4.prop_03.prop_3a, 0, -1  ' @0x8fa
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x910
        End If
        If ((var_seg8_0062 = 1)) Then  ' @0x91a
            Kill global_00b4.prop_03.prop_17  ' @0x92a
        End If
        Err = 0  ' @0x940
        If ((Err <> 0)) Then  ' @0x94c
            global_00b0 = 1  ' @0x958
            MsgBox Error$(Err), 0, -1  ' @0x960
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Datacontrol_Validate(Action As Integer, Save As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Data（推定），index 2）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x982
    If ((Err <> 0)) Then  ' @0x988
        MsgBox Error$(Err), 0, -1  ' @0x994
    End If
End Sub

Sub Dirbox_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_00c0.method_15()  ' @0x9b6；method_15 推定 Show（Tier B 名稱）
End Sub

Sub Dubbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg8_0074 = Editform_Proc4(var_seg8_004a(global_0070))  ' @0x9e0；間接呼叫 id2 模板命中 desc=0x1f50
End Sub

Sub Editcopy_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xa0e
    global_00c4.method_12()  ' @0xa14；method_12 推定 Clear（Tier B 名稱）
    global_00c4.method_10(var_seg8_0054.prop_03)  ' @0xa32
End Sub

Sub Editcut_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xa68
    global_00c4.method_12()  ' @0xa6e；method_12 推定 Clear（Tier B 名稱）
    global_00c4.method_10(var_seg8_0054.prop_03)  ' @0xa8c
    var_seg8_0054 = ""  ' @0xaba
End Sub

Sub Editmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xad8
    If ((global_00c4.method_8() <> "")) Then  ' @0xade；method id 原始編碼 0xc008
        var_seg8_00c8.prop_05 = -1  ' @0xb10
    Else
        var_seg8_00c8.prop_05 = (0)  ' @0xb24
    End If
    If ((var_seg8_0054.prop_03 = "")) Then  ' @0xb36
        var_seg8_00ce.prop_05 = (0)  ' @0xb52
        var_seg8_00d4.prop_05 = (0)  ' @0xb60
    Else
        var_seg8_00ce.prop_05 = -1  ' @0xb74
        var_seg8_00d4.prop_05 = -1  ' @0xb82
    End If
    If ((sendmessage(var_seg8_0054.prop_05, var_seg8_00d8, 0, 0) <> 0)) Then  ' @0xb94；間接呼叫 id2 模板命中 desc=0x6b8
        var_seg8_00de.prop_05 = -1  ' @0xbc2
    Else
        var_seg8_00de.prop_05 = (0)  ' @0xbd6
    End If
End Sub

Sub Editpaste_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xbf0
    var_seg8_0054 = global_00c4.method_8()  ' @0xbf6；method id 原始編碼 0xc008
End Sub

Sub Editundo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xc2a
    local_00e4 = sendmessage(var_seg8_0054.prop_05, var_seg8_00e2, 0, 0)  ' @0xc30；間接呼叫 id2 模板命中 desc=0x6b8
End Sub

Sub Entry_GotFocus(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg8_004a(local_00e8).prop_02 = 8454143  ' @0xc62
    local_00f0 = var_seg8_00ec(local_00e8)  ' @0xc7c
    local_00f4 = var_seg8_004a(local_00e8).prop_12  ' @0xc8e
End Sub

Sub Entry_KeyDown(ByVal Index As Integer, KeyCode As Integer, ByVal Shift As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0xcac
    If ((local_00fa = 38)) = False Then GoTo @0xcf0  ' 保留標籤：target_mid_stmt；@0xcb2
    var_seg8_004a((local_00f8 - 1)).method_19()  ' @0xcc2
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xcec
    If ((local_00fa = 40)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    var_seg8_004a((local_00f8 + 1)).method_19()  ' @0xd00
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Entry_KeyPress(ByVal Index As Integer, KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0100 = 13)) Then  ' @0xd36
        local_0100 = 0  ' @0xd46
        SendKeys "{tab}", 0  ' @0xd4e
    End If
End Sub

Sub Entry_LostFocus(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0xd6e
    var_seg8_0044.prop_09 = (0)  ' @0xd74
    var_seg8_004a(local_0102).prop_02 = QBColor(15)  ' @0xd82
    If ((LTrim$(var_seg8_004a(local_0102)) = "")) Then  ' @0xd9c
        var_seg8_004a(local_0102) = ""  ' @0xdc4
    Else
        var_seg8_0024(var_seg8_010c).prop_07  ' @0xde8
        If ((var_seg8_0106(local_0102).prop_03 < 8)) = False Then GoTo @0xe62  ' 保留標籤：target_mid_stmt；@0xdfe
        If ((Not (var_seg8_004a(local_0102) <> 0))) Then  ' @0xe1a
            Beep  ' @0xe30
            var_seg8_004a(local_0102).method_19()  ' @0xe34
        End If
        GoTo Label_0ec6  ' 保留標籤：branch_semantics_unverified；@0xe5e
        If ((var_seg8_0106(local_0102).prop_03 = 8)) = False Then GoTo Label_0ec6  ' 保留標籤：unreachable_part
        If ((Not var_seg8_004a(local_0102))) Then  ' @0xe7e
            Beep  ' @0xe94
            var_seg8_004a(local_0102).method_19()  ' @0xe98
        End If
        Label_0ec6:  ' 保留標籤（結構化證據不足）
        var_seg8_004a(local_0102).prop_02 = QBColor(15)  ' @0xec6
    End If
    var_seg8_0024(var_seg8_010c).prop_07  ' @0xee0
End Sub

Sub Exitmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
End Sub

Sub Filedeleterecord_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0xefc
    If ((MsgBox("Are you sure you want to delete this record?", 33, -1) = 1)) Then  ' @0xf02
        var_seg8_0096.prop_15.method_24()  ' @0xf4c
        var_seg8_0096.prop_15.method_33()  ' @0xf72
    End If
End Sub

Sub Filenamebox_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0112 = local_010e  ' @0xfa0
End Sub

Sub Filenamebox_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg8_009c = "")) Then  ' @0xfb2
        global_00c0.method_15()  ' @0xfca；method_15 推定 Show（Tier B 名稱）
    End If
End Sub

Sub Filerestore_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg8_0096.method_43()  ' @0xff8
End Sub

Sub fileupdate_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Thebutton_Click(1)  ' @0x101e
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1034
    If ((var_seg8_0032 = global_00b4.prop_03.prop_17)) Then  ' @0x103a
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg8_0032 = global_00b4.prop_03.prop_17  ' @0x105c
        local_0116 = (((("Select * FROM [" & var_seg8_010c) & "] WHERE [Imagefile] = '") & var_seg8_0114) & "'")  ' @0x106e
        var_seg8_0096.prop_18 = local_0116  ' @0x10cc
        var_seg8_0096.method_4()  ' @0x10da
        If ((var_seg8_0096.prop_15.prop_09 And var_seg8_0096.prop_15.prop_0a)) Then  ' @0x10f8
            var_seg8_0096.prop_15.method_29()  ' @0x1118
            var_seg8_011c(2).prop_08 = -1  ' @0x113a
            var_seg8_011c(3).prop_08 = -1  ' @0x114e
            If ((global_00b4.prop_03.prop_0b <> "")) Then  ' @0x1162
                var_seg8_004a(global_0070) = global_00b4.prop_03.prop_0b  ' @0x1182
            Else
                var_seg8_004a(global_0070) = global_00b4.prop_03.prop_17  ' @0x11a2
            End If
            If ((var_seg8_006c.prop_13 = 1)) Then  ' @0x11c0
                var_seg8_0074 = Editform_Proc4(var_seg8_004a(global_0070))  ' @0x11d4；間接呼叫 id2 模板命中 desc=0x1f50
            End If
        Else
            var_seg8_0096.prop_15.method_32()  ' @0x1208
            local_0120 = var_seg8_0096.prop_15.prop_02  ' @0x122a
            If ((local_0120 > 1)) Then  ' @0x123c
                var_seg8_011c(2).prop_08 = -1  ' @0x124c
                var_seg8_011c(3).prop_08 = -1  ' @0x1260
                global_0126.prop_00 = "Index Database"  ' @0x1274
            Else
                var_seg8_011c(2).prop_08 = (0)  ' @0x129e
                var_seg8_011c(3).prop_08 = (0)  ' @0x12b2
                global_0126.prop_00 = "Index Database"  ' @0x12c6
            End If
            If ((global_00b4.prop_03.prop_0b <> "")) Then  ' @0x12ee
                var_seg8_004a(global_0070) = global_00b4.prop_03.prop_0b  ' @0x130e
            Else
                var_seg8_004a(global_0070) = global_00b4.prop_03.prop_17  ' @0x132e
            End If
            local_0128 = Timer()  ' @0x134c
            If ((var_seg8_006c.prop_13 = 1)) Then  ' @0x1356
                var_seg8_0074 = Editform_Proc4(var_seg8_004a(global_0070))  ' @0x136a；間接呼叫 id2 模板命中 desc=0x1f50
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0132 = 1  ' @0x139c
    global_0134 = var_seg8_010c  ' @0x13a4
    local_0136 = (0)  ' @0x13ae
    global_0070 = 0  ' @0x13b8
    On Error GoTo @0xfffe  ' @0x13c0
    If (((var_seg8_013a = "") Or (var_seg8_010c = ""))) Then  ' @0x13c6
        MsgBox "Please select the database.", 0, -1  ' @0x13f2
        global_0126.method_vt30()  ' @0x141e；vtable offset 0x30 method，名稱未定
        global_013e.method_15()  ' @0x1426；method_15 推定 Show（Tier B 名稱）
    Else
        Err = 0  ' @0x1452
        LoadPicture(frame_space)  ' partial @0x1458；堆疊殘留 4 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
        var_seg8_001e.prop_06  ' @0x1474
        If ((Err <> 0)) Then  ' @0x1484
            MsgBox "Please select the database.", 0, -1  ' @0x1490
            global_0126.method_vt30()  ' @0x14bc；vtable offset 0x30 method，名稱未定
            global_013e.method_15()  ' @0x14c4；method_15 推定 Show（Tier B 名稱）
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x14e6
        Else
            global_0142.prop_08 = 11  ' @0x14f2
            var_seg8_0024(var_seg8_010c).prop_07  ' @0x1502
            global_0148 = global_0146.prop_00  ' @0x1518
            local_014a = global_0148  ' @0x1528
            var_seg8_0096.prop_13 = var_seg8_013a  ' @0x1534
            var_seg8_0096.prop_18 = var_seg8_010c  ' @0x1542
            For var_seg8_014e = (0) To 15  ' @0x1550
                var_seg8_004a(local_014e).prop_09 = (0)  ' @0x1566
                var_seg8_00ec(local_014e) = ""  ' @0x157a
            Next var_seg8_014e  ' @0x1592
            local_0152 = Timer()  ' @0x159e
            On Error GoTo @0xfffe  ' @0x15a8
            For var_seg8_014e = (0) To (global_0148 - 1)  ' @0x15ae
                var_seg8_00ec(local_014e) = var_seg8_0001.prop_04  ' @0x15c8
                If ((UCase$(var_seg8_0001.prop_04) = "IMAGEFILE")) Then  ' @0x15e2
                    global_0070 = local_014e  ' @0x1614
                End If
                var_seg8_004a(local_014e).prop_2a = var_seg8_00ec(local_014e)  ' @0x1624
                If ((var_seg8_0001.prop_03 = 12)) = False Then GoTo @0x1674  ' 保留標籤：target_mid_stmt；@0x163e
                var_seg8_004a(local_014e).prop_06 = 5140  ' @0x165a
                GoTo Label_172e  ' 保留標籤：branch_semantics_unverified；@0x1670
                If ((var_seg8_0001.prop_03 = 10)) = False Then GoTo Label_1714  ' 保留標籤：unreachable_part
                local_012c = var_seg8_0001.prop_06  ' @0x168e
                If ((local_012c < 50)) Then  ' @0x16a4
                    var_seg8_004a(local_014e).prop_06 = ((local_012c * 100) + 240)  ' @0x16b4
                Else
                    var_seg8_004a(local_014e).prop_06 = 5140  ' @0x16de
                End If
                var_seg8_004a(local_014e).prop_25 = local_012c  ' @0x16f8
                GoTo Label_172e  ' 保留標籤：user_goto_or_exit_unknown；@0x170e
                Label_1714:  ' 保留標籤（結構化證據不足）
                var_seg8_004a(local_014e).prop_06 = 900  ' @0x1714
                Label_172e:  ' 保留標籤（結構化證據不足）
                If ((local_012e < (var_seg8_004a(local_014e).prop_04 + var_seg8_004a(local_014e).prop_06))) Then  ' @0x172e
                    local_012e = (var_seg8_004a(local_014e).prop_04 + var_seg8_004a(local_014e).prop_06)  ' @0x175c
                End If
                If ((local_0130 < var_seg8_004a(local_014e).prop_05)) Then  ' @0x1788
                    local_0130 = var_seg8_004a(local_014e).prop_05  ' @0x17a4
                End If
            Next var_seg8_014e  ' @0x17be
            For var_seg8_014e = (0) To (global_0148 - 1)  ' @0x17ca
                var_seg8_00ec(local_014e).prop_0a = -1  ' @0x17e4
                var_seg8_004a(local_014e).prop_09 = -1  ' @0x17f8
            Next var_seg8_014e  ' @0x180c
            If ((local_012e < 4530)) Then  ' @0x1818
                local_012e = 4530  ' @0x1828
            End If
            var_seg8_002e = (local_012e + 180)  ' @0x1836
            var_seg8_002c = (local_0130 + 780)  ' @0x1846
            If ((var_seg8_002c < 3720)) Then  ' @0x1856
                var_seg8_002c = 3720  ' @0x1866
            End If
            var_seg8_0096.method_4()  ' @0x1874
            For var_seg8_014e = (0) To (global_0148 - 1)  ' @0x1892
                var_seg8_00ec(local_014e).prop_0a = -1  ' @0x18ac
                var_seg8_004a(local_014e).prop_09 = -1  ' @0x18c0
            Next var_seg8_014e  ' @0x18d4
            var_seg8_004a(local_0136).method_19()  ' @0x18e0
            var_seg8_0096.prop_15.method_29()  ' @0x1904
        End If
        var_seg8_0074 = var_seg8_0112  ' @0x192a
        var_seg8_004a(global_0070) = global_00b4.prop_03.prop_0b  ' @0x1934
        var_seg8_004a(global_0070) = global_00b4.prop_03.prop_0b  ' @0x194e
        var_seg8_0158 = var_seg8_002e  ' @0x1968
        var_seg8_015e = var_seg8_002c  ' @0x1974
        var_seg8_011c(2).prop_03 = (var_seg8_011c(3).prop_03 + var_seg8_011c(3).prop_05)  ' @0x1980
        var_seg8_011c((0)).prop_03 = (var_seg8_011c(2).prop_03 + var_seg8_011c(2).prop_05)  ' @0x19ae
        var_seg8_011c(1).prop_03 = (var_seg8_011c((0)).prop_03 + var_seg8_011c((0)).prop_05)  ' @0x19dc
        var_seg8_0164 = ((global_0142.prop_02 - var_seg8_0158) - 60)  ' @0x1a0a
        var_seg8_016a = 15  ' @0x1a26
        var_seg8_0170.prop_03 = 12632256  ' @0x1a32
        global_0142.prop_08 = (0)  ' @0x1a44
        On Error GoTo @0xfffe  ' @0x1a52
        local_0174 = FreeFile()  ' @0x1a58
        Open (var_seg8_0178 & "defaults.txt") For mode_1 As #local_0174  ' @0x1a62
        Input #file, var_seg8_017a  ' @0x1a8e
        Input #file, var_seg8_017e  ' @0x1aa2
        Input #file, var_seg8_0182  ' @0x1ab6
        If ((LTrim$(local_017a) <> "")) Then  ' @0x1aca
            If ((Right$(local_017a, 1) = "\")) Then  ' @0x1aea
                local_017a = Left$(local_017a, (Len(local_017a) - 1))  ' @0x1b0e
            End If
            var_seg8_0170 = UCase$(local_017a)  ' @0x1b34
        End If
        global_009e = var_seg8_0186(Val(local_017e))  ' @0x1b4a
        global_0126 = (("File Name (" & UCase$(var_seg8_009e)) & ")")  ' @0x1b60
        var_seg8_006c.prop_13 = Val(local_0182)  ' @0x1b9c
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_MouseMove(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg8_0196 = ""  ' @0x1bb8
    var_seg8_0196 = ""  ' @0x1bca
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_0132 = 0  ' @0x1be4
End Sub

Sub hardreturnmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1bf4
    local_019c = var_seg8_0054.prop_01  ' @0x1bfa
    var_seg8_0054 = (((Left$(var_seg8_0054, local_019c) & Chr$(13)) & Chr$(10)) & Mid$(var_seg8_0054, (local_019c + 1)))  ' @0x1c08
    var_seg8_0054 = (local_019c + 2)  ' @0x1c4c
End Sub

Sub helpsubmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x1c68
End Sub

Sub mnuAutotext_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_01a2 = seg5_Proc0()  ' @0x1c84；間接呼叫 id2 模板命中 desc=0x6f0
End Sub

Sub mnuCreateTemplate_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1c9a
    For var_seg8_01a6 = (0) To 15  ' @0x1ca0
        var_seg8_01aa(local_01a6) = var_seg8_004a(local_01a6)  ' @0x1cb6
    Next var_seg8_01a6  ' @0x1cce
End Sub

Sub mnuDatabase_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_013e.method_15()  ' @0x1ce2；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuFirstRecord_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1d0c
    If ((var_seg8_0096.prop_15.prop_0a And var_seg8_0096.prop_15.prop_09)) Then  ' @0x1d12
        var_seg8_004a((0)).method_19()  ' @0x1d32
    Else
        var_seg8_0096.prop_15.method_31()  ' @0x1d60
    End If
End Sub

Sub mnuImaging_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    For var_seg8_01b0 = (0) To (global_01b6.prop_fd - 1)  ' @0x1d8a
        If ((Val(var_seg8_0001.prop_2f) <> 0#)) Then  ' @0x1da8
            local_01b8 = 1  ' @0x1dc6
            GoTo Label_1de6  ' 保留標籤：user_goto_or_exit_unknown；@0x1dd0
        End If
    Next var_seg8_01b0  ' @0x1dda
    Label_1de6:  ' 保留標籤（結構化證據不足）
    If ((local_01b8 <> 1)) Then  ' @0x1de6
        local_01be = seg4_Proc1()  ' @0x1df6；間接呼叫 id2 模板命中 desc=0x560
        Set var_seg8_00b4 = var_seg8_01c4(local_01be)  ' @0x1e06
        global_00b4.prop_2f = local_01be  ' @0x1e1a
        Call seg4_Proc3()  ' @0x1e28
    End If
End Sub

Sub mnuIncr_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_01cc = seg5_Proc1(var_seg8_004a(global_0070))  ' @0x1e3c；間接呼叫 id2 模板命中 desc=0x728
    If ((local_01cc <> "")) Then  ' @0x1e62
        var_seg8_004a(global_0070) = local_01cc  ' @0x1e7a
    End If
End Sub

Sub mnuLastRecord_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1e98
    If ((var_seg8_0096.prop_15.prop_0a And var_seg8_0096.prop_15.prop_09)) Then  ' @0x1e9e
        var_seg8_004a((0)).method_19()  ' @0x1ebe
    Else
        var_seg8_0096.prop_15.method_32()  ' @0x1eec
    End If
End Sub

Sub mnuNextRecord_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1f16
    If ((var_seg8_0096.prop_15.prop_0a And var_seg8_0096.prop_15.prop_09)) Then  ' @0x1f1c
        var_seg8_004a((0)).method_19()  ' @0x1f3c
    Else
        var_seg8_0096.prop_15.method_33()  ' @0x1f6a
        If ((var_seg8_0096.prop_15.prop_09 = -1)) Then  ' @0x1f8c
            var_seg8_0096.prop_15.method_32()  ' @0x1fa4
        End If
    End If
End Sub

Sub mnuPostTemplate_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1fd2
    For var_seg8_01d0 = (0) To 15  ' @0x1fd8
        If ((local_01d0 = global_0070)) Then  ' @0x1fee
            If ((var_seg8_004a(local_01d0) = "")) Then  ' @0x2000
                var_seg8_004a(local_01d0) = var_seg8_01aa(local_01d0)  ' @0x201e
            End If
        Else
            var_seg8_004a(local_01d0) = var_seg8_01aa(local_01d0)  ' @0x2040
        End If
    Next var_seg8_01d0  ' @0x205c
End Sub

Sub mnuPriorRecord_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x2070
    If ((var_seg8_0096.prop_15.prop_0a And var_seg8_0096.prop_15.prop_09)) Then  ' @0x2076
        var_seg8_004a((0)).method_19()  ' @0x2096
    Else
        var_seg8_0096.prop_15.method_34()  ' @0x20c4
        If ((var_seg8_0096.prop_15.prop_0a = -1)) Then  ' @0x20e6
            var_seg8_0096.prop_15.method_31()  ' @0x20fe
        End If
    End If
End Sub

Sub mnuRepeat_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x212c
    var_seg8_0054 = var_seg8_01d4(var_seg8_0054.prop_06)  ' @0x2132
    SendKeys "{tab}", 0  ' @0x2148
End Sub

Sub mnuSQLQuery_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_01dc.method_15()  ' @0x2164；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuSupport_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_01e0.method_15()  ' @0x218e；method_15 推定 Show（Tier B 名稱）
End Sub

Sub mnuTechInfo_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_01e8 = ((((((("Application: " & var_seg8_01e2) & " ") & var_seg8_01e4) & Chr$(13)) & Chr$(10)) & "Registration ") & var_seg8_01e6)  ' @0x21b8
    MsgBox local_01e8, 64, "TechInfo"  ' @0x2222
End Sub

Sub mnuUpCoNext_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x2366  ' @0x224a
    global_00b0 = 0  ' @0x2250
    If (((var_seg8_0170 = "") Or (LTrim$(var_seg8_0074) = ""))) Then  ' @0x2258
        MsgBox "Filename is missing", 0, -1  ' @0x228c
    Else
        Call Confirmbutton_Click(0)  ' @0x22ba
        local_01ec = Timer()  ' @0x22c8
        If ((global_00b0 = 1)) Then  ' @0x22d2
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            Call Thebutton_Click(1)  ' @0x22ea
            local_01ec = Timer()  ' @0x22f8
            If ((global_00b0 = 1)) Then  ' @0x2302
                GoTo Label_end  ' 空 Then 本體（原 GoTo join）
            Else
                Call seg5_Proc2()  ' @0x231a
                local_01ec = Timer()  ' @0x2322
                If ((global_00b0 = 1)) Then  ' @0x232c
                    GoTo Label_end  ' 空 Then 本體（原 GoTo join）
                Else
                    global_0126.method_15()  ' @0x2344；method_15 推定 Show（Tier B 名稱）
                End If
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub mnuUpdatecommit_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x2442  ' @0x237c
    global_00b0 = 0  ' @0x2382
    If (((var_seg8_0170 = "") Or (LTrim$(var_seg8_0074) = ""))) Then  ' @0x238a
        MsgBox "Filename is missing", 0, -1  ' @0x23be
    Else
        Call Confirmbutton_Click(0)  ' @0x23ec
        local_01f0 = Timer()  ' @0x23fa
        If ((global_00b0 = 1)) Then  ' @0x2404
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            Call Thebutton_Click(1)  ' @0x241c
            If ((global_00b0 = 1)) Then  ' @0x242a
                GoTo Label_end  ' 空 Then 本體（原 GoTo join）
            Else
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Nextnumberbox_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((LTrim$(var_seg8_0074) <> "")) Then  ' @0x2458
        local_01f6 = seg4_Proc2(var_seg8_0074, 1)  ' @0x2478；間接呼叫 id2 模板命中 desc=0x598
        If ((local_01f6 <> "error")) Then  ' @0x2498
            var_seg8_0074 = local_01f6  ' @0x24b4
        Else
            Beep  ' @0x24c4
        End If
    End If
End Sub

Sub popup_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0202 = var_seg8_01fe(local_01fa).prop_03  ' @0x24d8
    var_seg8_0054 = local_0202  ' @0x24ee
    local_0206 = Timer()  ' @0x24fc
    For var_seg8_020a = (0) To (Len(local_0202) - 1)  ' @0x2506
        SendKeys "{RIGHT}", 0  ' @0x2524
    Next var_seg8_020a  ' @0x253a
End Sub

Sub searchsubmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x254e
    local_020e = ((((((((("Enter one or several leading character(s)." & Chr$(13)) & Chr$(10)) & "To extract the records listed in the SQL report, type ***REPORT.") & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10)) & "Search field: ") & UCase$(var_seg8_00ec(var_seg8_0054.prop_06)))  ' @0x2554
    local_0212 = InputBox(local_020e, "Search", -1)  ' @0x2648
    On Error GoTo @0x2934  ' @0x266c
    If ((LTrim$(local_0212) = "")) Then  ' @0x2672
        local_0212 = "*"  ' @0x2692
    End If
    If ((UCase$(Left$(local_0212, 6)) = "***REP")) Then  ' @0x26a8
        If ((global_0216 = 1)) Then  ' @0x26da
            global_01dc.method_15()  ' @0x26e8；method_15 推定 Show（Tier B 名稱）
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x270a
        End If
        If ((global_01dc.ctl_5 = "")) Then  ' @0x2714
            MsgBox "Run the SQL query first.", 0, -1  ' @0x2730
            global_01dc.method_15()  ' @0x275a；method_15 推定 Show（Tier B 名稱）
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x277c
        End If
        local_0218 = InStr(global_01dc.ctl_5, "WHERE")  ' @0x2786
        local_020e = Mid$(global_01dc.ctl_5, (local_0218 - 1))  ' @0x27a6
        local_021c = ((("Select * FROM [" & var_seg8_010c) & "]") & local_020e)  ' @0x27c8
    Else
        local_021c = (((((("Select * FROM [" & var_seg8_010c) & "] WHERE [") & var_seg8_00ec(var_seg8_0054.prop_06)) & "] LIKE '") & local_0212) & "*'")  ' @0x2808
    End If
    var_seg8_0222 = 11  ' @0x2884
    var_seg8_0096.prop_18 = local_021c  ' @0x2890
    var_seg8_0096.method_4()  ' @0x289e
    If ((var_seg8_0096.prop_15.prop_09 And var_seg8_0096.prop_15.prop_0a)) Then  ' @0x28bc
        MsgBox "No records found", 0, -1  ' @0x28dc
        var_seg8_0096.prop_15.method_29()  ' @0x28fe
        var_seg8_0222 = (0)  ' @0x2920
    Else
        var_seg8_0222 = (0)  ' @0x293c
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Thebutton_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0x2ce4  ' @0x2954
    var_seg8_011c(local_0226).prop_02 = var_seg8_011c((local_0226 + 4)).prop_02  ' @0x295a
    local_0228 = Timer()  ' @0x2980
    If ((local_0226 = 0)) = False Then GoTo @0x2a5c  ' 保留標籤：target_mid_stmt；@0x298a
    var_seg8_0096.method_43()  ' @0x2998
    var_seg8_0096.prop_15.method_32()  ' @0x29b6
    var_seg8_0096.prop_15.method_29()  ' @0x29d8
    var_seg8_011c(2).prop_08 = -1  ' @0x29fa
    var_seg8_011c(3).prop_08 = -1  ' @0x2a0e
    var_seg8_004a(global_0070) = var_seg8_0114  ' @0x2a22
    var_seg8_004a((0)).method_19()  ' @0x2a34
    GoTo Label_2ce0  ' 保留標籤：branch_semantics_unverified；@0x2a58
    If ((local_0226 = 1)) = False Then GoTo @0x2b54  ' 保留標籤：unreachable_part
    For var_seg8_022c = (0) To 15  ' @0x2a6a
        If ((var_seg8_004a(local_022c) <> "")) Then  ' @0x2a80
            var_seg8_01d4(local_022c) = var_seg8_004a(local_022c)  ' @0x2a9e
        End If
    Next var_seg8_022c  ' @0x2aba
    var_seg8_0096.prop_15.method_37()  ' @0x2ac6
    var_seg8_0096.prop_15.method_32()  ' @0x2ae8
    var_seg8_0096.prop_15.method_29()  ' @0x2b0a
    var_seg8_004a((0)).method_19()  ' @0x2b2c
    GoTo Label_2ce0  ' 保留標籤：branch_semantics_unverified；@0x2b50
    If ((local_0226 = 2)) = False Then GoTo @0x2c1a  ' 保留標籤：unreachable_part
    On Error GoTo @0xfffe  ' @0x2b62
    If ((var_seg8_0096.prop_15.prop_0a And var_seg8_0096.prop_15.prop_09)) = False Then GoTo Label_2bb6  ' 保留標籤：external_entry_into_body；@0x2b68
    var_seg8_004a((0)).method_19()  ' @0x2b88
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2bac
    Label_2bb6:  ' 保留標籤（結構化證據不足）
    var_seg8_0096.prop_15.method_33()  ' @0x2bb6
    If ((var_seg8_0096.prop_15.prop_09 = -1)) Then  ' @0x2bd8
        var_seg8_0096.prop_15.method_32()  ' @0x2bf0
    End If
    GoTo Label_2ce0  ' 保留標籤：branch_semantics_unverified；@0x2c16
    If ((local_0226 = 3)) = False Then GoTo Label_2ce0  ' 保留標籤：unreachable_part
    On Error GoTo @0xfffe  ' @0x2c28
    If ((var_seg8_0096.prop_15.prop_0a And var_seg8_0096.prop_15.prop_09)) = False Then GoTo Label_2c7c  ' 保留標籤：external_entry_into_body；@0x2c2e
    var_seg8_004a((0)).method_19()  ' @0x2c4e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2c72
    Label_2c7c:  ' 保留標籤（結構化證據不足）
    var_seg8_0096.prop_15.method_34()  ' @0x2c7c
    If ((var_seg8_0096.prop_15.prop_0a = -1)) Then  ' @0x2c9e
        var_seg8_0096.prop_15.method_31()  ' @0x2cb6
    End If
    Label_2ce0:  ' 保留標籤（結構化證據不足）
    Err = 0  ' @0x2ce0
    If ((Err <> 0)) Then  ' @0x2cec
        global_00b0 = 1  ' @0x2cf8
        If ((Err = 13)) Then  ' @0x2d00
            MsgBox "Incorrect format", 0, -1  ' @0x2d0e
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2d30
        Else
            MsgBox Error$(Err), 0, -1  ' @0x2d3c
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Thebutton_MouseDown(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 4）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg8_011c(local_0230).prop_02 = var_seg8_011c((local_0230 + 8)).prop_02  ' @0x2d62
End Sub

Sub Thebutton_MouseMove(ByVal Index As Integer, ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Image（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_023a = 0)) = False Then GoTo @0x2dc0  ' 保留標籤：target_mid_stmt；@0x2d90
    var_seg8_0196 = "Clear screen"  ' @0x2d9e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2dbc
    If ((local_023a = 1)) = False Then GoTo @0x2df6  ' 保留標籤：unreachable_part
    var_seg8_0196 = "Confirm transaction"  ' @0x2dce
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2df2
    If ((local_023a = 2)) = False Then GoTo @0x2e24  ' 保留標籤：unreachable_part
    var_seg8_0196 = "Next record"  ' @0x2e04
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x2e20
    If ((local_023a = 3)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    var_seg8_0196 = "Prior record"  ' @0x2e32
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Thelabel_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    On Error GoTo @0xfffe  ' @0x2e5c
    var_seg8_004a(local_0244).method_19()  ' @0x2e62
End Sub

