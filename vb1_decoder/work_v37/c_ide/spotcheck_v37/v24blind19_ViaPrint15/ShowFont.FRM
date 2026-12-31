VERSION 2.00
Begin Form ShowFont
   BackColor       =   &H00E0FFFF&
   BorderStyle     =   3
   Caption         =   "ViaPrint Font Viewer -- Select Character"
   ClientHeight    =   6750
   ClientLeft      =   75
   ClientTop       =   1470
   ClientWidth     =   9375
   FontBold        =   0
   FontItalic      =   0
   FontName        =   "TimesNewRomanPS"
   FontSize        =   13.5
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   6750
   KeyPreview      =   -1   'True
   Left            =   75
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1470
   Width           =   9375
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00000080&
      Height          =   705
      Left            =   -30
      TabIndex        =   1
      Top             =   -30
      Width           =   9405
      Begin TextBox CharacterString
         BackColor       =   &H00FFFFFF&
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   13.5
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   495
         Left            =   1890
         TabIndex        =   4
         Top             =   150
         Width           =   7395
      End
      Begin CommandButton ComClear
         Caption         =   "C&lear"
         Height          =   405
         Left            =   990
         TabIndex        =   3
         Top             =   180
         Width           =   765
      End
      Begin CommandButton ComClose
         Caption         =   "&Close"
         Height          =   405
         Left            =   150
         TabIndex        =   2
         Top             =   180
         Width           =   765
      End
   End
   Begin Label Alpha
      Alignment       =   2
      BackColor       =   &H00FFFFFF&
      BorderStyle     =   1
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00000000&
      Height          =   225
      Index           =   0
      Left            =   180
      TabIndex        =   0
      Top             =   690
      Visible         =   0   'False
      Width           =   225
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ShowFont] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ShowFont] [event-tail] ff23 0000000000000000000000002944000061440000f143000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ShowFont] [no-picture] Icon sentinel len=-1 (not set at design time)
' [ShowFont] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [CharacterString] [event-tail] ff17 11430000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ComClear] [event-tail] ff11 81430000000000000000000000000000000000000000 (raw, not a design property)
' [ComClose] [event-tail] ff11 b9430000000000000000000000000000000000000000 (raw, not a design property)
' [Alpha] [event-tail] ff12 0000d9420000000000000000000000000000000000000000 (raw, not a design property)

Sub Alpha_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Label（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_001e.prop_08 = 11  ' @0x2
    global_0020 = (var_seg16_0020 & Chr$(local_001a))  ' @0x12
    var_seg16_0024.prop_0b = var_seg16_0020  ' @0x24
    global_001e.prop_08 = (0)  ' @0x34
End Sub

Sub CharacterString_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020 = var_seg16_0024.prop_0b  ' @0x4a
End Sub

Sub ShowFont_Proc2()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    If (global_0028) Then  ' @0x62
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        global_001e.prop_08 = 11  ' @0x70
        global_002c.prop_20 = (-1)  ' @0x80
        global_002c.method_vt28()  ' @0x90
        global_002c.method_4()  ' @0x9a
        For local_002e = 33 To 255  ' @0xb8
            local_0030 = (local_0030 + 1)  ' @0xcc
            If (((local_0030 Mod 27) = 0)) Then  ' @0xda
                local_0030 = 1
                local_0032 = (local_0032 + 1)  ' @0xf6
            End If
            global_002c.prop_13 = var_seg16_0036(local_002e).prop_05  ' @0x104
            global_002c.prop_14 = (var_seg16_0036(local_002e).prop_06 + 260)  ' @0x11e
            global_002c.Print Chr$(local_002e)  ' @0x140
        Next local_002e  ' @0x152
        global_002c.prop_20 = (0)  ' @0x15e
        global_001e.prop_08 = (0)  ' @0x16c
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub ComClear_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg16_0024.prop_0b = ""  ' @0x182
    global_0020 = ""  ' @0x198
End Sub

Sub ComClose_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_002c.method_vt30()  ' @0x1b0；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001e.prop_08 = (0)  ' @0x1c0
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020 = ""  ' @0x1d6
    global_002c.prop_05 = ((global_001e.prop_02 - global_002c.prop_07) / 2)  ' @0x1e6
    global_002c.prop_06 = ((global_001e.prop_03 - global_002c.prop_08) / 2)  ' @0x20a
    global_002c.prop_0c = global_003c.prop_1e.prop_15(global_003c.prop_1e.prop_14)  ' @0x22e
    var_seg16_0024.prop_0c = global_002c.prop_0c  ' @0x252
    global_002c.prop_20 = (-1)  ' @0x264
    For local_003e = 33 To 255  ' @0x274
        var_seg16_0036(local_003e).method_vt2c()  ' @0x288
        var_seg16_0036(local_003e).prop_00 = Chr$(local_003e)  ' @0x298
        local_0040 = (local_0040 + 1)  ' @0x2b2
        If (((local_0040 Mod 27) = 0)) Then  ' @0x2c0
            local_0040 = 1
            local_0042 = (local_0042 + 1)  ' @0x2dc
        End If
        var_seg16_0036(local_003e).prop_05 = (var_seg16_0036((0)).prop_05 + ((local_0040 - 1) * 350))  ' @0x2ea
        var_seg16_0036(local_003e).prop_06 = (var_seg16_0036((0)).prop_06 + (local_0042 * 670))  ' @0x320
        global_002c.prop_13 = var_seg16_0036(local_003e).prop_05  ' @0x34e
        global_002c.prop_14 = (var_seg16_0036(local_003e).prop_06 + 260)  ' @0x368
        global_002c.Print Chr$(local_003e)  ' @0x38a
        var_seg16_0036(local_003e).prop_0a = (-1)  ' @0x39c
    Next local_003e  ' @0x3b4
    global_002c.prop_20 = (0)  ' @0x3c0
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    global_001e.prop_08 = 11  ' @0x3d6
End Sub

