VERSION 2.00
Begin Form Support
   BorderStyle     =   1
   Caption         =   "Technical Support"
   ClientHeight    =   4170
   ClientLeft      =   1905
   ClientTop       =   2535
   ClientWidth     =   8580
   Height          =   4170
   Left            =   1905
   LinkTopic       =   "Form1"
   MDIChild        =   -1   'True
   ScaleMode       =   1
   Top             =   2535
   Width           =   8580
   Begin Label Label1
      Caption         =   "Label1"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   3915
      Left            =   180
      TabIndex        =   0
      Top             =   150
      Width           =   8235
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Support] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Support] [event-tail] ff23 000000000000000000000000f14c0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Support] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Support] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg19_0026 = ((global_001c.prop_03 - var_seg19_0020) / 2)  ' @0x2
    var_seg19_0032 = ((global_001c.prop_02 - var_seg19_002c) / 2)  ' @0x1e
    local_0036 = "For technical support....."  ' @0x3a
    local_0036 = (((((local_0036 & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10)) & "During the first 90 days, registered users should call Informatik Inc at (610) 640-0339 (or the telephone number ")  ' @0x66
    local_0036 = (local_0036 & "supplied with the registration documentation) or send an e-mail message to support@informatik.com.  ")  ' @0x112
    local_0036 = (((((local_0036 & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10)) & "After 90 days, registered users with the current version of the program are supported via e-mail at support@informatik.com.  ")  ' @0x18e
    local_0036 = (((((local_0036 & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10)) & "Requests are normally answered within 24 hours.")  ' @0x246
    local_0036 = (((((local_0036 & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10)) & "Subject to change.")  ' @0x2b0
    var_seg19_003c = local_0036  ' @0x2fe
End Sub

