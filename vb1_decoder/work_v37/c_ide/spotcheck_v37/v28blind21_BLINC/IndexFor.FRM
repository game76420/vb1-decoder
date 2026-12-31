VERSION 2.00
Begin Form IndexForm
   BorderStyle     =   3
   Caption         =   "Index"
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "System"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   1020
   Left            =   1935
   LinkMode        =   1
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2955
   Width           =   5820
   Begin CommandButton BTN_Cancel
      Cancel          =   -1   'True
      Caption         =   "Cancel"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "System"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   360
      Left            =   3840
      TabIndex        =   3
      Top             =   600
      Width           =   1005
   End
   Begin CommandButton BTN_OK
      Caption         =   "OK"
      Default         =   -1   'True
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "System"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   360
      Left            =   1680
      TabIndex        =   2
      Top             =   600
      Width           =   1005
   End
   Begin TextBox TXT_NewHeader
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "System"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   360
      Left            =   1320
      TabIndex        =   1
      Top             =   80
      Width           =   4440
   End
   Begin Label LAB_Index
      Caption         =   "Index Line:"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "System"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   260
      Left            =   75
      TabIndex        =   0
      Top             =   120
      Width           =   1140
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [IndexForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [IndexForm] [event-tail] ff23 00000000000000000000000000000000393200000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [IndexForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [BTN_Cancel] [event-tail] ff8 c9310000000000000000000000000000 (raw, not a design property)
' [BTN_OK] [event-tail] ff8 01320000000000000000000000000000 (raw, not a design property)
' [TXT_NewHeader] [event-tail] ff12 000000000000000000007132000000000000000000000000 (raw, not a design property)
' [LAB_Index] [event-tail] ff0  (raw, not a design property)

Sub BTN_Cancel_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001c.method_19()  ' @0x2
    global_0022.method_16()  ' @0x20；method_16 推定 Hide（Tier B 名稱）
    local_001c.prop_0b = ""  ' @0x3e
    global_0024 = -1  ' @0x54
End Sub

Sub BTN_OK_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001c.method_19()  ' @0x64
    global_0022.method_16()  ' @0x82；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub Form_Unload(Cancel As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0026 = -1  ' @0xa8
    global_0022.method_16()  ' @0xb0；method_16 推定 Hide（Tier B 名稱）
    global_0024 = -1  ' @0xce
End Sub

Sub TXT_NewHeader_KeyPress(KeyAscii As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 5）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0028 = local_002a)) Then  ' @0xde
    End If
End Sub

