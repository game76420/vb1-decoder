VERSION 2.00
Begin Form PrintTable
   BackColor       =   &H00808080&
   BorderStyle     =   3
   Caption         =   "Lotto PC Selections"
   ControlBox      =   0   'False
   Enabled         =   0   'False
   Height          =   5685
   Left            =   2475
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2865
   Visible         =   0   'False
   Width           =   8730
   Begin CommandButton RemoveButton
      Caption         =   "Remove Line"
      Height          =   525
      Left            =   540
      TabIndex        =   2
      Top             =   4950
      Width           =   1545
   End
   Begin CommandButton ClearButton
      Caption         =   "Clear List"
      Height          =   525
      Left            =   2610
      TabIndex        =   3
      Top             =   4950
      Width           =   1575
   End
   Begin Frame Frame1
      BackColor       =   &H00808080&
      Caption         =   "Optional Comment Line"
      ForeColor       =   &H00000000&
      Height          =   735
      Left            =   450
      TabIndex        =   6
      Top             =   60
      Width           =   7875
      Begin TextBox Text1
         BackColor       =   &H00808080&
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   12
         FontStrikethru  =   0
         FontUnderline   =   0
         ForeColor       =   &H00C00000&
         Height          =   420
         Left            =   180
         MaxLength       =   57
         TabIndex        =   0
         Top             =   270
         Width           =   7575
      End
   End
   Begin CommandButton Exitbutton
      Caption         =   "Done"
      Height          =   525
      Left            =   6690
      TabIndex        =   5
      Top             =   4950
      Width           =   1575
   End
   Begin CommandButton printbutton
      Caption         =   "&Print"
      Height          =   525
      Left            =   4680
      TabIndex        =   4
      Top             =   4950
      Width           =   1575
   End
   Begin ListBox PrintList
      BackColor       =   &H00FFFFFF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   3390
      Left            =   240
      TabIndex        =   1
      Top             =   885
      Width           =   8265
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PrintTable] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PrintTable] [event-tail] ff23 000000000000000000000000e9140000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [PrintTable] [no-picture] Icon sentinel len=-1 (not set at design time)
' [PrintTable] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [RemoveButton] [event-tail] ff8 59150000000000000000000000000000 (raw, not a design property)
' [ClearButton] [event-tail] ff8 79140000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Text1] [event-tail] ff0  (raw, not a design property)
' [Exitbutton] [event-tail] ff8 b1140000000000000000000000000000 (raw, not a design property)
' [printbutton] [event-tail] ff8 21150000000000000000000000000000 (raw, not a design property)
' [PrintList] [event-tail] ff0  (raw, not a design property)

Sub PrintTable_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
End Sub

Sub ClearButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001c.method_12()  ' @0xa；method_12 推定 Clear（Tier B 名稱）
    global_0022.prop_13 = "0"  ' @0x28
End Sub

Sub Exitbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0022.prop_09 = -1  ' @0x4a
    global_0022.prop_04 = -1  ' @0x58
    global_0026.prop_09 = 0  ' @0x6a
    global_0026.prop_2e = 0  ' @0x78
    ctl_12(5).prop_0f = 0  ' @0x86
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0028 = 0)) Then  ' @0xa6
        frame_words.method_21(((global_002e.prop_02 - global_0026.prop_07) / 2), ((global_002e.prop_03 - global_0026.prop_08) / 2))  ' @0xb6；method_21 推定 Move（Tier B 名稱）
    End If
End Sub

Sub printbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_001c.prop_12 = 0)) Then  ' @0x116
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        global_0032 = "Ready to send Selection List to Printer"  ' @0x12e
        global_0034 = "Lotto PC"  ' @0x164
        local_0030 = 1  ' @0x17c
        local_0036 = MsgBox(global_0032, local_0030, global_0034)  ' @0x184
        If ((local_0036 = 2)) Then  ' @0x19c
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            global_003c.prop_05 = "courier"  ' @0x1b0
            global_003c.prop_06 = 18.75#  ' @0x1cc
            global_003c.Print "  "  ' @0x1e2
            global_003c.Print " "  ' @0x1fa
            global_003c.Print ("      Lotto PC Selections (unregistered) " & Date$())  ' @0x210
            global_003c.Print " "  ' @0x252
            global_003c.Print " _________________________________________________________"  ' @0x268
            global_003c.Print " "  ' @0x2b8
            If ((local_0040.prop_0b = "")) Then  ' @0x2ce
                GoTo Label_0302  ' 空 Then 本體（原 GoTo join）
            Else
                global_003c.Print local_0040.prop_0b  ' @0x2ee
            End If
            Label_0302:  ' 保留標籤（結構化證據不足）
            global_003c.Print " "  ' @0x302
            For local_0044 = 0 To local_001c.prop_12  ' @0x320
                If ((((local_0044 = 39) Or (local_0044 = 78)) Or (local_0044 = 117))) Then  ' @0x338
                    global_003c.Print " "  ' @0x382
                    global_003c.Print " "  ' @0x398
                End If
                global_003c.Print ("   " + local_001c.prop_14(local_0044))  ' @0x3ae
            Next local_0044  ' @0x3d8
            global_003c.method_17()  ' @0x3e4；method_17 推定 PrintForm（Tier B 名稱）
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub RemoveButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0048 = local_001c.prop_13  ' @0x40a
    If ((local_0048 = (-1))) Then  ' @0x418
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_001c.method_3(local_0048)  ' @0x42e；method_3 推定 RemoveItem（Tier B 名稱）
        global_0022.prop_13 = Val((global_0022.prop_13.prop_00 - 1))  ' @0x454
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

