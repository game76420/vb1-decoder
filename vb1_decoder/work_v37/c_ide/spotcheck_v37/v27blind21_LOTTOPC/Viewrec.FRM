VERSION 2.00
Begin Form Viewrec
   BackColor       =   &H00808080&
   BorderStyle     =   3
   Caption         =   "View / Modify Record"
   ControlBox      =   0   'False
   Height          =   4590
   Left            =   6225
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3615
   Width           =   5595
   Begin CommandButton Infobutton
      Caption         =   "Info"
      Height          =   405
      Left            =   4650
      TabIndex        =   10
      Top             =   120
      Width           =   705
   End
   Begin CommandButton Savebutton
      Caption         =   "Save"
      Height          =   525
      Left            =   4140
      TabIndex        =   4
      Top             =   2910
      Width           =   1125
   End
   Begin CommandButton Nextbutton
      Caption         =   " >"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   435
      Left            =   4710
      TabIndex        =   2
      Top             =   1980
      Width           =   765
   End
   Begin CommandButton Backbutton
      Caption         =   "<"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   435
      Left            =   3840
      TabIndex        =   3
      Top             =   1980
      Width           =   765
   End
   Begin Frame Frame1
      BackColor       =   &H00808080&
      Caption         =   "Number --- Freq "
      ForeColor       =   &H00000000&
      Height          =   735
      Left            =   3810
      TabIndex        =   8
      Top             =   1110
      Width           =   1695
      Begin TextBox Freqtext
         Alignment       =   2
         BackColor       =   &H00808080&
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "Courier"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00000000&
         Height          =   285
         Left            =   930
         TabIndex        =   0
         Text            =   "0"
         Top             =   270
         Width           =   675
      End
      Begin Label Numberlabel
         Alignment       =   2
         BackColor       =   &H00808080&
         Caption         =   "1"
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   9
         Top             =   300
         Width           =   615
      End
   End
   Begin ListBox List1
      BackColor       =   &H00808080&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   3345
      Left            =   330
      TabIndex        =   1
      Top             =   1080
      Width           =   3405
   End
   Begin CommandButton Donebutton
      Caption         =   "Done"
      Height          =   525
      Left            =   4140
      TabIndex        =   6
      Top             =   3780
      Width           =   1125
   End
   Begin Label Label2
      BackColor       =   &H00808080&
      BorderStyle     =   1
      Caption         =   " Number     Frequency"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   285
      Left            =   330
      TabIndex        =   7
      Top             =   780
      Width           =   3405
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
      Height          =   240
      Left            =   360
      TabIndex        =   5
      Top             =   270
      Width           =   3570
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Viewrec] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Viewrec] [event-tail] ff23 00000000000000000000000021190000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Viewrec] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Viewrec] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Infobutton] [event-tail] ff8 91190000000000000000000000000000 (raw, not a design property)
' [Savebutton] [event-tail] ff8 391a0000000000000000000000000000 (raw, not a design property)
' [Nextbutton] [event-tail] ff8 011a0000000000000000000000000000 (raw, not a design property)
' [Backbutton] [event-tail] ff8 b1180000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Freqtext] [event-tail] ff12 591900000000000000000000000000000000000000000000 (raw, not a design property)
' [Numberlabel] [event-tail] ff0  (raw, not a design property)
' [List1] [event-tail] ff12 c91900000000000000000000000000000000000000000000 (raw, not a design property)
' [Donebutton] [event-tail] ff8 e9180000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Backbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_001c.prop_13 > 0)) Then  ' @0x2
        local_001c.prop_13 = (local_001c.prop_13 - 1)
    End If
    local_0022.method_19()  ' @0x2c
    local_0022.prop_19 = 0  ' @0x4a
    local_0022.prop_1a = Len(local_0022.prop_0b)  ' @0x58
End Sub

Sub Donebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0028.prop_09 = -1  ' @0x78
    global_002c.prop_2e = 0  ' @0x86
    global_002c.prop_09 = 0  ' @0x94
    global_002c.method_vt30()  ' @0xa2；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_002e = 0)) Then  ' @0xb2
        frame_words.method_21(((global_0034.prop_02 - global_002c.prop_07) / 2), ((global_0034.prop_03 - global_002c.prop_08) / 2))  ' @0xc2；method_21 推定 Move（Tier B 名稱）
    End If
    local_003a.prop_00 = ("File -  " & UCase$(global_0036))  ' @0x11a
    If ((global_003e = 9)) Then  ' @0x140
        local_0040 = 0  ' @0x14e
    Else
        local_0040 = 1  ' @0x15e
    End If
    For local_0044 = local_0040 To global_003e  ' @0x16c
        If ((local_0044 < 10)) Then  ' @0x182
            global_0048 = "   "  ' @0x192
        Else
            global_0048 = "  "  ' @0x1aa
        End If
        global_0048 = (global_0048 & local_0044)  ' @0x1c0
        global_0048 = (global_0048 & Space$(10))  ' @0x1d2
        If ((var_seg12_004a(local_0044) < 10)) = False Then GoTo @0x216  ' 保留標籤：target_mid_stmt；@0x1e4
        global_0048 = (global_0048 & "  ")  ' @0x1fa
        GoTo Label_0248  ' 保留標籤：user_goto_or_exit_unknown；@0x212
        If ((var_seg12_004a(local_0044) < 100)) = False Then GoTo Label_0248  ' 保留標籤：unreachable_part
        global_0048 = (global_0048 & " ")  ' @0x22e
        Label_0248:  ' 保留標籤（結構化證據不足）
        local_001c.method_2((global_0048 & var_seg12_004a(local_0044)))  ' @0x248；method_2 推定 AddItem（Tier B 名稱）
    Next local_0044  ' @0x280
    local_001c.prop_13 = 0  ' @0x28c
    local_0022.prop_19 = 4  ' @0x29c
End Sub

Sub Freqtext_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_003e > 9)) Then  ' @0x2b2
        local_0050 = 1
    End If
    If ((local_001c.prop_13 = (-1))) Then  ' @0x2c8
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_0054 = local_001c.prop_13  ' @0x2e2
        local_0054 = (local_0054 + local_0050)  ' @0x2f2
        If ((local_0054 < 10)) Then  ' @0x302
            global_0058 = "   "  ' @0x312
        Else
            global_0058 = "  "  ' @0x32a
        End If
        global_0058 = (global_0058 & local_0054)  ' @0x340
        global_0058 = (global_0058 & Space$(10))  ' @0x352
        If ((Val(local_0022.prop_0b) < single_const#)) = False Then GoTo @0x398  ' 保留標籤：target_mid_stmt；@0x364
        global_0058 = (global_0058 & "  ")  ' @0x37c
        GoTo Label_03ce  ' 保留標籤：user_goto_or_exit_unknown；@0x394
        If ((Val(local_0022.prop_0b) < 100)) = False Then GoTo Label_03ce  ' 保留標籤：unreachable_part
        global_0058 = (global_0058 & " ")  ' @0x3b4
        Label_03ce:  ' 保留標籤（結構化證據不足）
        If (((Val(var_seg12_0022) = 0#) And (local_0022.prop_0b <> ""))) Then  ' @0x3ce
            local_0022.prop_0b = "0"
            local_0022.prop_19 = 1  ' @0x410
        End If
        local_001c.prop_14((local_0054 - local_0050)) = (global_0058 + local_0022.prop_0b)  ' @0x41e
        local_005a = var_seg12_004a(local_0054)  ' @0x444
        var_seg12_004a(local_0054) = Val(local_0022.prop_0b)  ' @0x458
        If ((local_005a <> var_seg12_004a(local_0054))) Then  ' @0x474
            global_005e = 1
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Infobutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0060 = (Chr$(10) & Chr$(13))  ' @0x49c
    local_0062 = ("This list shows the number of each lottery selection" & global_0060)  ' @0x4ae
    local_0062 = ((local_0062 + "and the number of times it has been picked.  The record") + global_0060)  ' @0x4fa
    local_0062 = ((local_0062 + "can be edited to reflect your games past history.  Enter") + global_0060)  ' @0x550
    local_0062 = ((local_0062 + "single drawing results using the 'Enter Data' option.") + global_0060)  ' @0x5a8
    local_0062 = ((local_0062 + "This information will be used as the basis for biased") + global_0060)  ' @0x5fc
    local_0062 = (local_0062 + "selections and the Hot/Due list.")  ' @0x650
    MsgBox local_0062, 0, "Modify Record Information"  ' @0x688
End Sub

Sub List1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0066 = local_001c.prop_13  ' @0x6be
    If ((local_0066 = (-1))) Then  ' @0x6cc
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        If ((global_003e > 9)) Then  ' @0x6e2
            local_0066 = (local_0066 + 1)
        End If
        local_006c.prop_00 = local_0066  ' @0x6fe
        local_0022.prop_0b = var_seg12_004a(local_0066)  ' @0x710
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Nextbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_003e > 9)) Then  ' @0x734
        local_0070 = 1
    End If
    If ((local_001c.prop_13 < (global_003e - local_0070))) Then  ' @0x74a
        local_001c.prop_13 = (local_001c.prop_13 + 1)
    End If
    local_0022.method_19()  ' @0x77c
    local_0022.prop_19 = 0  ' @0x79a
    local_0022.prop_1a = Len(local_0022.prop_0b)  ' @0x7a8
End Sub

Sub Savebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0076.method_vt2c()  ' @0x7c8
    global_0076.prop_2f = "view"  ' @0x7d0
    global_0076.prop_09 = -1  ' @0x7ea
    global_0076.prop_2e = -1  ' @0x7f8
    global_002c.prop_09 = 0  ' @0x806
End Sub

