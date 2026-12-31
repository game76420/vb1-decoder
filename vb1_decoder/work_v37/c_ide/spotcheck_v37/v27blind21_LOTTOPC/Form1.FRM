VERSION 2.00
Begin Form Form1
   BackColor       =   &H00000000&
   BorderStyle     =   1
   ControlBox      =   0   'False
   FillColor       =   &H00008000&
   ForeColor       =   &H00000000&
   Height          =   3240
   KeyPreview      =   -1   'True
   Left            =   4515
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   4965
   Width           =   4785
   Begin Timer Timer1
      Interval        =   54
      Left            =   0
      Top             =   0
   End
   Begin PictureBox Picture2
      BackColor       =   &H00FFFFFF&
      ForeColor       =   &H00FFFFFF&
      Height          =   210
      Left            =   4770
      ScaleMode       =   1
      TabIndex        =   0
      Top             =   3030
      Width           =   15015
   End
   Begin Image Image1
      Enabled         =   0   'False
      Height          =   3000
      Left            =   0
      Picture         =   Form1.FRX:0000
      Stretch         =   -1   'True
      Top             =   0
      Width           =   4800
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form1] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form1] [event-tail] ff23 0000000000000000000000007903b103000000000000000009030000000000004103000000000000000000000000 (raw, not a design property)
' [Form1] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Form1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Timer1] [event-tail] ff1 2104 (raw, not a design property)
' [Picture2] [event-tail] ff0  (raw, not a design property)
' [Picture2] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Image1] [event-tail] ff0  (raw, not a design property)

Sub Form_Click()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0028.prop_09 = -1  ' @0x2
    global_0028.prop_2e = -1  ' @0x10
    global_0028.prop_04 = -1  ' @0x1e
    global_002c.method_vt30()  ' @0x30；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_KeyPress(KeyAscii As Integer)  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If (((local_002e = 13) Or (local_002e = 32))) Then  ' @0x40
        global_0028.prop_09 = -1  ' @0x5c
        global_0028.prop_2e = -1  ' @0x6a
        global_0028.prop_04 = -1  ' @0x78
        global_002c.method_vt30()  ' @0x8a；vtable offset 0x30 method，名稱未定
    End If
    local_002e = 0  ' @0x96
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0032.method_vt30()  ' @0xa6；vtable offset 0x30 method，名稱未定
    global_0036.method_vt30()  ' @0xae；vtable offset 0x30 method，名稱未定
    global_003a.method_vt30()  ' @0xb6；vtable offset 0x30 method，名稱未定
    global_0028.method_vt2c()  ' @0xbe
    local_003e.prop_05 = (global_002c.prop_07 * 1)  ' @0xc6
    local_003e.prop_06 = (global_002c.prop_08 * 0.92#)  ' @0xe0
    var_seg5_001a = "Lotto PC for Windows (c) 1993 Conan L. Brown, Graphics by Shawn J. Brown     See program offer under File Menu."  ' @0x102
    local_0044.prop_14 = 1  ' @0x180
    local_0044.prop_15 = 1  ' @0x18e
    local_0044.prop_01 = QBColor(0)  ' @0x19c
    local_0044.prop_04 = QBColor(10)  ' @0x1ac
    local_0044.prop_0d = 6  ' @0x1bc
    local_0044.Print var_seg5_001a  ' @0x1ca
    If ((local_0048 = 0)) Then  ' @0x1da
        frame_words.method_21(((global_004e.prop_02 - global_002c.prop_07) / 2), ((global_004e.prop_03 - global_002c.prop_08) / 2))  ' @0x1ea；method_21 推定 Move（Tier B 名稱）
    End If
    var_seg5_001e = 0  ' @0x242
End Sub

Sub Form_Resize()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (((global_002c.prop_07 > 4890) Or (global_002c.prop_08 > 3350))) Then  ' @0x252
        global_002c.prop_07 = 4890
        global_002c.prop_08 = 3350  ' @0x288
    End If
End Sub

Sub Form1_Proc4()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0044.method_vt28()  ' @0x2a0
    If ((global_001e = 0)) Then  ' @0x2aa
        var_seg5_001e = 1  ' @0x2b8
        var_seg5_001a = "Registered owners will receive the latest version with advanced Analysis Functions, Number Wheeling & more."  ' @0x2c0
    Else
        var_seg5_001e = 0  ' @0x340
        var_seg5_001a = "Lotto PC for Windows (c) 1993 Conan L. Brown, Graphics by Shawn J. Brown     See program offer under file menu."  ' @0x348
    End If
    local_0044.prop_14 = 1  ' @0x3ca
    local_0044.prop_15 = 1  ' @0x3d8
    local_0044.Print var_seg5_001a  ' @0x3e6
End Sub

Sub Timer1_Timer()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Timer（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0044.prop_05 < (-9800))) Then  ' @0x3fe
        local_0044.prop_05 = 4800
        Call Form1_Proc4()  ' @0x424
    End If
    local_0044.prop_05 = (local_0044.prop_05 - 35)  ' @0x42c
End Sub

