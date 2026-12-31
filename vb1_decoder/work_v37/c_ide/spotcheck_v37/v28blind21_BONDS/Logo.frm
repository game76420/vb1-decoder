VERSION 5.00
Begin VB.Form Logo
   BackColor       =   &H00C0C0C0&
   Caption         =   "Bond Tracker"
   ControlBox      =   0   'False
   Height          =   5004
   Icon            =   "Logo.frx":0000
   Left            =   1812
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2556
   Width           =   7572
   Begin SSPanel SSPanel1
      Alignment       =   7   ' [inferred VBX prop name]
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
      BevelInner      =   0   ' [inferred VBX prop name]
      BevelOuter      =   2   ' [inferred VBX prop name]
      BevelWidth      =   5   ' [inferred VBX prop name]
      BorderWidth     =   3   ' [inferred VBX prop name]
      Caption         =   ""   ' [inferred VBX prop name]
      FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
      FloodShowPct    =   255   ' [inferred VBX prop name]
      FloodType       =   0   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Arial"
         Size            =   13.8
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   2892
      Left            =   120
      Outline         =   0   'False   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
      TabIndex        =   1   ' [inferred VBX prop name]
      Top             =   120
      Width           =   7332
      Begin SSPanel SSPanel5
         Alignment       =   7   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   0   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   0   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "This fine software is being brought to you by:"   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
            Name            =   "Arial"
            Size            =   13.8
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Font3D          =   4   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   492
         Left            =   120
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   8   ' [inferred VBX prop name]
         Top             =   120
         Width           =   7092
      End
      Begin SSPanel SSPanel2
         Alignment       =   7   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   0   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   0   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "Full Sail Software"   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
            Name            =   "Arial"
            Size            =   24
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   -1
            Strikethrough   =   0
         EndProperty
         Font3D          =   2   ' [inferred VBX prop name]
         ForeColor       =   &H000000FF&   ' [inferred VBX prop name]
         Height          =   612
         Left            =   1560
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   2   ' [inferred VBX prop name]
         Top             =   600
         Width           =   4212
      End
      Begin SSPanel SSPanel3
         Alignment       =   7   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   0   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   0   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "6324 Canyon Circle"   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
            Name            =   "Arial"
            Size            =   18
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   -1
            Strikethrough   =   0
         EndProperty
         Font3D          =   2   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   492
         Left            =   1800
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   3   ' [inferred VBX prop name]
         Top             =   1080
         Width           =   3492
      End
      Begin SSPanel SSPanel4
         Alignment       =   7   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   0   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   0   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "Fort Worth, Texas 76133"   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
            Name            =   "Arial"
            Size            =   18
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   -1
            Strikethrough   =   0
         EndProperty
         Font3D          =   2   ' [inferred VBX prop name]
         ForeColor       =   &H00FF0000&   ' [inferred VBX prop name]
         Height          =   492
         Left            =   1320
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   4   ' [inferred VBX prop name]
         Top             =   1560
         Width           =   4572
      End
      Begin SSPanel SSPanel6
         Alignment       =   7   ' [inferred VBX prop name]
         AutoSize        =   0   'False   ' [inferred VBX prop name]
         BackColor       =   &H00C0C0C0&   ' [inferred VBX prop name]
         BevelInner      =   0   ' [inferred VBX prop name]
         BevelOuter      =   2   ' [inferred VBX prop name]
         BevelWidth      =   0   ' [inferred VBX prop name]
         BorderWidth     =   0   ' [inferred VBX prop name]
         Caption         =   "Thanks for using Bond Tracker! If you haven't registered, Please do!"   ' [inferred VBX prop name]
         FloodColor      =   &H00FF0000&   ' [inferred VBX prop name]
         FloodShowPct    =   255   ' [inferred VBX prop name]
         FloodType       =   0   ' [inferred VBX prop name]
         BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
            Name            =   "Arial"
            Size            =   13.8
            Charset         =   0   ' [generated]
            Weight          =   700   ' [inferred from flag]
            Underline       =   0
            Italic          =   0
            Strikethrough   =   0
         EndProperty
         Font3D          =   4   ' [inferred VBX prop name]
         ForeColor       =   &H00000000&   ' [inferred VBX prop name]
         Height          =   732
         Left            =   120
         Outline         =   0   'False   ' [inferred VBX prop name]
         RoundedCorners  =   255   ' [inferred VBX prop name]
         ShadowColor     =   &H00000000&   ' [inferred VBX prop name]
         TabIndex        =   5   ' [inferred VBX prop name]
         Top             =   2040
         Width           =   7092
      End
   End
   Begin VB.PictureBox Picture2
      BackColor       =   &H00C0C0C0&
      BorderStyle     =   0
      Height          =   1992
      Left            =   2640
      Picture         =   "Logo.frx":030A
      ScaleMode       =   1
      TabIndex        =   0
      Top             =   3000
      Width           =   1272
   End
   Begin SSCommand Command2
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      Caption         =   "Print Registration Form"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   492
      Left            =   4320
      Outline         =   255   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      TabIndex        =   6   ' [inferred VBX prop name]
      Top             =   3240
      Width           =   2772
   End
   Begin SSCommand Command1
      AutoSize        =   0   'False   ' [inferred VBX prop name]
      BevelWidth      =   2   ' [inferred VBX prop name]
      Caption         =   "Thanks!!!!"   ' [inferred VBX prop name]
      BeginProperty Font {0BE35203-8F91-11CE-9DE3-00AA004BB851}
         Name            =   "Helv"
         Size            =   9.6
         Charset         =   0   ' [generated]
         Weight          =   700   ' [inferred from flag]
         Underline       =   0
         Italic          =   0
         Strikethrough   =   0
      EndProperty
      Font3D          =   2   ' [inferred VBX prop name]
      ForeColor       =   &H00000000&   ' [inferred VBX prop name]
      Height          =   492
      Left            =   4320
      Outline         =   255   ' [inferred VBX prop name]
      RoundedCorners  =   255   ' [inferred VBX prop name]
      TabIndex        =   7   ' [inferred VBX prop name]
      Top             =   3960
      Width           =   2772
   End
End
Attribute VB_Name = "Logo"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Logo] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Logo] [structural] prop_44 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Logo] [structural] prop_45 = 10 (runtime propmap blank slot, internal/design property; true name unresolved, inferred)
' [Logo] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [SSPanel1] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel5] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel5] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel2] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel3] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel3] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel4] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel4] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [SSPanel6] [VBX class SSPanel: requires the original .VBX; class name inferred from stream]
' [SSPanel6] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Picture2] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command2] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [Command2] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Command2] [no-picture] Picture sentinel len=0 (not set at design time)
' [Command1] [VBX class SSCommand: requires the original .VBX; class name inferred from stream]
' [Command1] [VBX has no VB6 equivalent; kept as-is, will not load in VB6 IDE]
' [Command1] [no-picture] Picture sentinel len=0 (not set at design time)

' [module init / declarations: pseudo-Basic, not original source]
' === 家舱﹍てLogo ===
    ' ENDPROC  ' @2235

Sub Command1_Click()  ' desc=5436
    ' PROCENTRY 把计磞瓃  ' @2248
    (-50)  ' @2254
    Picture2.prop_007d = i  ' @2274
    Next ' セ砰铬 @2274  ' @2284
    For i = 1# To 1000  ' @2290
    Next ' セ砰铬 @22a4  ' @22a4
    If (Zoom = "On") Then ExplodeForm(List, (-1)) Else List.Show()  ' @22b2
    Logo.Show/SetFocus ' よ猭 kind24崩代  ' @22ee
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @22f6
End Sub

Sub Form_Load()  ' desc=5482
    ' PROCENTRY 把计磞瓃  ' @230b
    If (WindowState = 0) Then  ' @2317
        Me.Move(((Screen.prop_00d2 - Logo.prop_00d2) / 2#), ((Screen.prop_00db - Logo.prop_00db) / 2#))  ' @2327
        ' End If/Else 夹癘kind35  ' @2377
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @237d
End Sub

Sub Command2_Click()  ' desc=5528
    ' PROCENTRY 把计磞瓃  ' @2392
    Printer.Print "                    FULL SAIL SOFTWARE PRODUCTS ORDER FORM"; ' Print崩代  ' @23a0
    Printer.Print "                    **************************************"; ' Print崩代  ' @23ee
    Printer.Print ""; ' Print崩代  ' @243c
    Printer.Print ""; ' Print崩代  ' @2450
    Printer.Print ""; ' Print崩代  ' @2464
    Printer.Print "Name: __________________________________________   Date: _______________"; ' Print崩代  ' @2478
    Printer.Print ""; ' Print崩代  ' @24d4
    Printer.Print "Address: _______________________________________________________________"; ' Print崩代  ' @24e8
    Printer.Print ""; ' Print崩代  ' @2544
    Printer.Print "City _______________________________  State_____  Zip___________________"; ' Print崩代  ' @2558
    Printer.Print ""; ' Print崩代  ' @25b4
    Printer.Print "Phone: ______________________________"; ' Print崩代  ' @25c8
    Printer.Print ""; ' Print崩代  ' @2602
    Printer.Print "Comments__________________________________________________________________"; ' Print崩代  ' @2616
    Printer.Print ""; ' Print崩代  ' @2674
    Printer.Print "__________________________________________________________________________"; ' Print崩代  ' @2688
    Printer.Print ""; ' Print崩代  ' @26e6
    Printer.Print "Where did you obtain this product from? __________________________________"; ' Print崩代  ' @26fa
    Printer.Print ""; ' Print崩代  ' @2758
    Printer.Print "Description                                   Price     Qty        Totals"; ' Print崩代  ' @276c
    Printer.Print "--------------------------------------------  -------   ------     ----------"; ' Print崩代  ' @27ca
    Printer.Print ""; ' Print崩代  ' @282c
    Printer.Print "Registration number for Bond Tracker v2.0      $6.00    ______     __________"; ' Print崩代  ' @2840
    Printer.Print "for Windows 3.1"; ' Print崩代  ' @28a2
    Printer.Print ""; ' Print崩代  ' @28c6
    Printer.Print ""; ' Print崩代  ' @28da
    Printer.Print "Registration number for Lottery Manager        $5.00    ______     __________"; ' Print崩代  ' @28ee
    Printer.Print "for Windows 3.1"; ' Print崩代  ' @2950
    Printer.Print ""; ' Print崩代  ' @2974
    Printer.Print ""; ' Print崩代  ' @2988
    Printer.Print "Registration number for WinMinder              $4.00    ______     __________"; ' Print崩代  ' @299c
    Printer.Print "for Windows 3.1"; ' Print崩代  ' @29fe
    Printer.Print ""; ' Print崩代  ' @2a22
    Printer.Print ""; ' Print崩代  ' @2a36
    Printer.Print "        !!!! SPECIAL OFFER !!!!!"; ' Print崩代  ' @2a4a
    Printer.Print ""; ' Print崩代  ' @2a7e
    Printer.Print "For only $10.00, receive a disk with all three programs "; ' Print崩代  ' @2a92
    Printer.Print "and registration numbers for each one. Save $5.00 off"; ' Print崩代  ' @2ade
    Printer.Print "the regular price!"; ' Print崩代  ' @2b28
    Printer.Print ""; ' Print崩代  ' @2b4e
    Printer.Print "                                      Special Offer - All three      $10.00"; ' Print崩代  ' @2b62
    Printer.Print ""; ' Print崩代  ' @2bc2
    Printer.Print ""; ' Print崩代  ' @2bd6
    Printer.Print "                                                           TOTAL $ __________"; ' Print崩代  ' @2bea
    Printer.Print ""; ' Print崩代  ' @2c4c
    Printer.Print ""; ' Print崩代  ' @2c60
    Printer.Print "Please make checks payable to Linda Perry and"; ' Print崩代  ' @2c74
    Printer.Print "mail payment and order form to:"; ' Print崩代  ' @2cb6
    Printer.Print ""; ' Print崩代  ' @2cea
    Printer.Print "                  FULL SAIL SOFTWARE"; ' Print崩代  ' @2cfe
    Printer.Print "                  6324 CANYON CIRCLE"; ' Print崩代  ' @2d36
    Printer.Print "                  FORT WORTH, TX 76133"; ' Print崩代  ' @2d6e
    Printer.Print ""; ' Print崩代  ' @2da8
    Printer.Print ""; ' Print崩代  ' @2dbc
    Printer.Print ""; ' Print崩代  ' @2dd0
    Printer.Print ""; ' Print崩代  ' @2de4
    Printer.Print "                  THANK YOU FOR YOUR ORDER!!!!!!!!!!!"; ' Print崩代  ' @2df8
    Printer.Print ""; ' Print崩代  ' @2e42
    Printer.Method_34() ' よ猭絏崩代  ' @2e56
    ' 祘Ю睲瞶epilogue獶 Return/Exit  ' @2e66
End Sub

