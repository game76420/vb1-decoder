VERSION 2.00
Begin Form Displayform
   BackColor       =   &H00FF8080&
   Caption         =   "Detail"
   ClientHeight    =   4455
   ClientLeft      =   750
   ClientTop       =   1665
   ClientWidth     =   8175
   Height          =   4455
   Left            =   750
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1665
   Width           =   8175
   Begin Grid Thegrid
      FixedCols       =   0   ' [inferred VBX prop name]
      Height          =   4335
      Left            =   60
      TabIndex        =   0   ' [inferred VBX prop name]
      Top             =   60
      Width           =   8055
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Displayform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Displayform] [event-tail] ff23 00000000000000000000000089210000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Displayform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Displayform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Thegrid] [VBX class Grid: requires the original .VBX; class name inferred from stream]
' [Thegrid] [event-tail] ff0  (raw, not a design property)

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg15_0026 = ((global_001c.prop_03 - var_seg15_0020) / 2)  ' @0x2
    var_seg15_0032 = ((global_001c.prop_02 - var_seg15_002c) / 2)  ' @0x1e
    var_seg15_0038.prop_1f = 1440  ' @0x3a
    var_seg15_0038.prop_1f = (var_seg15_0038.prop_06 - 1800)  ' @0x50
    var_seg15_0038.prop_1b = (0)  ' @0x70
    var_seg15_0038.prop_1c = (0)  ' @0x7e
    var_seg15_0038 = "Field"  ' @0x8c
    var_seg15_0038.prop_1c = 1  ' @0xa2
    var_seg15_0038 = "Data"  ' @0xb0
End Sub

