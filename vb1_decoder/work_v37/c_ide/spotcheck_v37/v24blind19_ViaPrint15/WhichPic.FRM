VERSION 2.00
Begin Form WhichPicture
   BorderStyle     =   0
   ClientHeight    =   1545
   ClientLeft      =   3000
   ClientTop       =   1500
   ClientWidth     =   2625
   ControlBox      =   0   'False
   Height          =   1545
   Left            =   3000
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1500
   Width           =   2625
   Begin CommandButton Command3
      Caption         =   "&Cancel"
      Height          =   525
      Left            =   0
      TabIndex        =   2
      Top             =   1020
      Width           =   2625
   End
   Begin CommandButton Command2
      Caption         =   "Windows &Bitmap (.BMP)"
      Height          =   525
      Left            =   0
      TabIndex        =   1
      Top             =   510
      Width           =   2625
   End
   Begin CommandButton Command1
      Caption         =   "Windows &Metafile (.WMF)"
      Height          =   525
      Left            =   0
      TabIndex        =   0
      Top             =   0
      Width           =   2625
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [WhichPicture] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [WhichPicture] [event-tail] ff23 000000000000000000000000f1470000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [WhichPicture] [no-picture] Icon sentinel len=-1 (not set at design time)
' [WhichPicture] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command3] [event-tail] ff11 b9470000000000000000000000000000000000000000 (raw, not a design property)
' [Command2] [event-tail] ff11 81470000000000000000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff11 49470000000000000000000000000000000000000000 (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_001a = 0)) Then  ' @0x2
        global_001c = ".WMF"  ' @0x10
    Else
        global_001c = ".TXT"  ' @0x2a
    End If
    global_0020.method_vt30()  ' @0x42；vtable offset 0x30 method，名稱未定
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_001a = 0)) Then  ' @0x52
        global_001c = ".BMP"  ' @0x60
    Else
        global_001c = ".DBF"  ' @0x7a
    End If
    global_0020.method_vt30()  ' @0x92；vtable offset 0x30 method，名稱未定
End Sub

Sub Command3_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c = ""  ' @0xa2
    global_0020.method_vt30()  ' @0xb2；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0020.prop_05 = ((global_0024.prop_02 - global_0020.prop_07) / 2)  ' @0xc2
    global_0020.prop_06 = ((global_0024.prop_03 - global_0020.prop_08) / 2)  ' @0xe6
    If ((global_001a = 0)) = False Then GoTo @0x178  ' 保留標籤：target_mid_stmt；@0x10c
    var_seg18_0028.prop_00 = "Windows &Metafile (.WMF)"  ' @0x11a
    var_seg18_002e.prop_00 = "Windows &BitMap (.BMP)"  ' @0x148
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x174
    If ((global_001a = 1)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    var_seg18_0028.prop_00 = "&Comma Delimited Asciii"  ' @0x186
    var_seg18_002e.prop_00 = "&DBase IV Format"  ' @0x1b2
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

