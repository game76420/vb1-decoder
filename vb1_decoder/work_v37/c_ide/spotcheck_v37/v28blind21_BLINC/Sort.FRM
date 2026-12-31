VERSION 2.00
Begin Form Sort
   Caption         =   "Sort / Select Records "
   Height          =   3135
   Left            =   1095
   LinkMode        =   1
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1485
   Visible         =   0   'False
   Width           =   7365
   Begin Frame Frame1
      Caption         =   "Sort Records Options"
      Height          =   2175
      Left            =   3720
      TabIndex        =   0
      Top             =   720
      Width           =   3375
      Begin OptionButton Option7
         Caption         =   "Postal Presort"
         Height          =   255
         Left            =   120
         TabIndex        =   12
         Top             =   1800
         Width           =   1695
      End
      Begin OptionButton Option6
         Caption         =   "Sort On City"
         Height          =   255
         Left            =   120
         TabIndex        =   3
         Top             =   1320
         Width           =   2295
      End
      Begin OptionButton Option5
         Caption         =   "Sort on Zip Code"
         Height          =   255
         Left            =   120
         TabIndex        =   2
         Top             =   840
         Width           =   2415
      End
      Begin OptionButton Option4
         Caption         =   "Sort on Name"
         Height          =   255
         Left            =   120
         TabIndex        =   1
         Top             =   360
         Width           =   2415
      End
   End
   Begin Frame Frame2
      Caption         =   "Select Records Options"
      Height          =   2175
      Left            =   240
      TabIndex        =   4
      Top             =   720
      Width           =   3255
      Begin OptionButton Option3
         Caption         =   "Use Currently Selected BLINCS"
         Height          =   255
         Left            =   120
         TabIndex        =   11
         Top             =   1320
         Width           =   3015
      End
      Begin OptionButton Option2
         Caption         =   "Select Block of Records"
         Height          =   255
         Left            =   120
         TabIndex        =   10
         Top             =   840
         Width           =   2535
      End
      Begin OptionButton Option1
         Caption         =   "Select All Records"
         Height          =   255
         Left            =   120
         TabIndex        =   9
         Top             =   360
         Width           =   2535
      End
   End
   Begin CommandButton Command2
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   5880
      TabIndex        =   6
      Top             =   240
      Width           =   1095
   End
   Begin CommandButton Command1
      Caption         =   "&OK"
      Height          =   375
      Left            =   4440
      TabIndex        =   5
      Top             =   240
      Width           =   1095
   End
   Begin TextBox Text2
      Height          =   375
      Left            =   1920
      TabIndex        =   8
      Text            =   "Text2"
      Top             =   240
      Visible         =   0   'False
      Width           =   1215
   End
   Begin TextBox Text1
      Height          =   375
      Left            =   360
      TabIndex        =   7
      Text            =   "Text1"
      Top             =   240
      Visible         =   0   'False
      Width           =   1215
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Sort] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Sort] [event-tail] ff0  (raw, not a design property)
' [Sort] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Sort] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Option7] [event-tail] ff0  (raw, not a design property)
' [Option6] [event-tail] ff0  (raw, not a design property)
' [Option5] [event-tail] ff0  (raw, not a design property)
' [Option4] [event-tail] ff0  (raw, not a design property)
' [Frame2] [event-tail] ff0  (raw, not a design property)
' [Option3] [event-tail] ff0  (raw, not a design property)
' [Option2] [event-tail] ff9 e93a00000000000000000000000000000000 (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Command2] [event-tail] ff8 b13a0000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff8 793a0000000000000000000000000000 (raw, not a design property)
' [Text2] [event-tail] ff0  (raw, not a design property)
' [Text1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (local_001c.prop_13) Then  ' @0x2
        global_0022.method_16()  ' @0x10；method_16 推定 Hide（Tier B 名稱）
    Else
        If ((Val(local_0026.prop_0b) > 0#)) = False Then GoTo @0x68  ' 保留標籤：target_mid_stmt；@0x38
        local_002a = Val(local_0026.prop_0b)  ' @0x50
        GoTo Label_0076  ' 保留標籤：user_goto_or_exit_unknown；@0x64
        local_002a = 1
        Label_0076:  ' 保留標籤（結構化證據不足）
        If ((Val(local_0030.prop_0b) > 0#)) = False Then GoTo @0xa6  ' 保留標籤：target_mid_stmt；@0x76
        local_0034 = Val(local_0030.prop_0b)  ' @0x8e
        GoTo Label_00b6  ' 保留標籤：user_goto_or_exit_unknown；@0xa2
        local_0034 = global_0038
        Label_00b6:  ' 保留標籤（結構化證據不足）
        For local_003a = local_002a To local_0034  ' @0xb6
            global_003e = String$(17, 32)  ' @0xca
            var_seg21_0040 = local_003a  ' @0xdc
            Call seg5_Proc0()  ' @0xe8
            If (local_0044.prop_13) Then  ' @0xf0
                Mid$(global_003e, 1, 9) = var_seg21_0048(1)  ' @0xfe
                Mid$(global_003e, 11, 6) = local_003a  ' @0x116
                global_0050.prop_27.method_2(global_003e)  ' @0x12e；method_2 推定 AddItem（Tier B 名稱）
            End If
            If (local_0054.prop_13) Then  ' @0x15c
                Mid$(global_003e, 1, 10) = var_seg21_0048(7)  ' @0x16a
                Mid$(global_003e, 11, 6) = local_003a  ' @0x182
                global_0050.prop_27.method_2(global_003e)  ' @0x19a；method_2 推定 AddItem（Tier B 名稱）
            End If
            If (local_005a.prop_13) Then  ' @0x1c8
                Mid$(global_003e, 1, 10) = var_seg21_0048(5)  ' @0x1d6
                Mid$(global_003e, 11, 6) = local_003a  ' @0x1ee
                global_0050.prop_27.method_2(global_003e)  ' @0x206；method_2 推定 AddItem（Tier B 名稱）
            End If
            If (local_0060.prop_13) Then  ' @0x234
                Mid$(global_003e, 1, 10) = var_seg21_0048(7)  ' @0x242
                Mid$(global_003e, 9, 2) = var_seg21_0048(6)  ' @0x25a
                Mid$(global_003e, 11, 6) = local_003a  ' @0x272
                global_0050.prop_27.method_2(global_003e)  ' @0x28a；method_2 推定 AddItem（Tier B 名稱）
            End If
        Next local_003a  ' @0x2b8
        global_0022.method_16()  ' @0x2c4；method_16 推定 Hide（Tier B 名稱）
    End If
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0022.method_16()  ' @0x2ea；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub Option2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（OptionButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0026.prop_0b = "1"  ' @0x310
    local_0030.prop_0b = Str$(global_0038)  ' @0x326；Str$（dispatch id45）
    local_0026.prop_09 = -1  ' @0x338
    local_0030.prop_09 = -1  ' @0x346
    local_0026.method_19()  ' @0x354
End Sub

