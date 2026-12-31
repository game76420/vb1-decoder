VERSION 2.00
Begin Form Form1
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   0
   ClientHeight    =   0
   ClientLeft      =   7920
   ClientTop       =   6600
   ClientWidth     =   810
   ControlBox      =   0   'False
   Height          =   0
   Left            =   7920
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   5
   Top             =   6600
   Visible         =   0   'False
   Width           =   810
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Form1] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Form1] [event-tail] ff23 000000000000000000000000293e000000000000f13d000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Form1] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Form1] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.method_vt30()  ' @0x2；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001c.prop_05 = 20000  ' @0x12
End Sub

