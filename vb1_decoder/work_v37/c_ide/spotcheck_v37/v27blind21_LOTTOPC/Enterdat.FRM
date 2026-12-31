VERSION 2.00
Begin Form Enterdata
   BackColor       =   &H00808080&
   BorderStyle     =   3
   Caption         =   "Lottery Drawing Data Entry"
   ControlBox      =   0   'False
   Enabled         =   0   'False
   ForeColor       =   &H00000000&
   Height          =   2775
   KeyPreview      =   -1   'True
   Left            =   4725
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   5040
   Visible         =   0   'False
   Width           =   6135
   Begin TextBox resulttext
      Alignment       =   2
      BackColor       =   &H00808080&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   360
      Left            =   2730
      MaxLength       =   2
      TabIndex        =   1
      Top             =   1290
      Width           =   585
   End
   Begin CommandButton Addbutton
      Caption         =   "Add"
      Height          =   435
      Left            =   3450
      TabIndex        =   2
      Top             =   1230
      Width           =   945
   End
   Begin CommandButton Savebutton
      Caption         =   "Save"
      Height          =   435
      Left            =   4860
      TabIndex        =   4
      Top             =   1560
      Width           =   1125
   End
   Begin CommandButton Infobutton
      Caption         =   "Info"
      Height          =   435
      Left            =   4860
      TabIndex        =   3
      Top             =   900
      Width           =   1125
   End
   Begin CommandButton Donebutton
      Caption         =   "Done"
      Height          =   435
      Left            =   4860
      TabIndex        =   5
      Top             =   2190
      Width           =   1125
   End
   Begin Label Label4
      BackColor       =   &H00808080&
      Caption         =   "Enter Drawing Result :"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   270
      TabIndex        =   9
      Top             =   1350
      Width           =   2445
   End
   Begin Line Line1
      BorderColor     =   &H00000000&
      BorderWidth     =   2
      X1              =   0
      X2              =   6120
      Y1              =   630
      Y2              =   630
   End
   Begin Label Rangelabel
      BackColor       =   &H00808080&
      Caption         =   "Range 1 - XX"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   3660
      TabIndex        =   8
      Top             =   150
      Width           =   1605
   End
   Begin Label ChangeLabel
      Alignment       =   2
      BackColor       =   &H00808080&
      Caption         =   "0"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   2520
      TabIndex        =   7
      Top             =   2310
      Width           =   495
   End
   Begin Label Changeslabel
      BackColor       =   &H00808080&
      Caption         =   "# of Entries made :"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   420
      TabIndex        =   6
      Top             =   2310
      Width           =   2115
   End
   Begin Label Label1
      BackColor       =   &H00808080&
      Caption         =   "Label1"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00C00000&
      Height          =   315
      Left            =   990
      TabIndex        =   0
      Top             =   150
      Width           =   2175
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Enterdata] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Enterdata] [event-tail] ff23 000000000000000000000000c91d000000000000000000000000000000000000911d000000000000000000000000 (raw, not a design property)
' [Enterdata] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Enterdata] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [resulttext] [event-tail] ff0  (raw, not a design property)
' [Addbutton] [event-tail] ff8 211d0000000000000000000000000000 (raw, not a design property)
' [Savebutton] [event-tail] ff8 391e0000000000000000000000000000 (raw, not a design property)
' [Infobutton] [event-tail] ff8 011e0000000000000000000000000000 (raw, not a design property)
' [Donebutton] [event-tail] ff8 591d0000000000000000000000000000 (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Line1] [event-tail] ff0  (raw, not a design property)
' [Line1] [duplicate-suppressed] X1 = 0   ' [inferred: line endpoints] (same property already emitted)
' [Rangelabel] [event-tail] ff0  (raw, not a design property)
' [ChangeLabel] [event-tail] ff0  (raw, not a design property)
' [Changeslabel] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Addbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0020 = Val(local_001c.prop_0b)  ' @0x2
    If ((global_0024 > 9)) Then  ' @0x16
        local_0026 = 1
    End If
    If (((local_0020 >= local_0026) And (local_0020 <= global_0024))) Then  ' @0x2c
        var_seg14_002a(local_0020) = (var_seg14_002a(local_0020) + 1)  ' @0x4a
        local_0032.prop_00 = (Val(local_0032.prop_00) + 1#)  ' @0x68
        local_001c.prop_0b = ""  ' @0x88
        local_001c.method_19()  ' @0x9e
        global_0036 = 1  ' @0xbc
    End If
End Sub

Sub Donebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_003a.prop_09 = -1  ' @0xd0
    global_003e.prop_2e = 0  ' @0xde
    global_003e.prop_09 = 0  ' @0xec
    global_003e.method_vt30()  ' @0xfa；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_KeyPress(KeyAscii As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0040 = 8)) Then  ' @0x10a
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        If ((local_0040 = 13)) Then  ' @0x11c
            local_0040 = 0  ' @0x12c
            Call Addbutton_Click()  ' @0x134
        End If
        If (((local_0040 < 48) Or (local_0040 > 57))) Then  ' @0x140
            local_0040 = 0
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0042 = 0)) Then  ' @0x16a
        frame_words.method_21(((global_0048.prop_02 - global_003e.prop_07) / 2), ((global_0048.prop_03 - global_003e.prop_08) / 2))  ' @0x17a；method_21 推定 Move（Tier B 名稱）
    End If
    local_004e.prop_00 = ("File -  " & UCase$(global_004a))  ' @0x1d2
    If ((global_0024 > 9)) Then  ' @0x1f8
        local_0054.prop_00 = ("Range 1 - " & global_0024)  ' @0x206
    Else
        local_0054.prop_00 = "Range 0 - 9"  ' @0x236
    End If
    local_0032.prop_00 = "0"  ' @0x25a
End Sub

Sub Infobutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0058 = (Chr$(10) & Chr$(13))  ' @0x278
    local_005a = ("Enter Lottery results one number at a time.  Each" & global_0058)  ' @0x28a
    local_005a = ((local_005a + "time a number is added its frequency value will be") + global_0058)  ' @0x2d2
    local_005a = ((local_005a + "increased by one.  View the Hot/Due list to see which") + global_0058)  ' @0x324
    local_005a = (local_005a + "numbers are hitting most and least often.")  ' @0x378
    MsgBox local_005a, 0, "Data Entry Information"  ' @0x3b8
End Sub

Sub Savebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0060.method_vt2c()  ' @0x3ec
    global_0060.prop_2f = "edit"  ' @0x3f4
    global_0060.prop_09 = -1  ' @0x40e
    global_0060.prop_2e = -1  ' @0x41c
    global_003e.prop_09 = 0  ' @0x42a
End Sub

