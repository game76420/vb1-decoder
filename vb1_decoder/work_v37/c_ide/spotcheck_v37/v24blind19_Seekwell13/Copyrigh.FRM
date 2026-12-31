VERSION 2.00
Begin Form Copyrightform
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   3
   Caption         =   "Registration, Copyright, License"
   ClientHeight    =   5880
   ClientLeft      =   855
   ClientTop       =   2415
   ClientWidth     =   8400
   FillColor       =   &H00FFFFFF&
   ForeColor       =   &H00004000&
   Height          =   5880
   Left            =   855
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2415
   Width           =   8400
   Begin CommonDialog Printerdialog
      Height          =   30
      Left            =   3660
      Top             =   5280
      Width           =   30
   End
   Begin PictureBox Copyright
      BorderStyle     =   0
      FillColor       =   &H00004000&
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      ForeColor       =   &H00000000&
      Height          =   5715
      Left            =   120
      ScaleMode       =   1
      TabIndex        =   0
      Top             =   60
      Width           =   8175
      Begin CommandButton Exitbutton
         Caption         =   "&Close"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   435
         Left            =   7080
         TabIndex        =   2
         Top             =   120
         Width           =   1035
      End
      Begin CommandButton Printbutton
         Caption         =   "&Print Registration Form"
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   435
         Left            =   4860
         TabIndex        =   1
         Top             =   120
         Width           =   2175
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Copyrightform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Copyrightform] [event-tail] ff23 0000000000000000000000001115000000000000d914000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Copyrightform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Copyrightform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Printerdialog] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [Printerdialog] [event-tail] ff0  (raw, not a design property)
' [Copyright] [event-tail] ff0  (raw, not a design property)
' [Copyright] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Exitbutton] [event-tail] ff11 a1140000000000000000000000000000000000000000 (raw, not a design property)
' [Printbutton] [event-tail] ff11 49150000000000000000000000000000000000000000 (raw, not a design property)

Sub Exitbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_vt30()  ' @0x2；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg8_0020.prop_0e = (0)  ' @0x12
    var_seg8_0020.prop_04 = QBColor(2)  ' @0x20
    var_seg8_0020.prop_0d = 12  ' @0x30
    var_seg8_0020.Print ""  ' @0x40
    var_seg8_0020.Print "Important Information"  ' @0x56
    var_seg8_0020.prop_04 = QBColor(0)  ' @0x80
    var_seg8_0020.prop_0d = 8.25#  ' @0x90
    var_seg8_0020.prop_0e = (0)  ' @0xa6
    var_seg8_0020.prop_11 = (0)  ' @0xb4
    var_seg8_0020.Print ""  ' @0xc2
    var_seg8_0020.Print "This is a shareware product.  If, after review and evaluation, you like the software and continue to use it, you "  ' @0xd8
    var_seg8_0020.Print "must register as a user.  Shareware is based on trust, and we hope that you will register.  You may register via "  ' @0x15e
    var_seg8_0020.Print (("CompuServe (GO SWREG, Registration ID " & var_seg8_0024) & ") or directly with Informatik Inc. If you register with Informatik,  ")  ' @0x1e4
    var_seg8_0020.Print "please press the'Print Registration Form' button above.  Please read the REGISTER.TXT file for more details."  ' @0x27a
    var_seg8_0020.Print ""  ' @0x2fc
    var_seg8_0020.Print (((("The registration fee is U.S. $ " & Format$(var_seg8_0026, "#.00")) & " plus $ ") & Format$(var_seg8_0028, "#.00")) & " shipping and handling.  Upon registration, Informatik Inc. will ")  ' @0x312
    var_seg8_0020.Print (("send you a 3.5" & Chr$(34)) & " master diskette (latest version), a printed User Guide and a formal Registration Certificate.  ")  ' @0x3e0
    var_seg8_0020.Print "Registered users are entitled to telephone, Internet or CompuServe support, and free software upgrades "  ' @0x47e
    var_seg8_0020.Print "during first year."  ' @0x4fa
    var_seg8_0020.Print ""  ' @0x522
    var_seg8_0020.Print "This product and the documents are copyright protected.  Please read the LICENSE section of VENDINFO "  ' @0x538
    var_seg8_0020.Print "file.  You may freely distribute the program to your friends, BBS Systems, and others who may find it useful.  "  ' @0x5b2
    var_seg8_0020.Print "You may NOTmodify the program, charge a fee for the distribution of the program, or do anything that would "  ' @0x636
    var_seg8_0020.Print "violate the copyright."  ' @0x6b6
    var_seg8_0020.Print ""  ' @0x6e2
    var_seg8_0020.Print "This product is supplied 'As Is'.  Informatik Inc. and its suppliers disclaim all responsibility.  Please read the "  ' @0x6f8
    var_seg8_0020.Print "LIMITED WARRANTY section in the VENDINFO file. If the file is missing, then do not use the system."  ' @0x780
    var_seg8_0020.Print ""  ' @0x7f8
    var_seg8_0020.Print "For further information send an email message to info@informatik.com or CompuServe 76534,1166 "  ' @0x80e
    var_seg8_0020.Print "or write to  "  ' @0x882
    var_seg8_0020.Print ""  ' @0x8a4
    var_seg8_0020.prop_04 = QBColor(2)  ' @0x8ba
    var_seg8_0020.prop_0e = (0)  ' @0x8ca
    var_seg8_0020.prop_0d = 9.6#  ' @0x8d8
    var_seg8_0020.Print "Informatik Inc, P.O.Box 868, Devon, Pennsylvania 19333, USA"  ' @0x8ee
    var_seg8_0020.prop_04 = QBColor(0)  ' @0x93e
    var_seg8_0020.Print ""  ' @0x94e
    var_seg8_0020.Print (("Copyright " & Chr$(169)) & " 1994-1995 Informatik Inc.  All rights reserved.")  ' @0x964
    var_seg8_0020.Print "Infothek is a Trademark of Informatik Inc."  ' @0x9ce
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.prop_05 = ((global_002c.prop_02 - global_001c.prop_07) / 2)  ' @0xa16
    global_001c.prop_06 = 720  ' @0xa3a
End Sub

Sub Printbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg8_0030.prop_1a = -1  ' @0xa52
    On Error GoTo @0x1294  ' @0xa60
    var_seg8_0030.prop_0b = (((8 Or 0) Or 4) Or 1048576)  ' @0xa66
    var_seg8_0030.prop_07 = 5  ' @0xa90
    global_0036.prop_0e = (-1440)  ' @0xa9e
    global_0036.prop_0f = (-1440)  ' @0xab0
    global_0036.prop_0c = 1440  ' @0xac2
    global_0036.prop_0d = 1440  ' @0xad2
    global_0036.prop_06 = 12  ' @0xae2
    global_0036.prop_05 = "Arial"  ' @0xaf2
    global_0036.Line (0, 0), (8640, 0)  ' @0xb0c
    local_0038 = "Software Registration Form        "  ' @0xb28
    global_0036.Print ""  ' @0xb5c
    global_0036.prop_0c = ((8640 - Me.TextWidth(local_0038)) / 2#)  ' @0xb72
    global_0036.Print local_0038  ' @0xb9a
    global_0036.Print ""  ' @0xbaa
    global_0036.Line (8640, 0)  ' @0xbc0
    global_0036.Print ""  ' @0xbd6
    global_0036.Print ""  ' @0xbec
    global_0036.Print ""  ' @0xc02
    global_0036.Print (("Please register me/us for " & var_seg8_003c) & ".")  ' @0xc18
    global_0036.Print ""  ' @0xc5e
    local_003e = global_0036.prop_0d  ' @0xc74
    global_0036.Line (300, 300) B  ' @0xc82
    global_0036.Print "  "  ' @0xc9a
    global_0036.Print
    local_0042 = global_0036.prop_0c  ' @0xcb4
    global_0036.prop_0d = local_003e  ' @0xcc2
    global_0036.Print (("Enclosed please find our check in the amount of U.S. $ " & Format$((var_seg8_0026 + var_seg8_0028), "#.00")) & " (incl s/h).")  ' @0xcd0
    global_0036.Print ""  ' @0xd5a
    local_003e = global_0036.prop_0d  ' @0xd70
    global_0036.Line (300, 300) B  ' @0xd7e
    global_0036.prop_0c = local_0042  ' @0xd96
    global_0036.prop_0d = local_003e  ' @0xda4
    global_0036.Print "We want to register.  Please advise us of available payment methods."  ' @0xdb2
    global_0036.Print ""  ' @0xe0c
    global_0036.Print "Name and address:   "  ' @0xe22
    global_0036.Print
    local_0042 = global_0036.prop_0c  ' @0xe4e
    local_0046 = "_______________________________"  ' @0xe5c
    global_0036.Print local_0046  ' @0xe8c
    global_0036.Print ""  ' @0xe9c
    global_0036.prop_0c = local_0042  ' @0xeb2
    global_0036.Print local_0046  ' @0xec0
    global_0036.Print ""  ' @0xed0
    global_0036.prop_0c = local_0042  ' @0xee6
    global_0036.Print local_0046  ' @0xef4
    global_0036.Print ""  ' @0xf04
    global_0036.prop_0c = local_0042  ' @0xf1a
    global_0036.Print local_0046  ' @0xf28
    global_0036.Print ""  ' @0xf38
    global_0036.Print ""  ' @0xf4e
    global_0036.Print "Telephone No"  ' @0xf64
    global_0036.Print
    global_0036.prop_0c = local_0042  ' @0xf88
    global_0036.Print local_0046  ' @0xf96
    global_0036.Print ""  ' @0xfa6
    global_0036.Print "Fax No"  ' @0xfbc
    global_0036.Print
    global_0036.prop_0c = local_0042  ' @0xfda
    global_0036.Print local_0046  ' @0xfe8
    global_0036.Print ""  ' @0xff8
    global_0036.Print "Email: "  ' @0x100e
    global_0036.Print
    global_0036.prop_0c = local_0042  ' @0x102c
    global_0036.Print local_0046  ' @0x103a
    global_0036.Print ""  ' @0x104a
    global_0036.Print "Date: "  ' @0x1060
    global_0036.Print
    global_0036.prop_0c = local_0042  ' @0x107e
    global_0036.Print local_0046  ' @0x108c
    global_0036.Print ""  ' @0x109c
    global_0036.Print ""  ' @0x10b2
    global_0036.Print "Where did you get"  ' @0x10c8
    global_0036.Print "this software?"  ' @0x10ee
    global_0036.Print
    global_0036.prop_0c = local_0042  ' @0x1114
    global_0036.Print local_0046  ' @0x1122
    global_0036.Print ""  ' @0x1132
    global_0036.Print ""  ' @0x1148
    global_0036.Print ""  ' @0x115e
    global_0036.Print ""  ' @0x1174
    global_0036.Line (8640, 0)  ' @0x118a
    global_0036.Print ""  ' @0x11a0
    global_0036.Print "Send this form and your check to:"  ' @0x11b6
    global_0036.Print ""  ' @0x11ec
    global_0036.Print "Informatik Inc."  ' @0x1202
    global_0036.Print "P.O. Box 868"  ' @0x1226
    global_0036.Print "Devon, Pennsylvania 19333"  ' @0x1248
    global_0036.method_17()  ' @0x1276；method_17 推定 PrintForm（Tier B 名稱）
End Sub

