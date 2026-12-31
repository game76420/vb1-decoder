VERSION 2.00
Begin Form ZipFindr
   Caption         =   "Zip Finder II (tm)"
   Height          =   3975
   Left            =   1095
   LinkMode        =   1
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1890
   Width           =   7365
   Begin OptionButton Option2
      Caption         =   "Search for Zip Code"
      Height          =   375
      Left            =   1080
      TabIndex        =   7
      Top             =   2280
      Width           =   2055
   End
   Begin OptionButton Option1
      Caption         =   "Search for City"
      Height          =   255
      Left            =   1080
      TabIndex        =   6
      Top             =   1920
      Value           =   -1   'True
      Width           =   2055
   End
   Begin TextBox Text4
      Height          =   375
      Left            =   1080
      TabIndex        =   8
      Text            =   "Text4"
      Top             =   1320
      Width           =   2175
   End
   Begin TextBox Text3
      Height          =   375
      Left            =   3480
      TabIndex        =   2
      Text            =   "Text3"
      Top             =   840
      Width           =   495
   End
   Begin TextBox Text2
      Height          =   375
      Left            =   1080
      TabIndex        =   1
      Text            =   "Text2"
      Top             =   840
      Width           =   2415
   End
   Begin ListBox FoundZips
      Height          =   3150
      Left            =   4200
      TabIndex        =   3
      Top             =   480
      Width           =   2775
   End
   Begin TextBox Text1
      Height          =   375
      Left            =   1080
      TabIndex        =   0
      Text            =   "Text1"
      Top             =   360
      Width           =   2895
   End
   Begin CommandButton Command2
      Caption         =   "Exit"
      Height          =   255
      Left            =   5880
      TabIndex        =   5
      Top             =   120
      Width           =   1095
   End
   Begin CommandButton Command1
      Caption         =   "Proceed"
      Height          =   255
      Left            =   4440
      TabIndex        =   4
      Top             =   120
      Width           =   1095
   End
   Begin Label Label3
      Caption         =   "Zip Code"
      Height          =   255
      Left            =   120
      TabIndex        =   11
      Top             =   1440
      Width           =   855
   End
   Begin Label Label2
      Caption         =   "City"
      Height          =   255
      Left            =   120
      TabIndex        =   10
      Top             =   960
      Width           =   855
   End
   Begin Label Label1
      Caption         =   "Street Address"
      Height          =   375
      Left            =   120
      TabIndex        =   9
      Top             =   360
      Width           =   855
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [ZipFindr] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [ZipFindr] [event-tail] ff23 000000000000000000000000111f0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [ZipFindr] [no-picture] Icon sentinel len=-1 (not set at design time)
' [ZipFindr] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Option2] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Text4] [event-tail] ff0  (raw, not a design property)
' [Text3] [event-tail] ff0  (raw, not a design property)
' [Text2] [event-tail] ff0  (raw, not a design property)
' [FoundZips] [event-tail] ff12 0000491f0000000000000000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff0  (raw, not a design property)
' [Command2] [event-tail] ff8 d91e0000000000000000000000000000 (raw, not a design property)
' [Command1] [event-tail] ff8 a11e0000000000000000000000000000 (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If (local_0026.prop_13) Then  ' @0x2
        global_0030 = local_002c.prop_0b  ' @0x10
        global_0032 = "I1"  ' @0x20
    Else
        global_0030 = UCase$(local_0036.prop_0b)  ' @0x38
        global_0032 = "I3"  ' @0x4a
    End If
    local_003a = 26  ' @0x60
    local_003e = FreeFile()  ' @0x6c
    Open "zipcodes.dat" For mode_4 As #local_003e Len = local_003a  ' @0x74
    Open ("ZIPCODES." & global_0032) For mode_4 As #(local_003e + 1) Len = 1024  ' @0x9a
    local_0040 = ZipFindr_Proc4()  ' @0xc4；間接呼叫 id2 模板命中 desc=0x1f80
    local_0046 = Int((global_0044 / 256))  ' @0xd2
    local_004a = (global_0044 - (local_0046 * 256))  ' @0xea
    global_004e = (Chr$(local_004a) & Chr$(local_0046))  ' @0x106
    For local_0050 = 1 To (LOF((local_003e + 1)) / 1024)  ' @0x11e
        local_0022.field_0400 = local_0050  ' @0x144
        local_0054 = 1  ' @0x15c
        local_0058 = 1  ' @0x166
        While ((local_0058 > 0))  ' @0x170
            local_0058 = InStr(local_0054, local_0022.field_string_02fe, global_004e)  ' @0x180
            If ((local_0058 > 0)) Then  ' @0x19e
                local_0054 = (local_0058 + 1)  ' @0x1ae
                local_005c = (((local_0050 - 1) * 512) + ((local_0058 / 2) + 0.5#))  ' @0x1be
                local_001e.field_001a = local_005c  ' @0x1f6
                If (local_0026.prop_13) Then  ' @0x20a
                    global_0060 = local_001e.field_string_02bc  ' @0x218
                Else
                    global_0060 = local_001e.field_string_02d0  ' @0x22c
                End If
                If ((Left$(global_0060, 5) = Left$(global_0030, 5))) Then  ' @0x23e
                    global_0062 = String$(30, 32)  ' @0x25a
                    Mid$(global_0062, 1, 15) = local_001e.field_string_02d0  ' @0x26c
                    Mid$(global_0062, 17, 2) = local_001e.field_string_02c6  ' @0x286
                    Mid$(global_0062, 20, 10) = local_001e.field_string_02bc  ' @0x2a0
                    local_0066.method_2(global_0062)  ' @0x2ba；method_2 推定 AddItem（Tier B 名稱）
                End If
            End If
        Wend  ' @0x2ee
    Next local_0050  ' @0x2f4
    If ((local_006a = 0)) Then  ' @0x300
        End  ' @0x310；END_STMT 渲染 End（handler 推測，第二十二輪 D）
    End If
    If ((local_006a = 1)) Then  ' @0x31a
        local_0036.prop_0b = Left$(local_0066.prop_16, 15)  ' @0x32a
        local_0070.prop_0b = Mid$(local_0066.prop_16, 17, 2)  ' @0x348
        local_002c.prop_0b = Mid$(local_0066.prop_16, 20, 10)  ' @0x36a
    End If
    Close #local_003e  ' @0x390
    Close #(local_003e + 1)  ' @0x39a
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0076.field_string_01f8 = local_0036.prop_0b  ' @0x3b0
    global_0076.field_string_0202 = local_0070.prop_0b  ' @0x3c4
    global_0076.field_string_020c = local_002c.prop_0b  ' @0x3d8
    Do While (local_0066.prop_12)  ' @0x3ec
        local_0066.method_3(0)  ' @0x3fa；method_3 推定 RemoveItem（Tier B 名稱）
    Loop  ' @0x41a
    global_007a.method_16()  ' @0x420；method_16 推定 Hide（Tier B 名稱）
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_007e.prop_0b = global_0076.field_string_01e4  ' @0x446
    local_0036.prop_0b = global_0076.field_string_01f8  ' @0x45a
    local_0070.prop_0b = global_0076.field_string_0202  ' @0x46e
    local_002c.prop_0b = Left$(global_0076.field_string_020c, 5)  ' @0x482
End Sub

Sub FoundZips_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0036.prop_0b = Left$(local_0066.prop_16, 15)  ' @0x4a4
    local_0070.prop_0b = Mid$(local_0066.prop_16, 17, 2)  ' @0x4c2
    local_002c.prop_0b = Mid$(local_0066.prop_16, 20, 10)  ' @0x4e4
End Sub

Function ZipFindr_Proc4() As String  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    global_0086 = (global_0030 & "       ")  ' @0x50e
    global_0086 = Left$(global_0086, 7)  ' @0x52a
    global_0044 = ((((((((Asc(Mid$(global_0086, 1, 1)) * 97) + 13) + (Asc(Mid$(global_0086, 2, 1)) * 113)) + (Asc(Mid$(global_0086, 3, 1)) * 73)) + (Asc(Mid$(global_0086, 4, 1)) * 32)) + (Asc(Mid$(global_0086, 5, 1)) * 3)) + (Asc(Mid$(global_0086, 6, 1)) * 2)) + (Asc(Mid$(global_0086, 7, 1)) * 7))  ' @0x53a
End Function

