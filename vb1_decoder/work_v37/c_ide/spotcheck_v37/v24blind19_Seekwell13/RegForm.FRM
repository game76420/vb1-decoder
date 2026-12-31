VERSION 2.00
Begin Form RegForm
   Caption         =   "Software Registration Notice"
   ClientHeight    =   5445
   ClientLeft      =   990
   ClientTop       =   1230
   ClientWidth     =   8520
   Height          =   5445
   Left            =   990
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   1230
   Width           =   8520
   Begin CommandButton Registerbutton
      Caption         =   "&REGISTER"
      Height          =   495
      Left            =   4800
      TabIndex        =   4
      Top             =   4560
      Width           =   1515
   End
   Begin TextBox Regbox
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   13.5
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   480
      Left            =   300
      TabIndex        =   2
      Top             =   4560
      Width           =   2655
   End
   Begin CommandButton Evaluationbutton
      Caption         =   "&CONTINUE"
      Height          =   495
      Left            =   6540
      TabIndex        =   1
      Top             =   4560
      Width           =   1515
   End
   Begin Label Label3
      Caption         =   "Label3"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   825
      Left            =   120
      TabIndex        =   5
      Top             =   3240
      Width           =   8175
   End
   Begin Label Label2
      Caption         =   "Registration Number (12 digits)"
      Height          =   255
      Left            =   300
      TabIndex        =   3
      Top             =   4320
      Width           =   2895
   End
   Begin Label Label1
      BackColor       =   &H00FFFFFF&
      Caption         =   "Label1"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   2895
      Left            =   120
      TabIndex        =   0
      Top             =   120
      Width           =   8175
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [RegForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [RegForm] [event-tail] ff23 000000000000000000000000a1200000000000006920000000000000000000000000000000000000000000000000 (raw, not a design property)
' [RegForm] [no-picture] Icon sentinel len=-1 (not set at design time)
' [RegForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Registerbutton] [event-tail] ff11 11210000000000000000000000000000000000000000 (raw, not a design property)
' [Regbox] [event-tail] ff17 d9200000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Evaluationbutton] [event-tail] ff11 31200000000000000000000000000000000000000000 (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)

Sub RegForm_Proc0()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0024 = local_0020  ' @0x2
    local_001a = Left$(local_0024, 4)  ' @0xc
    local_001c = Right$(local_0024, 4)  ' @0x24
    local_001e = (var_seg14_001a * var_seg14_001c)  ' @0x3c
    local_001e = Right$(Str$((((local_001e + var_seg14_001a) + var_seg14_001c) + 1941)), 4)  ' @0x4c；Str$（dispatch id45）
    local_0024 = ((var_seg14_001a & local_001e) & var_seg14_001c)  ' @0x76
    local_0028 = local_0024  ' @0x92
End Sub

Sub RegForm_Proc1()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    local_0036 = local_0032  ' @0xa4
    local_002c = Left$(local_0036, 4)  ' @0xae
    local_002e = Right$(local_0036, 4)  ' @0xc6
    local_003a = Mid$(local_0036, 5, 4)  ' @0xde
    local_0030 = (var_seg14_002c * var_seg14_002e)  ' @0xf8
    local_0030 = Right$(Str$((((var_seg14_0030 + var_seg14_002c) + var_seg14_002e) + 1794)), 4)  ' @0x108；Str$（dispatch id45）
    If ((local_003a <> var_seg14_0030)) Then  ' @0x132
        MsgBox ((Str$(var_seg14_0030) & "   ") & local_003a), 0, -1  ' @0x144；Str$（dispatch id45）
        MsgBox "Invalid number", 0, -1  ' @0x16c
    End If
End Sub

Sub Evaluationbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0040.method_vt30()  ' @0x19e；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg14_0044.method_19()  ' @0x1ae
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg14_0054 = ((global_004a.prop_03 - var_seg14_004e) / 2)  ' @0x1d4
    var_seg14_0060 = ((global_004a.prop_02 - var_seg14_005a) / 2)  ' @0x1f0
    local_0064 = "Please enter the Registration Number.  The Registration Number is shown on the Software Registration Certificate."  ' @0x20c
    local_0064 = (((((local_0064 & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10)) & "If you have not yet registered, you may use the software for the purpose of evaluation for 30 days.")  ' @0x28e
    local_0064 = (((((local_0064 & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10)) & "After the 30 day evaluation period has expired, you must either register and pay the software license fee of ")  ' @0x32c
    local_0064 = (((((local_0064 & "U.S. $ ") & Format$(var_seg14_0068, "#.00")) & " plus $ ") & Format$(var_seg14_006a, "#.00")) & " for shipping and handling, or discontinue using the program and remove it from your disk.  Upon registration we will send you the official  ")  ' @0x3d4
    local_0064 = (local_0064 & "Software Registration Certificate, a master diskette (latest version), and a printed User Guide.  Registered users will be entitled to telephone, CompuServe or Internet support and free software")  ' @0x4d6
    local_0064 = (local_0064 & " upgrades during first year. ")  ' @0x5b0
    local_0064 = (((((local_0064 & Chr$(13)) & Chr$(10)) & Chr$(13)) & Chr$(10)) & "You may freely distribute the program (with ALL files) to anyone who may find it useful.  ")  ' @0x5e4
    local_0064 = (local_0064 & "You may NOT modify the program, charge a fee for the distribution of the program, or do anything that would violate the copyright.")  ' @0x67a
    var_seg14_006e = local_0064  ' @0x714
    local_0064 = "To register, please choose the REGISTER button below, otherwise choose CONTINUE.  Once you have entered the valid Registration Number, this screen will no longer be displayed."  ' @0x71e
    var_seg14_0074 = local_0064  ' @0x7de
End Sub

Sub Regbox_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x7f0
    If ((Len(LTrim$(var_seg14_0044)) = 12)) Then  ' @0x7f6
        local_007e = var_seg14_0044  ' @0x814
        local_0078 = Left$(local_007e, 4)  ' @0x81e
        local_007a = Right$(local_007e, 4)  ' @0x836
        local_0082 = Mid$(local_007e, 5, 4)  ' @0x84e
        local_007c = (var_seg14_0078 * var_seg14_007a)  ' @0x868
        local_007c = Right$(Str$((((local_007c + var_seg14_0078) + var_seg14_007a) + 1941)), 4)  ' @0x878；Str$（dispatch id45）
        global_0086 = ((var_seg14_0078 & local_007c) & var_seg14_007a)  ' @0x8a2
        If ((local_0082 <> local_007c)) Then  ' @0x8be
            MsgBox "Invalid number", 0, -1  ' @0x8d0
            global_0086 = ""  ' @0x8f0
        Else
            On Error GoTo @0xfffe  ' @0x90c
            local_008c = Len((global_008a.prop_02 & "\sql_ini.ini"))  ' @0x912
            If (((Err = 0) And (local_008c > 100))) Then  ' @0x93e
                Beep  ' @0x95a
            Else
                local_0090 = FreeFile()  ' @0x968
                local_0094 = (global_008a.prop_02 & "\sql_ini.ini")  ' @0x972
                Open local_0094 For mode_2 As #local_0090  ' @0x99a
                print_file.Print var_seg14_0086  ' @0x9ac
                Close  ' @0x9c2
                SetAttr local_0094, 2  ' @0x9c8
                global_0040.method_vt30()  ' @0x9d4；vtable offset 0x30 method，名稱未定
            End If
        End If
    End If
End Sub

Sub Registerbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0040.method_vt30()  ' @0x9e8；vtable offset 0x30 method，名稱未定
    global_009a.method_15()  ' @0x9f0；method_15 推定 Show（Tier B 名稱）
End Sub

