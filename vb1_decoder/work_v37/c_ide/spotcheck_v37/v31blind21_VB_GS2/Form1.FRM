VERSION 2.00
Begin Form Form1
   BackColor       =   &H00A0A0A0&
   BorderStyle     =   1
   Caption         =   "Ghostscript for Windows - Command Line Interface 2.0"
   ForeColor       =   &H00000000&
   Height          =   6372
   Icon            =   Form1.FRX:0000
   Left            =   708
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   1656
   Width           =   8760
   Begin SSCheck Check3D4
      Alignment       =   1   ' [inferred VBX prop name]
      Caption         =   "Use @filename Technique"   ' [inferred VBX prop name]
      Height          =   195
      Left            =   600
      TabIndex        =   24   ' [inferred VBX prop name]
      Top             =   4920
      Width           =   2895
   End
   Begin SSCheck Check3D3
      Alignment       =   1   ' [inferred VBX prop name]
      Caption         =   "Automatic QUIT.PS when Done"   ' [inferred VBX prop name]
      Height          =   195
      Left            =   480
      TabIndex        =   23   ' [inferred VBX prop name]
      Top             =   5160
      Value           =   255   ' [inferred VBX prop name]
      Width           =   3015
   End
   Begin SSCheck Check3D2
      Alignment       =   1   ' [inferred VBX prop name]
      Caption         =   "Automatic Run:  -q -dNOPAUSE"   ' [inferred VBX prop name]
      Height          =   195
      Left            =   480
      TabIndex        =   22   ' [inferred VBX prop name]
      Top             =   4440
      Width           =   3015
   End
   Begin SSCheck Check3D1
      Alignment       =   1   ' [inferred VBX prop name]
      Caption         =   " MultiSelect Postscript Files"   ' [inferred VBX prop name]
      Height          =   195
      Left            =   600
      TabIndex        =   21   ' [inferred VBX prop name]
      Top             =   4680
      Width           =   2895
   End
   Begin SSPanel Panel3D5
      Alignment       =   6   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   4   ' [inferred VBX prop name]
      Caption         =   "Orientation and Resolution"   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   1692
      Left            =   5400
      Outline         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   16   ' [inferred VBX prop name]
      Top             =   4560
      Width           =   3252
      Begin SSOption Option3D5
         Caption         =   "Upper PS to 640x480 Image"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   195
         Index           =   6   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   40   ' [inferred VBX prop name]
         Top             =   1200
         Width           =   2895
      End
      Begin SSOption Option3D5
         Caption         =   "-r300x300"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   195
         Index           =   5   ' [inferred VBX prop name]
         Left            =   1920
         TabIndex        =   39   ' [inferred VBX prop name]
         Top             =   960
         Width           =   1215
      End
      Begin SSOption Option3D5
         Caption         =   "-r150x150"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   195
         Index           =   4   ' [inferred VBX prop name]
         Left            =   1920
         TabIndex        =   38   ' [inferred VBX prop name]
         Top             =   720
         Width           =   1215
      End
      Begin SSOption Option3D5
         Caption         =   "-r75x75"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   195
         Index           =   3   ' [inferred VBX prop name]
         Left            =   1920
         TabIndex        =   37   ' [inferred VBX prop name]
         Top             =   480
         Width           =   1215
      End
      Begin SSOption Option3D5
         Caption         =   "Portrait 800x600"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   195
         Index           =   2   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   36   ' [inferred VBX prop name]
         Top             =   960
         Width           =   1815
      End
      Begin SSOption Option3D5
         Caption         =   "Portrait 640x480"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   195
         Index           =   1   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   35   ' [inferred VBX prop name]
         Top             =   720
         Width           =   1815
      End
      Begin SSOption Option3D5
         Caption         =   "Default"   ' [inferred VBX prop name]
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   7.8
         FontStrikethru  =   0
         FontUnderline   =   -1
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   375
         Index           =   0   ' [inferred VBX prop name]
         Left            =   120
         TabIndex        =   34   ' [inferred VBX prop name]
         Top             =   360
         Width           =   1695
      End
   End
   Begin SSPanel Panel3D1
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   4   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   1212
      Left            =   3840
      TabIndex        =   12   ' [inferred VBX prop name]
      Top             =   4320
      Width           =   1212
      Begin SSCommand Command3D2
         Caption         =   "RESET"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   972
         Left            =   120
         Picture         =   Form1.FRX:0302
         TabIndex        =   41   ' [inferred VBX prop name]
         Top             =   120
         Width           =   972
      End
   End
   Begin SSCommand Command3D1
      BevelWidth      =   4   ' [inferred VBX prop name]
      Caption         =   "Execute Ghostscript Command Line"   ' [inferred VBX prop name]
      ForeColor       =   &H00800000&   ' [inferred VBX prop name]
      Height          =   612
      Left            =   5400
      TabIndex        =   11   ' [inferred VBX prop name]
      Top             =   1080
      Width           =   3252
   End
   Begin CommandButton Command17
      Caption         =   "Info 4"
      Height          =   372
      Left            =   7920
      TabIndex        =   10
      Top             =   4080
      Width           =   732
   End
   Begin CommandButton Command4
      Caption         =   "Info 2"
      Height          =   372
      Left            =   7920
      TabIndex        =   8
      Top             =   3600
      Width           =   732
   End
   Begin CommandButton Command8
      Caption         =   "Info 3"
      Height          =   372
      Left            =   7200
      TabIndex        =   10
      Top             =   4080
      Width           =   732
   End
   Begin CommandButton Command3
      Caption         =   "Info 1"
      Height          =   372
      Left            =   7200
      TabIndex        =   7
      Top             =   3600
      Width           =   732
   End
   Begin FileListBox File1
      Height          =   2328
      Left            =   2280   ' [inferred: geometry from scan, prop slot absent]
      Top             =   1800
      Width           =   1452
   End
   Begin DirListBox Dir1
      Height          =   2280
      Left            =   360
      TabIndex        =   1
      Top             =   1800
      Width           =   1815
   End
   Begin TextBox Text2
      BackColor       =   &H0080FFFF&
      ForeColor       =   &H00000000&
      Height          =   312
      Left            =   3960
      MaxLength       =   12
      TabIndex        =   9
      Text            =   "Text2"
      Top             =   2040
      Width           =   972
   End
   Begin DriveListBox Drive1
      BackColor       =   &H00FFFFFF&
      Height          =   288
      Left            =   360
      TabIndex        =   3
      Top             =   1440
      Width           =   3372
   End
   Begin CommandButton Command2
      Caption         =   "EDIT Selected File  (notepad.exe)"
      Height          =   372
      Left            =   360
      TabIndex        =   5
      Top             =   5640
      Width           =   4692
   End
   Begin TextBox Text1
      BackColor       =   &H0080FFFF&
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   7.8
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   372
      Left            =   120
      MaxLength       =   255
      TabIndex        =   0
      Text            =   "Text1"
      Top             =   600
      Width           =   8532
   End
   Begin SSPanel Panel3D3
      Alignment       =   6   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   4   ' [inferred VBX prop name]
      Caption         =   "File Search Pattern"   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   2772
      Left            =   3840
      TabIndex        =   14   ' [inferred VBX prop name]
      Top             =   1440
      Width           =   1212
      Begin SSOption Option3D1
         Caption         =   "*.*"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   252
         Index           =   5   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   33   ' [inferred VBX prop name]
         Top             =   2280
         Width           =   732
      End
      Begin SSOption Option3D1
         Caption         =   "*.txt"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   252
         Index           =   4   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   32   ' [inferred VBX prop name]
         Top             =   2040
         Width           =   732
      End
      Begin SSOption Option3D1
         Caption         =   "*.doc"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   252
         Index           =   3   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   31   ' [inferred VBX prop name]
         Top             =   1800
         Width           =   732
      End
      Begin SSOption Option3D1
         Caption         =   "*.grp"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   252
         Index           =   2   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   30   ' [inferred VBX prop name]
         Top             =   1560
         Width           =   732
      End
      Begin SSOption Option3D1
         Caption         =   "*.eps"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   252
         Index           =   1   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   29   ' [inferred VBX prop name]
         Top             =   1320
         Width           =   732
      End
      Begin SSOption Option3D1
         Caption         =   "*.ps"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   252
         Index           =   0   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   28   ' [inferred VBX prop name]
         Top             =   1080
         Width           =   732
      End
   End
   Begin SSPanel Panel3D2
      Alignment       =   6   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   4   ' [inferred VBX prop name]
      Caption         =   "Output Destination"   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   1692
      Left            =   7200
      Outline         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   13   ' [inferred VBX prop name]
      Top             =   1800
      Width           =   1452
      Begin SSOption Option3D4
         Caption         =   "File"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   252
         Index           =   2   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   27   ' [inferred VBX prop name]
         Top             =   1080
         Width           =   972
      End
      Begin SSOption Option3D4
         Caption         =   "Printer"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   252
         Index           =   1   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   26   ' [inferred VBX prop name]
         Top             =   840
         Width           =   972
      End
      Begin SSOption Option3D4
         Caption         =   "Screen"   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   255
         Index           =   0   ' [inferred VBX prop name]
         Left            =   240
         TabIndex        =   25   ' [inferred VBX prop name]
         Top             =   600
         Width           =   1095
      End
   End
   Begin SSPanel Panel3D8
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   2   ' [inferred VBX prop name]
      Caption         =   "Ghostscript Command Line      (user can manually edit):"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   375
      Left            =   120
      Outline         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   19   ' [inferred VBX prop name]
      Top             =   120
      Width           =   5175
   End
   Begin SSPanel Panel3D6
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   2   ' [inferred VBX prop name]
      Caption         =   "P. Budgell   1993"   ' [inferred VBX prop name]
      Font3D          =   1   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   375
      Left            =   6720
      Outline         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   17   ' [inferred VBX prop name]
      Top             =   120
      Width           =   1935
   End
   Begin SSPanel Panel3D9
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   4   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   1215
      Left            =   360
      TabIndex        =   20   ' [inferred VBX prop name]
      Top             =   4320
      Width           =   3375
   End
   Begin SSPanel Panel3D7
      Alignment       =   6   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   4   ' [inferred VBX prop name]
      Caption         =   "File Selection"   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   5172
      Left            =   120
      Outline         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   18   ' [inferred VBX prop name]
      Top             =   1080
      Width           =   5172
   End
   Begin ListBox List1
      BackColor       =   &H00FFFFFF&
      Height          =   1944
      Left            =   5640
      TabIndex        =   6
      Top             =   2160
      Width           =   1212
   End
   Begin SSPanel Panel3D4
      Alignment       =   6   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   1   ' [inferred VBX prop name]
      BorderWidth     =   4   ' [inferred VBX prop name]
      Caption         =   "Output Device"   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   2652
      Left            =   5400
      Outline         =   -1   'True   ' [inferred VBX prop name]
      TabIndex        =   15   ' [inferred VBX prop name]
      Top             =   1800
      Width           =   1692
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form1] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form1] [event-tail] ff23 000000000000000000000000f1040000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Form1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Check3D4] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [Check3D4] [event-tail] ff8 a9010000000000000000000000000000 (raw, not a design property)
' [Check3D3] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [Check3D3] [event-tail] ff8 71010000000000000000000000000000 (raw, not a design property)
' [Check3D2] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [Check3D2] [event-tail] ff8 39010000000000000000000000000000 (raw, not a design property)
' [Check3D1] [VBX class SSCheck: requires the original .VBX; class name inferred from stream]
' [Check3D1] [event-tail] ff8 01010000000000000000000000000000 (raw, not a design property)
' [Panel3D5] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D5] [event-tail] ff0  (raw, not a design property)
' [Option3D5] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D5] [event-tail] ff9 d10500000000000000000000000000000000 (raw, not a design property)
' [Option3D5] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D5] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D5] [event-tail] ff9 d10500000000000000000000000000000000 (raw, not a design property)
' [Option3D5] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D5] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D5] [event-tail] ff9 d10500000000000000000000000000000000 (raw, not a design property)
' [Option3D5] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D5] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D5] [event-tail] ff9 d10500000000000000000000000000000000 (raw, not a design property)
' [Option3D5] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D5] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D5] [event-tail] ff9 d10500000000000000000000000000000000 (raw, not a design property)
' [Option3D5] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D5] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D5] [event-tail] ff9 d10500000000000000000000000000000000 (raw, not a design property)
' [Option3D5] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D5] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D5] [event-tail] ff9 d10500000000000000000000000000000000 (raw, not a design property)
' [Panel3D1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D1] [event-tail] ff0  (raw, not a design property)
' [Command3D2] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [Command3D2] [event-tail] ff8 c1020000000000000000000000000000 (raw, not a design property)
' [Command3D1] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [Command3D1] [event-tail] ff8 89020000000000000000000000000000 (raw, not a design property)
' [Command3D1] [no-picture] Picture sentinel len=0 (not set at design time)
' [Command17] [event-tail] ff8 e1010000000000000000000000000000 (raw, not a design property)
' [Command4] [event-tail] ff8 f9020000000000000000000000000000 (raw, not a design property)
' [Command8] [event-tail] ff8 31030000000000000000000000000000 (raw, not a design property)
' [Command3] [event-tail] ff8 51020000000000000000000000000000 (raw, not a design property)
' [Dir1] [event-tail] ff12 690300000000000000000000000000000000000000000000 (raw, not a design property)
' [Text2] [event-tail] ff12 000000000000000000000906000000000000000041060000 (raw, not a design property)
' [Drive1] [event-tail] ff8 a1030000000000000000000000000000 (raw, not a design property)
' [Command2] [event-tail] ff8 19020000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff0  (raw, not a design property)
' [Panel3D3] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D3] [event-tail] ff0  (raw, not a design property)
' [Option3D1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D1] [event-tail] ff9 610500000000000000000000000000000000 (raw, not a design property)
' [Option3D1] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D1] [event-tail] ff9 610500000000000000000000000000000000 (raw, not a design property)
' [Option3D1] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D1] [event-tail] ff9 610500000000000000000000000000000000 (raw, not a design property)
' [Option3D1] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D1] [event-tail] ff9 610500000000000000000000000000000000 (raw, not a design property)
' [Option3D1] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D1] [event-tail] ff9 610500000000000000000000000000000000 (raw, not a design property)
' [Option3D1] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D1] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D1] [event-tail] ff9 610500000000000000000000000000000000 (raw, not a design property)
' [Panel3D2] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D2] [event-tail] ff0  (raw, not a design property)
' [Option3D4] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D4] [event-tail] ff9 990500000000000000000000000000000000 (raw, not a design property)
' [Option3D4] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D4] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D4] [event-tail] ff9 990500000000000000000000000000000000 (raw, not a design property)
' [Option3D4] [unresolved prop id] prop_21 = 0 (raw value preserved)
' [Option3D4] [VBX class SSOption: requires the original .VBX; class name inferred from stream]
' [Option3D4] [event-tail] ff9 990500000000000000000000000000000000 (raw, not a design property)
' [Panel3D8] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D8] [event-tail] ff0  (raw, not a design property)
' [Panel3D6] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D6] [event-tail] ff0  (raw, not a design property)
' [Panel3D9] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D9] [event-tail] ff0  (raw, not a design property)
' [Panel3D7] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D7] [event-tail] ff0  (raw, not a design property)
' [List1] [event-tail] ff12 290500000000000000000000000000000000000000000000 (raw, not a design property)
' [Panel3D4] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [Panel3D4] [event-tail] ff0  (raw, not a design property)

Declare Function GetModuleUsage Lib "Kernel." (ByVal arg1 As Integer) As Integer
' [declare evidence] 名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；Function/Sub+回傳型別 ext w6；nargs 呼叫點 operand（證實）；逐引數型別：呼叫點 1 處、寬度唯一解 1 處（frame/fixup/push 三證據）；arg1=Integer[強推定]；引數名生成 argN（原名未存）；池名為匯出名（單一名儲存+runtime 匯出解析必要，強推定），Alias VB 端名格式未存（池/ext 無第二名欄，證實未存）

Sub Form1_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg4_003a = local_0040.prop_0c  ' @0x2
    If ((Right$(local_0040.prop_0c, 1) <> "\")) Then  ' @0x12
        var_seg4_003a = (global_003a & "\")  ' @0x34
    End If
    var_seg4_0032 = ""  ' @0x4e
    var_seg4_003c = ("-sDEVICE=" & var_seg4_0020)  ' @0x5e
    If (local_0046.prop_18) Then  ' @0x7c
        If (local_004c.prop_18) Then  ' @0x8a
            var_seg4_003c = ((global_003c & Chr$(13)) & Chr$(10))
        End If
        var_seg4_003c = (global_003c & " -q -dNOPAUSE")  ' @0xae
    End If
    If ((var_seg4_0028 <> "")) Then  ' @0xd4
        If (local_004c.prop_18) Then  ' @0xea
            var_seg4_003c = ((global_003c & Chr$(13)) & Chr$(10))
        End If
        var_seg4_003c = ((global_003c & " ") & var_seg4_0028)  ' @0x10e
    End If
    If ((var_seg4_002c <> "")) Then  ' @0x12e
        If (local_004c.prop_18) Then  ' @0x144
            var_seg4_003c = ((global_003c & Chr$(13)) & Chr$(10))
        End If
        var_seg4_003c = ((global_003c & " ") & var_seg4_002c)  ' @0x168
    End If
    If (local_004c.prop_18) Then  ' @0x188
        var_seg4_0032 = ((global_003c & Chr$(13)) & Chr$(10))  ' @0x196
        For local_0038 = 0 To (local_0052.prop_14 - 1)  ' @0x1ae
            If (local_0052.prop_25(local_0038)) Then  ' @0x1cc
                var_seg4_0032 = ((((var_seg4_0032 & global_003a) + local_0052.prop_16(local_0038)) + Chr$(13)) + Chr$(10))  ' @0x1e2
                If ((var_seg4_002c <> "")) Then  ' @0x21a
                    var_seg4_0032 = (((var_seg4_0032 & var_seg4_002c) & Chr$(13)) & Chr$(10))  ' @0x230
                End If
            End If
        Next local_0038  ' @0x256
        var_seg4_003c = "@~fname~.nam"  ' @0x262
    ElseIf ((global_0030 <> (-1))) Then  ' @0x284
        var_seg4_003c = (((global_003c & " ") & global_003a) + local_0052.prop_0e)  ' @0x294
    End If
    If (local_0058.prop_18) Then  ' @0x2c6
        var_seg4_003c = (global_003c & " quit.ps")
    End If
    var_seg4_003c = (var_seg4_001c & global_003c)  ' @0x2f0
    local_005e.prop_0b = global_003c  ' @0x300
End Sub

Sub Check3D1_Click(ByVal arg1 As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSCheck（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_004c.prop_18 = local_0062  ' @0x318
End Sub

Sub Check3D2_Click(ByVal arg1 As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSCheck（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call Form1_Proc0()  ' @0x330
End Sub

Sub Check3D3_Click(ByVal arg1 As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSCheck（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    Call Form1_Proc0()  ' @0x340
End Sub

Sub Check3D4_Click(ByVal arg1 As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSCheck（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((Not local_0068)) Then  ' @0x350
        local_006a = 0  ' @0x35c
        local_006e.prop_18 = 0  ' @0x364
        var_seg4_0036 = (-1)  ' @0x372
        For local_0072 = 0 To (local_0052.prop_14 - 1)  ' @0x37c
            If (local_0052.prop_25(local_0072)) Then  ' @0x39a
                local_0052.prop_25(local_0072) = 0  ' @0x3ae
                local_006a = (-1)  ' @0x3c2
            End If
        Next local_0072  ' @0x3d0
        If (((local_0052.prop_14 > 0) And local_006a)) Then  ' @0x3dc
            local_0052.prop_25(local_0052.prop_15) = (-1)  ' @0x3f8
        End If
        var_seg4_0036 = 0  ' @0x416
    End If
    If (local_006a) = False Then GoTo @0x434  ' 保留標籤：target_mid_stmt；@0x422
    var_seg4_0030 = 0
    GoTo Label_043e  ' 保留標籤：user_goto_or_exit_unknown
    var_seg4_0030 = (-1)
    Label_043e:  ' 保留標籤（結構化證據不足）
    Call Form1_Proc0()  ' @0x43e
End Sub

Sub Command17_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0076 = (global_0076 & " The   [Portrait ...] option buttons will rotate and shrink a landscape picture")  ' @0x44e
    global_0076 = (global_0076 & " so that it fits on 8.5 x 11 inch paper with white space.")  ' @0x4b2
    global_0076 = (global_0076 & " There must be a better way to do this than that provided by  port_*.ps ")  ' @0x500
    global_0076 = (global_0076 & " so please be my guest and write a better  port*.ps  routine.")  ' @0x55e
    MsgBox global_0076, 0, "Ghostscript Image Information"  ' @0x5b0
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0078 = ("C:\windows\notepad.exe " & RTrim$(local_0040.prop_0c))  ' @0x5e8
    If ((Right$(local_0040.prop_0c, 1) <> "\")) Then  ' @0x61c
        global_0078 = (global_0078 & "\")
    End If
    If ((global_0030 = 0)) Then  ' @0x652
        global_0078 = (global_0078 + local_0052.prop_0e)  ' @0x660
    Else
        global_0078 = (global_0078 & "noname.txt")  ' @0x67e
    End If
    local_007a = Shell(global_0078, 1)  ' @0x6a2
    local_0052.method_4()  ' @0x6b2
End Sub

Sub Command3_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_007c = (global_007c & "Ghostscript for Windows is easily used with command line parameters.")  ' @0x6d8
    global_007c = (global_007c & " This program has been written to provide a GUI for command line")  ' @0x732
    global_007c = (global_007c & " entry.  The directory and file list box let the user search for")  ' @0x788
    global_007c = (global_007c & " Postscript or other files per pattern entered.")  ' @0x7de
    global_007c = (global_007c & " Device selection and output to screen, printer, or file are enabled.")  ' @0x822
    global_007c = ((global_007c & Chr$(13)) & Chr$(13))  ' @0x87c
    global_007c = (global_007c & "The user can manually edit the command line to add other command")  ' @0x896
    global_007c = (global_007c & " line choices.  Resolution selection with  -rnumber1xnumber2  is")  ' @0x8ec
    global_007c = (global_007c & " a common choice.  More info - see 'user.doc' which comes with")  ' @0x942
    global_007c = (((global_007c & " Ghostscript.") & Chr$(13)) & Chr$(13))  ' @0x996
    global_007c = (global_007c & "Freely Distributable Software - Use at your own risk! - No Guarantees!")  ' @0x9c8
    global_007c = (global_007c & Chr$(13))  ' @0xa24
    global_007c = (global_007c & "Copyright 1993")  ' @0xa36
    local_007e = MsgBox(global_007c, 0, "GS for Windows CL Interface 2.0  -  Information")  ' @0xa5a
End Sub

Sub Command3D1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSCommand（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((GetModuleUsage(global_0080) > 0)) Then  ' @0xaaa；間接呼叫 id2 模板命中 desc=0x678
        global_0082 = ("Ghostscript for Windows is already running." & Chr$(13))  ' @0xac4
        global_0082 = (global_0082 & "QUIT the Ghostscript session before running the new job")  ' @0xb06
        End  ' @0xb52；END_STMT 渲染 End（handler 推測，第二十二輪 D）
        MsgBox global_0082, 48, "Ghostscript Already Running"  ' @0xb56
    Else
        local_0084 = 0  ' @0xb90
        If ((var_seg4_0020 <> "win")) Then  ' @0xb98
            global_0082 = (("The device    " & var_seg4_0020) & "    has been chosen.")  ' @0xbb0
            global_0082 = ((global_0082 & " Output to") & Chr$(13))  ' @0xbf4
            global_0082 = (((global_0082 & "      ") & var_seg4_0024) & Chr$(13))  ' @0xc1c
            global_0082 = (global_0082 & "has been chosen.")  ' @0xc46
            global_0082 = (global_0082 & " (Manual editing may override these choices.)")  ' @0xc6c
            local_0084 = MsgBox(global_0082, 65, "Ghostscript Command Line Information")  ' @0xcae
        Else
            local_0084 = 1  ' @0xcf4
        End If
        If ((local_0084 <> 1)) Then  ' @0xd00
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            If (local_004c.prop_18) Then  ' @0xd12
                On Error GoTo @0xd68  ' @0xd20
                Open "~fname~.nam" For mode_2 As #1  ' @0xd26
                print_file.Print var_seg4_0032  ' @0xd44
                Close #1  ' @0xd56
                GoTo @0xdc0  ' 保留標籤：target_mid_stmt；@0xd60
                MsgBox "Error Open/Write/Close/Kill temporary @fname file ~fname~.nam", 0, -1  ' @0xd70
                Resume Next  ' @0xdbe
                On Error Resume Next  ' @0xdc8
            End If
            On Error GoTo @0xe22  ' @0xdd2
            var_seg4_0080 = Shell(local_005e.prop_0b, 1)  ' @0xdd8
            On Error GoTo @0xd68  ' @0xdee
            If (local_004c.prop_18) Then  ' @0xdf4
                Kill "~fname~.nam"
            End If
            On Error Resume Next  ' @0xe18
            GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xe1e
            global_0082 = ("There was an error executing the command line." & Chr$(13))  ' @0xe2a
            global_0082 = (global_0082 & " The Ghostscript executable may not have been found, or the line may be too long for DOS.")  ' @0xe70
            global_0082 = ((global_0082 & Chr$(13)) & Chr$(13))  ' @0xede
            global_0082 = (global_0082 & "If the command line is too long, edit the output file down to  c:\ofile%d.prn or")  ' @0xef8
            global_0082 = (global_0082 & " c:\ofile%d.gif in order to shorten the line.")  ' @0xf5e
            global_0082 = (global_0082 & " Alternatively, use the @filename feature.")  ' @0xfa0
            End  ' @0xfe0；END_STMT 渲染 End（handler 推測，第二十二輪 D）
            MsgBox global_0082, 48, "Ghostscript Command Line Error"  ' @0xfe4
            Resume Next  ' @0x1018
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Command3D2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSCommand（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Form_Load()  ' @0x1024
End Sub

Sub Command4_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0086 = (global_0086 & "This interface has been created for Ghostscript ver. 2.5.2.")  ' @0x1034
    global_0086 = (global_0086 & " It contains the devices included with the Windows version.")  ' @0x1084
    global_0086 = (global_0086 & " The DOS 386 version additionally outputs to pbm, pgm, ppm, and pcx files.")  ' @0x10d4
    global_0086 = ((global_0086 & Chr$(13)) & Chr$(13))  ' @0x1134
    global_0086 = (global_0086 & "The Environment Variable  GSWN_LIB  must be set up for")  ' @0x114e
    global_0086 = (global_0086 & " this program to work properly.  It should")  ' @0x119a
    global_0086 = (global_0086 & " point only to the subdirectory containing this program.")  ' @0x11da
    global_0086 = (global_0086 & " The Environment Variable  GS_LIB  must be set for Ghostscript to work.")  ' @0x1228
    global_0086 = ((global_0086 & Chr$(13)) & Chr$(13))  ' @0x1284
    global_0086 = ((global_0086 & "Peter C. Budgell, London, Ontario, Canada   April 1993") & Chr$(13))  ' @0x129e
    global_0086 = (global_0086 & " peter@engrg.uwo.ca")  ' @0x12f2
    local_0088 = MsgBox(global_0086, 0, "GS for Windows CL Interface 2.0 - More Info")  ' @0x131a
End Sub

Sub Command8_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_008a = "To see screen output, open the form iconized as  'Ghostscript Image'"  ' @0x1366
    global_008a = ((global_008a & Chr$(13)) & Chr$(13))  ' @0x13ba
    global_008a = (global_008a & "Setting resolution with  -rnumber1xnumber2 can change the image size.")  ' @0x13d4
    global_008a = (global_008a & " For example, try   -r48x48   before the filename on the command line for a smaller image. ")  ' @0x142e
    global_008a = (global_008a & " With printer choices (eg. Epson) the resolutions will be printer specific.  Use")  ' @0x149e
    global_008a = (global_008a & " the default or edit the command line to the printer capabilities.  Use the resolution")  ' @0x1504
    global_008a = (global_008a & " option buttons only if their resolutions are available on your printer.")  ' @0x1570
    global_008a = ((global_008a & Chr$(13)) & Chr$(13))  ' @0x15ce
    global_008a = ((global_008a & "NOTE:") & Chr$(13))  ' @0x15e8
    global_008a = (global_008a & " The Resolution selection will be undone by changes in output device.")  ' @0x160a
    global_008a = (global_008a & " The Resolution should be set last.")  ' @0x1664
    global_008a = ((global_008a & Chr$(13)) & Chr$(13))  ' @0x169c
    global_008a = (global_008a & "The Ghostscript Image output screen can be copied to the Clipboard.")  ' @0x16b6
    global_008a = ((global_008a & Chr$(13)) & Chr$(13))  ' @0x170e
    global_008a = (global_008a & " Enter    quit    into the interactive Ghostscript session to terminate Ghostscript.")  ' @0x1728
    MsgBox global_008a, 0, "Image Information - GS CLI 2.0"  ' @0x1792
End Sub

Sub Dir1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0052.prop_0c = local_0040.prop_0c  ' @0x17cc
    var_seg4_0030 = (-1)  ' @0x17de
    Call Form1_Proc0()  ' @0x17e8
End Sub

Sub Drive1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_008c = LTrim$(local_0040.prop_0c)  ' @0x17f8
    On Error GoTo @0x182c  ' @0x180a
    local_0040.prop_0c = local_0090.prop_0c  ' @0x1810
    On Error Resume Next  ' @0x1822
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1828
    MsgBox "Drive Selection Error", 48, -1  ' @0x1834
    local_0090.prop_0c = global_008c  ' @0x185e
    Resume Next  ' @0x186e
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form1_Proc14()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0096.method_2("win")  ' @0x187a；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("epson")  ' @0x18a8；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("eps9high")  ' @0x18d8；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("bj10e")  ' @0x190c；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("deskjet")  ' @0x193c；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("djet500")  ' @0x196e；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("laserjet")  ' @0x19a0；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("ljetplus")  ' @0x19d4；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("ljet2p")  ' @0x1a08；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("ljet3")  ' @0x1a3a；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("cdeskjet")  ' @0x1a6a；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("cdjcolor")  ' @0x1a9e；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("cdjmono")  ' @0x1ad2；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("paintjet")  ' @0x1b04；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("pjetxl")  ' @0x1b38；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("gifmono")  ' @0x1b6a；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("gif8")  ' @0x1b9c；method_2 推定 AddItem（Tier B 名稱）
    local_0096.method_2("bit")  ' @0x1bcc；method_2 推定 AddItem（Tier B 名稱）
End Sub

Sub File1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (global_0036) Then  ' @0x1c02
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        If ((Not local_006e.prop_18)) Then  ' @0x1c10
            var_seg4_0036 = (-1)  ' @0x1c20
            For local_009a = 0 To (local_0052.prop_14 - 1)  ' @0x1c2a
                If (local_0052.prop_25(local_009a)) Then  ' @0x1c48
                    local_0052.prop_25(local_009a) = 0
                End If
            Next local_009a  ' @0x1c6e
            If ((local_0052.prop_14 > 0)) Then  ' @0x1c7a
                local_0052.prop_25(local_0052.prop_15) = (-1)
            End If
            var_seg4_0036 = 0  ' @0x1ca6
        End If
        var_seg4_0030 = 0  ' @0x1cb2
        Call Form1_Proc0()  ' @0x1cba
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub File1_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0052.prop_0e = ""  ' @0x1cca
End Sub

Sub File1_PathChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0052.prop_0e = ""  ' @0x1ce8
End Sub

Sub File1_PatternChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0052.prop_0e = ""  ' @0x1d06
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg4_0036 = 0  ' @0x1d24
    var_seg4_002c = ""  ' @0x1d2c
    local_0058.prop_18 = 1  ' @0x1d3c
    local_0046.prop_18 = 0  ' @0x1d4a
    local_006e.prop_18 = 0  ' @0x1d58
    var_seg4_00a0(0).prop_18 = 1  ' @0x1d66
    local_0040.prop_0c = dispatch_guess()  ' partial @0x1d7a；DISPATCH_8_GUESS 身分推定（Tier B）
    If ((local_0040.prop_0c = "")) Then  ' @0x1d9a
        End  ' @0x1db6；END_STMT 渲染 End（handler 推測，第二十二輪 D）
        MsgBox "Enviroment Variable GSWN_LIB is not set up!", 48, -1  ' @0x1dbc
    End If
    Do While (local_0096.prop_12)  ' @0x1dfe
        local_0096.method_3(0)  ' @0x1e0c；method_3 推定 RemoveItem（Tier B 名稱）
    Loop  ' @0x1e2c
    Call Form1_Proc14()  ' @0x1e32
    local_0096.prop_13 = 0  ' @0x1e3a
    var_seg4_0024 = "screen"  ' @0x1e48
    If ((Right$(local_0040.prop_0c, 1) <> "\")) Then  ' @0x1e5e
        var_seg4_001c = (local_0040.prop_0c + "\gswin.exe ")  ' @0x1e80
    Else
        var_seg4_001c = (local_0040.prop_0c + "gswin.exe ")  ' @0x1eae
    End If
    On Error GoTo @0x1f54  ' @0x1eda
    local_0090.prop_0c = local_0040.prop_0c  ' @0x1ee0
    On Error Resume Next  ' @0x1ef2
    local_0052.prop_0c = local_0040.prop_0c  ' @0x1ef8
    var_seg4_0030 = (-1)  ' @0x1f0a
    var_seg4_00a6(0).prop_18 = (-1)  ' @0x1f14
    local_0052.method_4()  ' @0x1f2a
    Call Form1_Proc0()  ' @0x1f48
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1f50
    MsgBox (("Program Expects " & CurDir$()) & " to be found"), 48, -1  ' @0x1f5c
    Resume Next  ' @0x1f9c
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub List1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg4_00a0(0).prop_18 <> (-1))) Then  ' @0x1fa8
        var_seg4_00a0(0).prop_18 = (-1)  ' @0x1fc4
        local_00ac = var_seg4_00a0(0).prop_03  ' @0x1fda
        local_00aa = var_seg4_00a0(0).prop_0d  ' @0x1ff0
        var_seg4_00a0(0).prop_03 = RGB(255, 0, 0)  ' @0x2006
        local_00b2.prop_16 = RGB(255, 0, 0)  ' @0x2022
        var_seg4_00a0(0).prop_0d = (local_00aa + single_const#)  ' @0x2038
        var_seg4_00a0(0).prop_1a = 2  ' @0x2052
        local_00b2.prop_23 = 2  ' @0x2066
        DoEvents  ' @0x2074
        local_00b2.prop_23 = 0  ' @0x2078
        var_seg4_00a0(0).prop_1a = 0  ' @0x2086
        var_seg4_00a0(0).prop_0d = local_00aa  ' @0x209a
        var_seg4_00a0(0).prop_03 = local_00ac  ' @0x20b0
        local_00b2.prop_16 = local_00ae  ' @0x20c6
    End If
    var_seg4_0020 = RTrim$(local_0096.prop_14(local_0096.prop_13))  ' @0x20da
    If ((var_seg4_0020 = "win")) = False Then GoTo @0x2150  ' 保留標籤：target_mid_stmt；@0x20f6
    var_seg4_00b8(1).prop_08 = 0  ' @0x210e
    var_seg4_00b8(2).prop_08 = 0  ' @0x2122
    var_seg4_00b8(0).prop_18 = (-1)  ' @0x2136
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x214c
    If ((((var_seg4_0020 = "gifmono") Or (var_seg4_0020 = "gif8")) Or (var_seg4_0020 = "bit"))) = False Then GoTo Label_21dc  ' 保留標籤：unreachable_part
    var_seg4_00b8(1).prop_08 = 0  ' @0x2196
    var_seg4_00b8(2).prop_08 = (-1)  ' @0x21aa
    var_seg4_00b8(2).prop_18 = (-1)  ' @0x21c0
    GoTo Label_end  ' 保留標籤：user_goto_or_exit_unknown；@0x21d6
    Label_21dc:  ' 保留標籤（結構化證據不足）
    var_seg4_00b8(1).prop_08 = (-1)  ' @0x21dc
    var_seg4_00b8(2).prop_08 = (-1)  ' @0x21f2
    var_seg4_00b8(1).prop_18 = (-1)  ' @0x2208
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Option3D1_Click(ByVal Index As Integer, ByVal arg1 As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSOption（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg4_0030 = (-1)  ' @0x222a
    If (local_00bc) = False Then GoTo @0x2242  ' 保留標籤：target_mid_stmt；@0x2234
    GoTo Label_2340  ' 保留標籤：user_goto_or_exit_unknown；@0x223e；Select dispatch 雙目標分支
    Select Case local_00bc
    Case 0
        local_00c2.prop_0b = "*.ps"  ' @0x224e
    Case 1
        local_00c2.prop_0b = "*.eps"  ' @0x2278
    Case 2
        local_00c2.prop_0b = "*.grp"  ' @0x22a2
    Case 3
        local_00c2.prop_0b = "*.doc"  ' @0x22cc
    Case 4
        local_00c2.prop_0b = "*.txt"  ' @0x22f6
    Case 5
        local_00c2.prop_0b = "*.*"  ' @0x2320
    End Select
    Label_2340:  ' 保留標籤（結構化證據不足）
    Call Text2_LostFocus()  ' @0x2340
End Sub

Sub Option3D4_Click(ByVal Index As Integer, ByVal arg1 As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSOption（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg4_0028 = ""  ' @0x2350
    If (local_00c6) = False Then GoTo @0x236e  ' 保留標籤：target_mid_stmt；@0x2360
    GoTo Label_25a6  ' 保留標籤：user_goto_or_exit_unknown；@0x236a；Select dispatch 雙目標分支
    Select Case local_00c6
    Case 1
        var_seg4_0024 = "printer"  ' @0x237a
    Case 2
        var_seg4_0024 = "file"  ' @0x23a0
        If ((Right$(local_0040.prop_0c, 1) <> "\")) Then  ' @0x23b4
            global_00ca = (local_0040.prop_0c + "\")  ' @0x23d6
        Else
            global_00ca = local_0040.prop_0c  ' @0x23fa
        End If
        Select Case local_0096.prop_14(local_0096.prop_13)  ' @0x240e；DUP_SELECT Select Case 頭（第二十二輪 D）
        GoTo Label_2570  ' 保留標籤：user_goto_or_exit_unknown；@0x2426；Select dispatch 雙目標分支
        Select Case local_0096.prop_14(local_0096.prop_13)
        Case "gif8"
            var_seg4_0028 = (("-sOutputFile=" & global_00ca) & "ofile%d.gif")  ' @0x2444
        Case "gifmono"
            var_seg4_0028 = (("-sOutputFile=" & global_00ca) & "ofile%d.gif")  ' @0x249c
        Case "bit"
            var_seg4_0028 = (("-sOutputFile=" & global_00ca) & "ofile%d.bit")  ' @0x24f0
        Case Else
            var_seg4_0028 = (("-sOutputFile=" & global_00ca) & "ofile%d.prn")  ' @0x2530
        End Select
    Case Else
        Select Case local_0096.prop_14(local_0096.prop_13)
        Case 0
            local_0096.prop_13 = 0  ' @0x2580
            var_seg4_002c = ""  ' @0x258e
        End Select
    End Select
    Label_25a6:  ' 保留標籤（結構化證據不足）
    global_00ca = local_0096.prop_14(local_0096.prop_13)  ' @0x25a6
    If ((global_00ca = "win")) Then  ' @0x25c0
        var_seg4_0024 = "screen"  ' @0x25d8
        local_00c6 = 0  ' @0x25ee
    End If
    If ((((global_00ca = "gif8") Or (global_00ca = "gifmono")) Or (global_00ca = "bit"))) Then  ' @0x25fa
        var_seg4_0024 = "file"  ' @0x2640
        local_00c6 = 2  ' @0x2654
    End If
    Call Form1_Proc0()  ' @0x2660
End Sub

Sub Option3D5_Click(ByVal Index As Integer, ByVal arg1 As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（VBX:SSOption（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg4_002c = ""  ' @0x2670
    If (local_00cc) = False Then GoTo @0x268e  ' 保留標籤：target_mid_stmt；@0x2680
    GoTo Label_2932  ' 保留標籤：user_goto_or_exit_unknown；@0x268a；Select dispatch 雙目標分支
    Select Case local_00cc
    Case 3
        var_seg4_002c = "-r75x75"  ' @0x269a
    Case 4
        var_seg4_002c = "-r150x150"  ' @0x26c0
    Case 5
        var_seg4_002c = "-r300x300"  ' @0x26e8
    Case 1
        If ((local_0096.prop_13 = 0)) = False Then GoTo @0x274c  ' 保留標籤：target_mid_stmt；@0x2710
        var_seg4_002c = "-g640x480 port_scr.ps"  ' @0x2724
        GoTo Label_27bc  ' 保留標籤：user_goto_or_exit_unknown；@0x2748
        If (((local_0096.prop_13 > 0) And (local_0096.prop_13 < 15))) = False Then GoTo Label_2794  ' 保留標籤：unreachable_part
        var_seg4_002c = "port_prn.ps"  ' @0x2774
        GoTo Label_27bc  ' 保留標籤：user_goto_or_exit_unknown；@0x278e
        Label_2794:  ' 保留標籤（結構化證據不足）
        var_seg4_002c = "-g640x480 port_gif.ps"  ' @0x2794
    Case 2
        If ((local_0096.prop_13 = 0)) = False Then GoTo @0x2808  ' 保留標籤：target_mid_stmt；@0x27cc
        var_seg4_002c = "-g800x600 p800_win.ps"  ' @0x27e0
        GoTo Label_2878  ' 保留標籤：user_goto_or_exit_unknown；@0x2804
        If (((local_0096.prop_13 > 0) And (local_0096.prop_13 < 15))) = False Then GoTo Label_2850  ' 保留標籤：unreachable_part
        var_seg4_002c = "port_prn.ps"  ' @0x2830
        GoTo Label_2878  ' 保留標籤：user_goto_or_exit_unknown；@0x284a
        Label_2850:  ' 保留標籤（結構化證據不足）
        var_seg4_002c = "-g800x600 p800_gif.ps"  ' @0x2850
    Case 6
        If ((local_0096.prop_13 = 0)) = False Then GoTo @0x28c4  ' 保留標籤：target_mid_stmt；@0x2888
        var_seg4_002c = "-g640x480 uppr_scr.ps"  ' @0x289c
        GoTo Label_292a  ' 保留標籤：user_goto_or_exit_unknown；@0x28c0
        If (((local_0096.prop_13 > 0) And (local_0096.prop_13 < 15))) = False Then GoTo Label_2902  ' 保留標籤：unreachable_part
        var_seg4_002c = ""  ' @0x28ec
        GoTo Label_292a  ' 保留標籤：user_goto_or_exit_unknown；@0x28fc
        Label_2902:  ' 保留標籤（結構化證據不足）
        var_seg4_002c = "-g640x480 uppr_gif.ps"  ' @0x2902
    End Select
    Label_2932:  ' 保留標籤（結構化證據不足）
    Call Form1_Proc0()  ' @0x2932
End Sub

Sub Text2_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_00d0 = 13)) Then  ' @0x2944
        local_0052.prop_0d = local_00c2.prop_0b  ' @0x2954
        local_00d0 = 0  ' @0x2966
    End If
End Sub

Sub Text2_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x29e8  ' @0x297a
    If ((local_0052.prop_0d <> local_00c2.prop_0b)) Then  ' @0x2980
        var_seg4_0030 = (-1)  ' @0x2998
        local_0052.prop_0d = local_00c2.prop_0b  ' @0x29a2
        Call Form1_Proc0()  ' @0x29b4
    End If
    On Error Resume Next  ' @0x29c0
    local_0052.method_4()  ' @0x29c6
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x29e4
    local_00d2 = MsgBox("Error in file search pattern - use something like *.ps or *.eps", 0, -1)  ' @0x29f0
    Resume Next  ' @0x2a48
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

