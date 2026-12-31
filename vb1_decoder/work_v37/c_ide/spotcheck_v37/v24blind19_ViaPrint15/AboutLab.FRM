VERSION 2.00
Begin Form AboutLabel
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   1
   Caption         =   "Welcome To ViaPrint  Version 1.5"
   ClientHeight    =   6825
   ClientLeft      =   1110
   ClientTop       =   1275
   ClientWidth     =   7845
   ControlBox      =   0   'False
   Height          =   6825
   Icon            =   AboutLab.FRX:0000
   Left            =   1110
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1275
   Width           =   7845
   Begin PictureBox Picture2
      BackColor       =   &H00000000&
      Height          =   1035
      Left            =   540
      Picture         =   AboutLab.FRX:0302
      ScaleMode       =   1
      TabIndex        =   1
      TabStop         =   0   'False
      Top             =   5790
      Width           =   6705
      Begin CommandButton Command1
         Caption         =   "Okay"
         Default         =   -1   'True
         Height          =   345
         Left            =   5280
         TabIndex        =   3
         Top             =   600
         Width           =   1185
      End
   End
   Begin PictureBox Picture1
      AutoSize        =   -1   'True
      BackColor       =   &H00E0FFFF&
      BorderStyle     =   0
      Height          =   4515
      Left            =   660
      Picture         =   AboutLab.FRX:7ABC
      ScaleMode       =   1
      TabIndex        =   0
      TabStop         =   0   'False
      Top             =   30
      Width           =   6480
      Begin Label Label2
         Alignment       =   2
         BackStyle       =   0
         Caption         =   "Note: This ShareWare version of ViaPrint prints a 'watermark' on the first label of every page."
         FontBold        =   0
         FontItalic      =   0
         FontName        =   "MS Sans Serif"
         FontSize        =   8.25
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   675
         Left            =   3420
         TabIndex        =   4
         Top             =   3540
         Width           =   2775
      End
   End
   Begin Label Label1
      Alignment       =   2
      BackColor       =   &H00FFFFFF&
      Caption         =   "Label1"
      ForeColor       =   &H00000000&
      Height          =   1185
      Left            =   630
      TabIndex        =   2
      Top             =   4530
      Width           =   6465
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [AboutLabel] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [AboutLabel] [event-tail] ff23 00000000000000000000000049150000000000001115000000000000000000000000000000000000000000000000 (raw, not a design property)
' [AboutLabel] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Picture2] [event-tail] ff0  (raw, not a design property)
' [Picture2] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff11 d9140000000000000000000000000000000000000000 (raw, not a design property)
' [Picture1] [event-tail] ff0  (raw, not a design property)
' [Picture1] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.prop_08 = 11  ' @0x2
    Me.method_4()  ' @0x12
    var_seg7_0020.prop_09 = (0)  ' @0x26
    If ((global_0024 = 1)) Then  ' @0x34
        local_0026 = Timer()  ' @0x42
        local_0028 = (Timer() + 2#)  ' @0x4a
        Loop While ((Timer() < local_0028)) ' kind48 head @0x58  ' @0x5a；Loop While 尾條件 kind48 真跳回頭
        global_002c.method_15()  ' @0x6a；method_15 推定 Show（Tier B 名稱）
        global_0030.method_vt30()  ' @0x8c；vtable offset 0x30 method，名稱未定
    End If
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0032 <> 21953)) Then  ' @0xaa
        global_001c.prop_08 = (0)  ' @0xba
    Else
        global_002c.method_15()  ' @0xce；method_15 推定 Show（Tier B 名稱）
        global_0030.method_vt30()  ' @0xf0；vtable offset 0x30 method，名稱未定
    End If
    global_0034 = 0  ' @0xfc
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0024 = 0)) Then  ' @0x10c
        global_0024 = 1
    End If
    global_001c.prop_08 = 11  ' @0x120
    Me.method_4()  ' @0x130
    global_0036 = (Chr$(13) & Chr$(10))  ' @0x144
    global_0032 = 20000  ' @0x156
    If ((global_0032 = 21953)) Then  ' @0x160
        var_seg7_003a.prop_00 = ""  ' @0x170
        var_seg7_0040.prop_00 = ""  ' @0x186
        var_seg7_0046.prop_03 = LoadPicture("")  ' @0x19c
    End If
    If ((global_0032 = 21953)) Then  ' @0x1c0
        global_0030.prop_08 = (global_0030.prop_08 - (global_0030.prop_08 / 4))  ' @0x1d0
        var_seg7_004c.prop_06 = (var_seg7_004c.prop_06 + 300)  ' @0x1f4
        var_seg7_003a.prop_0a = (0)  ' @0x20e
        global_0030.prop_00 = "Welcome to ViaPrint ULTRA - v1.5"  ' @0x21c
    End If
    global_0030.prop_05 = ((global_001c.prop_02 - global_0030.prop_07) / 2)  ' @0x256
    global_0030.prop_06 = ((global_001c.prop_03 - global_0030.prop_08) / 2)  ' @0x27a
    If ((global_0032 <> 21953)) Then  ' @0x29e
        var_seg7_003a.prop_00 = ("ViaPrint Is ShareWare" & var_seg7_0036)  ' @0x2ae
        var_seg7_003a.prop_00 = ((var_seg7_003a.prop_00 + var_seg7_0036) + "Thanks for trying ViaPrint!  You may freely use this EVALUATION COPY for a period ")  ' @0x2de
        var_seg7_003a.prop_00 = ((var_seg7_003a.prop_00 + "of thirty (30) days.  If you find it useful, you must register the program with the author.  The registration fee for ViaPrint is $29.50.") + var_seg7_0036)  ' @0x358
        var_seg7_003a.prop_00 = (var_seg7_003a.prop_00 + "(For European Orders, Pounds: 19.95).")  ' @0x408
    End If
End Sub

