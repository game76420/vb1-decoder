VERSION 2.00
Begin Form BlinkForm
   BackColor       =   &H008080FF&
   Caption         =   "Blink Maintenance"
   Height          =   4035
   Left            =   1095
   LinkMode        =   1
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1815
   Width           =   7365
   Begin ListBox List2
      BackColor       =   &H00C0C0FF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   2565
      Left            =   3840
      Sorted          =   -1   'True
      TabIndex        =   1
      Top             =   1200
      Width           =   3135
   End
   Begin ListBox Titlebox
      BackColor       =   &H00C0C0FF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   2565
      Left            =   360
      Sorted          =   -1   'True
      TabIndex        =   0
      Top             =   1200
      Width           =   3135
   End
   Begin TextBox Text3
      Height          =   285
      Left            =   2160
      TabIndex        =   7
      Text            =   "Text3"
      Top             =   840
      Width           =   855
   End
   Begin TextBox Text2
      Height          =   285
      Left            =   2160
      TabIndex        =   6
      Text            =   "Text2"
      Top             =   480
      Width           =   855
   End
   Begin CommandButton Command2
      Caption         =   "Exit"
      Height          =   375
      Left            =   6120
      TabIndex        =   3
      Top             =   240
      Width           =   855
   End
   Begin CommandButton Command4
      Caption         =   "Find"
      Height          =   375
      Left            =   5160
      TabIndex        =   12
      Top             =   240
      Width           =   855
   End
   Begin CommandButton Command1
      Caption         =   "Delete"
      Height          =   375
      Left            =   4200
      TabIndex        =   2
      Top             =   240
      Width           =   855
   End
   Begin CommandButton Command3
      Caption         =   "Add"
      Height          =   375
      Left            =   3240
      TabIndex        =   4
      Top             =   240
      Width           =   855
   End
   Begin TextBox Text1
      Height          =   285
      Left            =   2160
      TabIndex        =   5
      Text            =   "Text1"
      Top             =   120
      Width           =   855
   End
   Begin Label Label3
      BackColor       =   &H008080FF&
      Caption         =   "group linked to"
      Height          =   255
      Left            =   120
      TabIndex        =   10
      Top             =   840
      Width           =   1815
   End
   Begin Label Label4
      BackColor       =   &H008080FF&
      Caption         =   "Label4"
      Height          =   375
      Left            =   3240
      TabIndex        =   11
      Top             =   720
      Width           =   3975
   End
   Begin Label Label2
      BackColor       =   &H008080FF&
      Caption         =   "relationship"
      Height          =   255
      Left            =   120
      TabIndex        =   9
      Top             =   480
      Width           =   1815
   End
   Begin Label Label1
      BackColor       =   &H008080FF&
      Caption         =   "Blinc member record"
      Height          =   255
      Left            =   120
      TabIndex        =   8
      Top             =   120
      Width           =   1935
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [BlinkForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [BlinkForm] [event-tail] ff23 000000000000000000000000491d0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [BlinkForm] [no-picture] Icon sentinel len=-1 (not set at design time)
' [BlinkForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [List2] [event-tail] ff12 811db91d0000000000000000000000000000000000000000 (raw, not a design property)
' [Titlebox] [event-tail] ff12 291e00000000000000000000000000000000000000000000 (raw, not a design property)
' [Text3] [event-tail] ff0  (raw, not a design property)
' [Text2] [event-tail] ff0  (raw, not a design property)
' [Command2] [event-tail] ff8 a11c0000000000000000000000000000 (raw, not a design property)
' [Command4] [event-tail] ff8 111d0000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff8 691c0000000000000000000000000000 (raw, not a design property)
' [Command3] [event-tail] ff8 d91c0000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff12 0000000000000000000000000000000000000000f11d0000 (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    For local_001a = 1 To global_001e  ' @0x2
        global_0024.field_000c = local_001a  ' @0x18
        If ((((global_0024.field_030e = Val(local_0028.prop_0b)) And (global_0024.field_0316 = Val(local_002e.prop_0b))) And (global_0024.field_031e = Val(local_0034.prop_0b)))) Then  ' @0x2c
            global_0024.field_030e = 0  ' @0x84
            global_0024.field_0316 = 0  ' @0x92
            global_0024.field_031e = 0  ' @0xa0
            global_0024.field_000c = local_001a  ' @0xae
            local_003a.prop_00 = (("Blinc record" & local_001a) & " deleted")  ' @0xc2
        End If
        If ((((global_0024.field_030e = Val(local_0034.prop_0b)) And (global_0024.field_0316 = Val(local_002e.prop_0b))) And (global_0024.field_031e = Val(local_0028.prop_0b)))) Then  ' @0x104
            global_0024.field_030e = 0  ' @0x15c
            global_0024.field_0316 = 0  ' @0x16a
            global_0024.field_031e = 0  ' @0x178
            global_0024.field_000c = local_001a  ' @0x186
            local_003a.prop_00 = (("Blinc record" & local_001a) & " deleted")  ' @0x19a
        End If
    Next local_001a  ' @0x1dc
    local_0040.method_19()  ' @0x1e8
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0046.method_16()  ' @0x20e；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub Command3_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0024.field_030e = Val(local_0028.prop_0b)  ' @0x234
    global_0024.field_0316 = Val(local_002e.prop_0b)  ' @0x24c
    global_0024.field_031e = Val(local_0034.prop_0b)  ' @0x264
    var_seg11_001e = (global_001e + 1)  ' @0x27c
    global_0024.field_000c = global_001e  ' @0x28c
    global_0024.field_030e = Val(local_0034.prop_0b)  ' @0x29e
    global_0024.field_031e = Val(local_0028.prop_0b)  ' @0x2b6
    var_seg11_001e = (global_001e + 1)  ' @0x2ce
    global_0024.field_000c = global_001e  ' @0x2de
    local_003a.prop_00 = "Blinc record added"  ' @0x2f0
    local_0028.method_19()  ' @0x318
End Sub

Sub Command4_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0048 = Val(local_0028.prop_0b)  ' @0x340
    local_004c = Val(local_0034.prop_0b)  ' @0x354
    local_0050 = Val(local_002e.prop_0b)  ' @0x368
    For local_0054 = 1 To global_001e Step 2  ' @0x37c
        global_0024.field_000c = local_0054  ' @0x396
        If ((local_0048 = 0)) = False Then GoTo @0x3c8  ' 保留標籤：target_mid_stmt；@0x3aa
        local_0058 = 0  ' @0x3ba
        GoTo Label_03dc  ' 保留標籤：user_goto_or_exit_unknown；@0x3c4
        local_0058 = global_0024.field_030e
        Label_03dc:  ' 保留標籤（結構化證據不足）
        If ((local_004c = 0)) = False Then GoTo @0x3fa  ' 保留標籤：target_mid_stmt；@0x3dc
        local_005c = 0  ' @0x3ec
        GoTo Label_040e  ' 保留標籤：user_goto_or_exit_unknown；@0x3f6
        local_005c = global_0024.field_031e
        Label_040e:  ' 保留標籤（結構化證據不足）
        If ((local_0050 = 0)) = False Then GoTo @0x42c  ' 保留標籤：target_mid_stmt；@0x40e
        local_0060 = 0  ' @0x41e
        GoTo Label_0440  ' 保留標籤：user_goto_or_exit_unknown；@0x428
        local_0060 = global_0024.field_0316
        Label_0440:  ' 保留標籤（結構化證據不足）
        global_0064 = String$(40, 32)  ' @0x440
        If ((global_0024.field_031e > 0)) Then  ' @0x452
            global_0068.field_00ff = global_0024.field_031e  ' @0x466
            Mid$(global_0064, 1, 15) = global_0068.field_string_01d0  ' @0x47a
        End If
        If ((local_0050 > 0)) Then  ' @0x498
            Mid$(global_0064, 17, 15) = local_006c.prop_16  ' @0x4a8
        End If
        Mid$(global_0064, 34, 6) = Str$(global_0024.field_031e)  ' @0x4ca；Str$（dispatch id45）
        global_0072.prop_27.method_2(global_0064)  ' @0x4e6；method_2 推定 AddItem（Tier B 名稱）
    Next local_0054  ' @0x510
    local_003a.prop_00 = (("Search Complete " & global_0072.prop_27.prop_13) & " records.")  ' @0x51c
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_003a.prop_00 = (("Click on the relationship and the " & global_007c) & "related record; then click Add Blinc                 ")  ' @0x56e
    local_007e = FreeFile()  ' @0x5ec
    var_seg11_001e = (LOF(2) / 12)  ' @0x5f4
    If ((local_0082.prop_12 = 0)) Then  ' @0x60a
        If ((local_0086 = 0)) Then  ' @0x61e
            local_0086 = 1
        End If
        If ((global_008a > 1000)) Then  ' @0x636
            local_008c = (local_008c + 100)  ' @0x648
            local_0082.method_2("..More")  ' @0x65a；method_2 推定 AddItem（Tier B 名稱）
        Else
            local_008c = global_008a  ' @0x692
        End If
        If ((local_008c > global_008a)) Then  ' @0x6a2
            local_008c = global_008a  ' @0x6b4
        End If
        For var_seg11_0756 = local_0086 To local_008c  ' @0x6c4
            Call seg5_Proc0()  ' @0x6dc
            global_0092 = String$(30, 32)  ' @0x6e4
            Mid$(global_0092, 1, 22) = var_seg11_0094(1)  ' @0x6f6
            Mid$(global_0092, 23, 7) = Str$(global_0090)  ' @0x710；Str$（dispatch id45）
            local_0082.method_2(global_0092)  ' @0x728；method_2 推定 AddItem（Tier B 名稱）
        Next var_seg11_0090  ' @0x74e
    End If
    local_007e = FreeFile()  ' @0x75e
    local_006c.method_2("(Add Title)")  ' @0x766；method_2 推定 AddItem（Tier B 名稱）
    Open "titles00.dat" For mode_4 As #local_007e Len = 45  ' @0x79c
    local_009a = (LOF(local_007e) / 45)  ' @0x7c0
    For var_seg11_0872 = 1 To local_009a  ' @0x7d8
        local_0076.field_002d = global_0090  ' @0x7ee
        global_0092 = String$(30, 32)  ' @0x800
        Mid$(global_0092, 1, 22) = local_0076.field_string_02ec  ' @0x812
        Mid$(global_0092, 23, 7) = Str$(global_0090)  ' @0x82c；Str$（dispatch id45）
        local_006c.method_2(global_0092)  ' @0x844；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg11_0090  ' @0x86a
    Close #local_007e  ' @0x876
    local_0028.prop_0b = Str$(global_009e)  ' @0x880；Str$（dispatch id45）
End Sub

Sub List2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0034.prop_0b = Right$(local_0082.prop_16, 7)  ' @0x89a
End Sub

Sub List2_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0082.prop_16 <> "..More")) Then  ' @0x8be
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_003a.prop_00 = "Clearing current list..."  ' @0x8ea
        Do While ((local_0082.prop_12 > 0))  ' @0x918
            local_0082.method_3(0)  ' @0x92c；method_3 推定 RemoveItem（Tier B 名稱）
        Loop  ' @0x94c
        global_00a4 = InputBox(("Beginning Record" & local_00a0), -1, -1)  ' @0x952
        global_00aa = InputBox(("Ending Record" & local_00a6), -1, -1)  ' @0x982
        If ((Val(global_00a4) > 0#)) Then  ' @0x9ae
            local_00a0 = Val(global_00a4)
        End If
        If ((Val(global_00aa) > 0#)) Then  ' @0x9cc
            local_00a6 = Val(global_00aa)
        End If
        If ((local_00a0 < 1)) Then  ' @0x9ea
            local_00a0 = 1
        End If
        If ((local_00a6 > global_008a)) Then  ' @0xa02
            local_00a6 = global_008a
        End If
        If (((local_00a6 - local_00a0) > 1000)) Then  ' @0xa1e
            local_00a6 = (local_00a0 + 1000)  ' @0xa36
        End If
        local_0082.method_2("..More")  ' @0xa4c；method_2 推定 AddItem（Tier B 名稱）
        For local_00ac = local_00a0 To local_00a6  ' @0xa7e
            global_0068.field_00ff = local_00ac  ' @0xa92
            global_00b0 = String$(30, 32)  ' @0xaa4
            Mid$(global_00b0, 1, 22) = global_0068.field_string_01d0  ' @0xab6
            Mid$(global_00b0, 23, 7) = local_00ac  ' @0xad0
            local_0082.method_2(global_00b0)  ' @0xae8；method_2 推定 AddItem（Tier B 名稱）
        Next local_00ac  ' @0xb0e
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Text1_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_003a.prop_00 = (("Click on the relationship and the " & global_00b2) & "related record; then click Add Blinc                   ")  ' @0xb22
End Sub

Sub Titlebox_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_006c.prop_16 = "(Add Title)")) Then  ' @0xbaa
        local_00b4 = FreeFile()  ' @0xbd0
        Open "Titles00.dat" For mode_4 As #local_00b4 Len = 45  ' @0xbd8
        local_00b6 = (LOF(local_00b4) / 45)  ' @0xbfe
        global_00ba = InputBox("Enter New Title", -1, -1)  ' @0xc16
        local_00b6 = (local_00b6 + 1)  ' @0xc3c
        global_00be.field_string_02ec = global_00ba  ' @0xc4c
        global_00be.field_002d = local_00b6  ' @0xc5a
        Close #local_00b4  ' @0xc6e
        global_00c0 = String$(30, 32)  ' @0xc78
        Mid$(global_00c0, 1, 22) = global_00ba  ' @0xc8a
        Mid$(global_00c0, 23, 7) = local_00b6  ' @0xca0
        local_006c.method_2(global_00c0)  ' @0xcb8；method_2 推定 AddItem（Tier B 名稱）
        local_002e.prop_0b = Right$(global_00c0, 7)  ' @0xcde
    Else
        local_002e.prop_0b = Right$(local_006c.prop_16, 7)  ' @0xcfa
    End If
End Sub

