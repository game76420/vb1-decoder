VERSION 2.00
Begin Form Currentset
   BackColor       =   &H00808080&
   BorderStyle     =   3
   Caption         =   "Current Settings"
   ControlBox      =   0   'False
   Height          =   3225
   Left            =   4350
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   5220
   Width           =   5160
   Begin CheckBox RepeatsCheck
      BackColor       =   &H00808080&
      Caption         =   "Repeats Allowed"
      ForeColor       =   &H00000000&
      Height          =   225
      Left            =   450
      TabIndex        =   8
      Top             =   2580
      Width           =   1875
   End
   Begin CommandButton Command1
      Caption         =   "Ok"
      Height          =   375
      Left            =   0
      TabIndex        =   12
      Top             =   2850
      Width           =   5145
   End
   Begin TextBox Text2
      BackColor       =   &H00808080&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   375
      Left            =   4260
      TabIndex        =   10
      Top             =   1740
      Width           =   495
   End
   Begin CheckBox PBcheck
      BackColor       =   &H00808080&
      Caption         =   "Powerball Option"
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   2910
      TabIndex        =   9
      Top             =   1320
      Width           =   1965
   End
   Begin HScrollBar HScroll2
      Height          =   285
      LargeChange     =   2
      Left            =   2730
      Max             =   99
      Min             =   10
      TabIndex        =   11
      Top             =   2250
      Value           =   10
      Width           =   2295
   End
   Begin HScrollBar HScroll1
      Height          =   285
      LargeChange     =   2
      Left            =   120
      Max             =   99
      Min             =   9
      TabIndex        =   7
      Top             =   2250
      Value           =   10
      Width           =   2325
   End
   Begin TextBox Text1
      BackColor       =   &H00808080&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   375
      Left            =   1680
      TabIndex        =   6
      Top             =   1740
      Width           =   465
   End
   Begin Frame Frame1
      BackColor       =   &H00808080&
      Caption         =   "Picks per Line"
      ForeColor       =   &H00000000&
      Height          =   1065
      Left            =   240
      TabIndex        =   0
      Top             =   150
      Width           =   4695
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Seven"
         ForeColor       =   &H00000000&
         Height          =   315
         Index           =   7
         Left            =   3390
         TabIndex        =   5
         Top             =   360
         Width           =   885
      End
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Six"
         ForeColor       =   &H00000000&
         Height          =   315
         Index           =   6
         Left            =   2070
         TabIndex        =   4
         Top             =   660
         Width           =   915
      End
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Five"
         ForeColor       =   &H00000000&
         Height          =   315
         Index           =   5
         Left            =   2070
         TabIndex        =   3
         Top             =   330
         Width           =   1155
      End
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Four"
         ForeColor       =   &H00000000&
         Height          =   285
         Index           =   4
         Left            =   630
         TabIndex        =   2
         Top             =   630
         Width           =   1125
      End
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Three"
         ForeColor       =   &H00000000&
         Height          =   225
         Index           =   3
         Left            =   630
         TabIndex        =   1
         Top             =   330
         Width           =   1125
      End
   End
   Begin Label PBlabel
      BackColor       =   &H00808080&
      Caption         =   "Range 1  -"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   3030
      TabIndex        =   15
      Top             =   1770
      Width           =   1185
   End
   Begin Label Label2
      BackColor       =   &H00808080&
      Caption         =   "Main Selections"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   285
      Left            =   480
      TabIndex        =   14
      Top             =   1350
      Width           =   1845
   End
   Begin Line Line1
      X1              =   2580
      X2              =   2580
      Y1              =   1230
      Y2              =   2850
   End
   Begin Label MainLabel
      BackColor       =   &H00808080&
      Caption         =   "Range 1  -"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   450
      TabIndex        =   13
      Top             =   1770
      Width           =   1215
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Currentset] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Currentset] [event-tail] ff23 000000000000000000000000290f0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Currentset] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Currentset] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [RepeatsCheck] [event-tail] ff0  (raw, not a design property)
' [Command1] [event-tail] ff8 f10e0000000000000000000000000000 (raw, not a design property)
' [Text2] [event-tail] ff12 411000000000000000000000000000000000000000000000 (raw, not a design property)
' [PBcheck] [event-tail] ff8 d10f0000000000000000000000000000 (raw, not a design property)
' [HScroll2] [event-tail] ff9 990f00000000000000000000000000000000 (raw, not a design property)
' [HScroll1] [event-tail] ff9 610f00000000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff12 091000000000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [PBlabel] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Line1] [event-tail] ff0  (raw, not a design property)
' [Line1] [duplicate-suppressed] X1 = 2580   ' [inferred: line endpoints] (same property already emitted)
' [MainLabel] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    For local_001a = 3 To 7  ' @0x2
        If ((var_seg8_0020(local_001a).prop_13 = -1)) Then  ' @0x16
            global_0026.prop_12 = local_001a
        End If
    Next local_001a  ' @0x44
    If ((Val(local_002a.prop_0b) <= single_const#)) Then  ' @0x50
        local_002a.prop_0b = "9"
        global_0026.prop_15 = "0"  ' @0x7c
    End If
    If ((Val(local_002a.prop_0b) > 99)) Then  ' @0x96
        local_002a.prop_0b = "99"
        global_0026.prop_15 = "1"  ' @0xc8
    End If
    global_0026.prop_14 = local_002a.prop_0b  ' @0xe2
    If ((Val(local_002a.prop_0b) > single_const#)) Then  ' @0xfc
        global_0026.prop_15 = "1"
    End If
    global_0034 = local_0030.prop_0e  ' @0x12c
    If ((local_0038.prop_13 = 1)) Then  ' @0x13c
        global_003c = 1  ' @0x150
    Else
        global_003c = 0  ' @0x15e
    End If
    global_0026.prop_09 = -1  ' @0x16a
    global_0040.prop_09 = 0  ' @0x178
    global_0040.prop_2e = 0  ' @0x186
    global_0040.method_vt30()  ' @0x194；vtable offset 0x30 method，名稱未定
    Line1(1).prop_0f = 0  ' @0x19c
    Call seg4_Proc1()  ' @0x1b4
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0042 = 0)) Then  ' @0x1c4
        frame_words.method_21(((global_0048.prop_02 - global_0040.prop_07) / 2), ((global_0048.prop_03 - global_0040.prop_08) / 2))  ' @0x1d4；method_21 推定 Move（Tier B 名稱）
    End If
    local_004a = Val(global_0026.prop_12.prop_00)  ' @0x22c
    var_seg8_0020(local_004a).prop_13 = -1  ' @0x244
    local_002a.prop_0b = global_0026.prop_14.prop_00  ' @0x258
    local_0050.prop_0e = Val(global_0026.prop_14.prop_00)  ' @0x26e
    If ((local_0050.prop_0e = 9)) Then  ' @0x28a
        local_0056.prop_00 = "Range 0  -"
    End If
    local_0038.prop_13 = global_003c  ' @0x2bc
    If (((global_0034 > 9) And (global_0034 < 100))) Then  ' @0x2cc
        local_005c.prop_0b = global_0034
    End If
    If ((global_0060 = 0)) Then  ' @0x2f8
        local_005c.prop_08 = 0  ' @0x306
        local_0030.prop_06 = 0  ' @0x314
        local_0064.prop_13 = 0  ' @0x322
    Else
        local_005c.prop_08 = -1  ' @0x336
        local_0030.prop_06 = -1  ' @0x344
        local_005c.prop_0b = global_0034  ' @0x352
        If (((global_0034 > 9) And (global_0034 < 100))) Then  ' @0x366
            local_0030.prop_0e = global_0034
        End If
        local_0064.prop_13 = 1  ' @0x38e
    End If
End Sub

Sub HScroll1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（HScrollBar（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_002a.prop_0b = local_0050.prop_0e  ' @0x3a8
    If ((local_0050.prop_0e = 9)) Then  ' @0x3be
        local_0056.prop_00 = "Range 0  -"  ' @0x3d2
    Else
        local_0056.prop_00 = "Range 1  -"  ' @0x3f8
    End If
End Sub

Sub HScroll2_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（HScrollBar（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_005c.prop_0b = local_0030.prop_0e  ' @0x424
End Sub

Sub PBcheck_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0064.prop_13 = 1)) Then  ' @0x442
        local_005c.prop_08 = -1  ' @0x456
        local_0030.prop_06 = -1  ' @0x464
        global_0060 = 1  ' @0x472
        If ((global_0034 < 10)) Then  ' @0x47a
            local_0030.prop_0e = Val(local_002a.prop_0b)
        End If
        local_005c.prop_0b = local_0030.prop_0e  ' @0x49e
    Else
        local_005c.prop_08 = 0  ' @0x4ba
        local_0030.prop_06 = 0  ' @0x4c8
        local_005c.prop_0b = ""  ' @0x4d6
        global_0060 = 0  ' @0x4ec
    End If
End Sub

Sub Text1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Val(local_002a.prop_0b) > 99)) Then  ' @0x500
        local_002a.prop_0b = "99"
    End If
    If (((Val(local_002a.prop_0b) > single_const#) And (Val(local_002a.prop_0b) < 100))) Then  ' @0x532
        local_0050.prop_0e = Val(local_002a.prop_0b)
    End If
End Sub

Sub Text2_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Val(local_005c.prop_0b) > 99)) Then  ' @0x580
        local_005c.prop_0b = "99"
    End If
    If (((Val(local_005c.prop_0b) > single_const#) And (Val(local_005c.prop_0b) < 100))) Then  ' @0x5b2
        local_0030.prop_0e = Val(local_005c.prop_0b)
    End If
End Sub

