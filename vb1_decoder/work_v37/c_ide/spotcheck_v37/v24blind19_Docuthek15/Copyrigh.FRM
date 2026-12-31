VERSION 2.00
Begin Form Copyrightform
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   3
   Caption         =   "Registration, Copyright, License"
   ClientHeight    =   5880
   ClientLeft      =   1890
   ClientTop       =   1125
   ClientWidth     =   8400
   FillColor       =   &H00FFFFFF&
   ForeColor       =   &H00004000&
   Height          =   5880
   Left            =   1890
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1125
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
      Left            =   180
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
' [Copyrightform] [event-tail] ff23 000000000000000000000000292b000000000000f12a000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Copyrightform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Copyrightform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Printerdialog] [VBX class CommonDialog: requires the original .VBX; class name inferred from stream]
' [Printerdialog] [event-tail] ff0  (raw, not a design property)
' [Copyright] [event-tail] ff0  (raw, not a design property)
' [Copyright] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Exitbutton] [event-tail] ff11 b92a0000000000000000000000000000000000000000 (raw, not a design property)
' [Printbutton] [event-tail] ff11 612b0000000000000000000000000000000000000000 (raw, not a design property)

Sub Exitbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_vt30()  ' @0x2；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg9_0020.prop_0e = (0)  ' @0x12
    var_seg9_0020.prop_04 = QBColor(2)  ' @0x20
    var_seg9_0020.prop_0d = 12  ' @0x30
    var_seg9_0020.Print ""  ' @0x40
    var_seg9_0020.Print "Important Information"  ' @0x56
    var_seg9_0020.prop_04 = QBColor(0)  ' @0x80
    var_seg9_0020.prop_0d = 8.25#  ' @0x90
    var_seg9_0020.prop_0e = (0)  ' @0xa6
    var_seg9_0020.prop_11 = (0)  ' @0xb4
    var_seg9_0020.Print ""  ' @0xc2
    var_seg9_0020.Print "This is a shareware product.  If, after review and evaluation, you like the software and continue to use it, you "  ' @0xd8
    var_seg9_0020.Print "must register as a user.  Shareware is based on trust, and we hope that you will register.  You may register via "  ' @0x15e
    var_seg9_0020.Print (("CompuServe (GO SWREG, Registration ID " & var_seg9_0024) & ") or directly with Informatik Inc. If you register with Informatik,  ")  ' @0x1e4
    var_seg9_0020.Print "please press the'Print Registration Form' button above.  Please read the REGISTER.TXT file for more details."  ' @0x27a
    var_seg9_0020.Print ""  ' @0x2fc
    var_seg9_0020.Print (((("The registration fee is U.S. $ " & Format$(var_seg9_0026, "#.00")) & " plus $ ") & Format$(var_seg9_0028, "#.00")) & " shipping and handling.  Upon registration, Informatik Inc. will ")  ' @0x312
    var_seg9_0020.Print (("send you a 3.5" & Chr$(34)) & " master diskette (latest version), a printed User Guide and a formal Registration Certificate.  ")  ' @0x3e0
    var_seg9_0020.Print "Registered users are entitled to telephone, Internet or CompuServe support, and free software upgrades "  ' @0x47e
    var_seg9_0020.Print ("during first year.  " & var_seg9_002a)  ' @0x4fa
    var_seg9_0020.Print ""  ' @0x52c
    var_seg9_0020.Print "This product and the documents are copyright protected.  Please read the LICENSE section of VENDINFO "  ' @0x542
    var_seg9_0020.Print "file.  You may freely distribute the program to your friends, BBS Systems, and others who may find it useful.  "  ' @0x5bc
    var_seg9_0020.Print "You may NOTmodify the program, charge a fee for the distribution of the program, or do anything that would "  ' @0x640
    var_seg9_0020.Print "violate the copyright."  ' @0x6c0
    var_seg9_0020.Print ""  ' @0x6ec
    var_seg9_0020.Print "This product is supplied 'As Is'.  Informatik Inc. and its suppliers disclaim all responsibility.  Please read the "  ' @0x702
    var_seg9_0020.Print "LIMITED WARRANTY section in the VENDINFO file. If the file is missing, then do not use the system."  ' @0x78a
    var_seg9_0020.Print ""  ' @0x802
    var_seg9_0020.Print "The TIFF and GIF compression And decompression capabilities included in this program are licensed under """  ' @0x818
    var_seg9_0020.Print "US Patent No 4,558,302 and foreign counterparts."  ' @0x896
    var_seg9_0020.Print ""  ' @0x8dc
    var_seg9_0020.prop_04 = QBColor(2)  ' @0x8f2
    var_seg9_0020.prop_0e = (0)  ' @0x902
    var_seg9_0020.prop_0d = 9.6#  ' @0x910
    var_seg9_0020.Print "Informatik Inc, P.O.Box 868, Devon, Pennsylvania 19333, USA  info@informatik.com"  ' @0x926
    var_seg9_0020.prop_04 = QBColor(0)  ' @0x98c
    var_seg9_0020.Print ""  ' @0x99c
    var_seg9_0020.Print (("Copyright " & Chr$(169)) & " 1994-1995 Informatik Inc.  All rights reserved.")  ' @0x9b2
    var_seg9_0020.Print "Infothek is a Trademark of Informatik Inc."  ' @0xa1c
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.prop_05 = ((global_002e.prop_02 - global_001c.prop_07) / 2)  ' @0xa64
    global_001c.prop_06 = 720  ' @0xa88
End Sub

Sub Printbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg9_0032.prop_1a = -1  ' @0xaa0
    On Error GoTo @0x156a  ' @0xaae
    var_seg9_0032.prop_0b = (((8 Or 0) Or 4) Or 1048576)  ' @0xab4
    var_seg9_0032.prop_07 = 5  ' @0xade
    global_0038.prop_0e = (-1440)  ' @0xaec
    global_0038.prop_0f = (-840)  ' @0xafe
    global_0038.prop_0c = 1440  ' @0xb10
    global_0038.prop_0d = 1440  ' @0xb20
    global_0038.prop_06 = 12  ' @0xb30
    global_0038.prop_05 = "Arial"  ' @0xb40
    global_0038.Line (0, 0), (8640, 0)  ' @0xb5a
    local_003a = "Software Registration Form        "  ' @0xb76
    global_0038.Print ""  ' @0xbaa
    global_0038.prop_0c = ((8640 - Me.TextWidth(local_003a)) / 2#)  ' @0xbc0
    global_0038.Print local_003a  ' @0xbe8
    global_0038.Print ""  ' @0xbf8
    global_0038.Line (8640, 0)  ' @0xc0e
    global_0038.Print ""  ' @0xc24
    global_0038.Print ""  ' @0xc3a
    global_0038.Print (("Please register me/us for ______ copies of " & var_seg9_003e) & ".     ")  ' @0xc50
    global_0038.Print (("U.S. $ " & Format$((var_seg9_0026 + var_seg9_0028), "#.00")) & " (including shiping and handling) per copy.")  ' @0xcac
    global_0038.Print "(For Pennsylvania orders, please add the sales tax.)"  ' @0xd24
    global_0038.Print ""  ' @0xd6e
    local_0040 = global_0038.prop_0d  ' @0xd84
    global_0038.Line (300, 300) B  ' @0xd92
    global_0038.Print "  "  ' @0xdaa
    global_0038.Print
    local_0044 = (global_0038.prop_0c + 60)  ' @0xdc4
    global_0038.prop_0d = local_0040  ' @0xdda
    global_0038.Print "Enclosed please find our check."  ' @0xde8
    global_0038.Print ""  ' @0xe1c
    local_0040 = global_0038.prop_0d  ' @0xe32
    global_0038.Line (300, 300) B  ' @0xe40
    global_0038.prop_0c = local_0044  ' @0xe58
    global_0038.prop_0d = local_0040  ' @0xe66
    global_0038.Print "Charge our credit card (MasterCard and Visa Card only)."  ' @0xe74
    global_0038.Print ""  ' @0xec0
    global_0038.prop_0c = local_0044  ' @0xed6
    global_0038.Print "Credit Card Number: "  ' @0xee4
    global_0038.Print
    global_0038.prop_0c = (local_0044 + 2700)  ' @0xf10
    global_0038.Print "______________________________"  ' @0xf26
    global_0038.Print ""  ' @0xf5a
    global_0038.prop_0c = local_0044  ' @0xf70
    global_0038.Print "Name on Credit Card: "  ' @0xf7e
    global_0038.Print
    global_0038.prop_0c = (local_0044 + 2700)  ' @0xfaa
    global_0038.Print "______________________________"  ' @0xfc0
    global_0038.Print ""  ' @0xff4
    global_0038.prop_0c = local_0044  ' @0x100a
    global_0038.Print "Expiration Date: "  ' @0x1018
    global_0038.Print
    global_0038.prop_0c = (local_0044 + 2700)  ' @0x1040
    global_0038.Print "______________________________"  ' @0x1056
    global_0038.Print ""  ' @0x108a
    global_0038.prop_0c = local_0044  ' @0x10a0
    global_0038.Print "Signature: "  ' @0x10ae
    global_0038.Print
    global_0038.prop_0c = (local_0044 + 2700)  ' @0x10d0
    global_0038.Print "______________________________"  ' @0x10e6
    global_0038.Print ""  ' @0x111a
    global_0038.Print ""  ' @0x1130
    global_0038.Print ""  ' @0x1146
    global_0038.Print "Name and address:   "  ' @0x115c
    global_0038.Print
    local_0044 = global_0038.prop_0c  ' @0x1188
    local_0048 = "_____________________________________"  ' @0x1196
    global_0038.Print local_0048  ' @0x11cc
    global_0038.Print ""  ' @0x11dc
    global_0038.prop_0c = local_0044  ' @0x11f2
    global_0038.Print local_0048  ' @0x1200
    global_0038.Print ""  ' @0x1210
    global_0038.prop_0c = local_0044  ' @0x1226
    global_0038.Print local_0048  ' @0x1234
    global_0038.Print ""  ' @0x1244
    global_0038.prop_0c = local_0044  ' @0x125a
    global_0038.Print local_0048  ' @0x1268
    global_0038.Print ""  ' @0x1278
    global_0038.Print "Telephone No:"  ' @0x128e
    global_0038.Print
    global_0038.prop_0c = local_0044  ' @0x12b2
    global_0038.Print local_0048  ' @0x12c0
    global_0038.Print ""  ' @0x12d0
    global_0038.Print "Fax No:"  ' @0x12e6
    global_0038.Print
    global_0038.prop_0c = local_0044  ' @0x1304
    global_0038.Print local_0048  ' @0x1312
    global_0038.Print ""  ' @0x1322
    global_0038.Print "Email: "  ' @0x1338
    global_0038.Print
    global_0038.prop_0c = local_0044  ' @0x1356
    global_0038.Print local_0048  ' @0x1364
    global_0038.Print ""  ' @0x1374
    global_0038.Print "Date: "  ' @0x138a
    global_0038.Print
    global_0038.prop_0c = local_0044  ' @0x13a8
    global_0038.Print local_0048  ' @0x13b6
    global_0038.Print ""  ' @0x13c6
    global_0038.Print "Where did you get"  ' @0x13dc
    global_0038.Print "this software?"  ' @0x1402
    global_0038.Print
    global_0038.prop_0c = local_0044  ' @0x1428
    global_0038.Print local_0048  ' @0x1436
    global_0038.Print ""  ' @0x1446
    global_0038.Print ""  ' @0x145c
    global_0038.Line (8640, 0)  ' @0x1472
    global_0038.Print ""  ' @0x1488
    global_0038.Print "Send this form and your check to:"  ' @0x149e
    global_0038.Print "Informatik Inc."  ' @0x14d4
    global_0038.Print "P.O. Box 868"  ' @0x14f8
    global_0038.Print "Devon, Pennsylvania 19333 USA"  ' @0x151a
    global_0038.method_17()  ' @0x154c；method_17 推定 PrintForm（Tier B 名稱）
End Sub

