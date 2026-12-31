VERSION 2.00
Begin Form ImportRecords
   Caption         =   "Import Records"
   Height          =   4020
   Left            =   1095
   LinkMode        =   1
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1485
   Width           =   7065
   Begin ListBox InternalFile
      Height          =   2955
      Left            =   4080
      TabIndex        =   1
      Top             =   840
      Width           =   1935
   End
   Begin ListBox ExternalFile
      Height          =   2955
      Left            =   1200
      TabIndex        =   0
      Top             =   840
      Width           =   1815
   End
   Begin CommandButton Command2
      Caption         =   "Cancel"
      Height          =   375
      Left            =   5760
      TabIndex        =   4
      Top             =   240
      Width           =   975
   End
   Begin CommandButton Command1
      Caption         =   "OK"
      Height          =   375
      Left            =   4440
      TabIndex        =   3
      Top             =   240
      Width           =   975
   End
   Begin Label Label1
      Caption         =   "Click on each data item, then click on its destination field.  When finished, choose OK."
      Height          =   375
      Left            =   120
      TabIndex        =   2
      Top             =   240
      Width           =   4215
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ImportRecords] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ImportRecords] [event-tail] ff23 000000000000000000000000811b0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ImportRecords] [no-picture] Icon sentinel len=-1 (not set at design time)
' [ImportRecords] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [InternalFile] [event-tail] ff12 f11b00000000000000000000000000000000000000000000 (raw, not a design property)
' [ExternalFile] [event-tail] ff0  (raw, not a design property)
' [Command2] [event-tail] ff0  (raw, not a design property)
' [Command1] [event-tail] ff8 491b0000000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub ImportRecords_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    For local_0030 = 0 To 20  ' @0x2
    Next local_0030  ' @0x18
End Sub

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call ImportRecords_Proc0()  ' @0x2e
    While ((Not file_eof_id91(2)))  ' @0x36
        For local_0034 = 0 To 17  ' @0x42
            Input #file, var_seg10_001a(local_0034)  ' @0x58
        Next local_0034  ' @0x70
        Call ImportRecords_Proc0()  ' @0x7c
    Wend  ' @0x84
    Close #2  ' @0x8a
    global_003a.method_16()  ' @0x92；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_003c = InputBox("Enter File to Import", -1, -1)  ' @0xb8
    global_003e = InputBox("Enter Number of Fields", -1, -1)  ' @0xe4
    local_0040 = FreeFile()  ' @0x112
    local_0042 = Val(global_003e)  ' @0x11a
    Open global_003c For mode_1 As #local_0040  ' @0x128
    local_0044 = 0  ' @0x136
    For local_0048 = 1 To local_0042  ' @0x140
        local_0044 = (local_0044 + 1)  ' @0x156
        Input #file, var_seg10_001a(local_0044)  ' @0x166
        local_004e.method_2(var_seg10_001a(local_0044))  ' @0x180；method_2 推定 AddItem（Tier B 名稱）
    Next local_0048  ' @0x1ae
    local_0054.method_2("File Number")  ' @0x1ba；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Name")  ' @0x1f0；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Addressee")  ' @0x220；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Address 1")  ' @0x254；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Address 2")  ' @0x288；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("City")  ' @0x2bc；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("State")  ' @0x2ec；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Zip Code")  ' @0x31c；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Delivery Point")  ' @0x350；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Carrier Route")  ' @0x38a；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Phone 1")  ' @0x3c2；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Phone 2")  ' @0x3f4；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Comments")  ' @0x426；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Contact")  ' @0x45a；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Salutation")  ' @0x48c；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Optional Field 1")  ' @0x4c2；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Optional Field 2")  ' @0x4fe；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Optional Field 3")  ' @0x53a；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Optional Field 4")  ' @0x576；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Optional Field 5")  ' @0x5b2；method_2 推定 AddItem（Tier B 名稱）
    local_0054.method_2("Optional Field 6")  ' @0x5ee；method_2 推定 AddItem（Tier B 名稱）
End Sub

Sub ImportRecords_Proc3()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0058 = 0  ' @0x632
End Sub

Sub InternalFile_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_005c = (global_005c + 1)  ' @0x646
    local_005e = local_0054.prop_13  ' @0x656
    var_seg10_0062(local_005e) = local_004e.prop_13  ' @0x664
End Sub

