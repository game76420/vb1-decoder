VERSION 2.00
Begin Form frmPrint
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   1
   Caption         =   "Print Image"
   ClientHeight    =   4905
   ClientLeft      =   1650
   ClientTop       =   2055
   ClientWidth     =   6090
   Height          =   4905
   Left            =   1650
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   2055
   Width           =   6090
   Begin Frame Pageframe
      Caption         =   "Pages"
      Height          =   825
      Left            =   180
      TabIndex        =   0
      Top             =   3840
      Width           =   2535
      Begin ComboBox Pagebox
         BackColor       =   &H00FFFFFF&
         Height          =   300
         Index           =   0
         Left            =   660
         Style           =   2
         TabIndex        =   2
         Text            =   ""
         Top             =   360
         Width           =   615
      End
      Begin ComboBox Pagebox
         BackColor       =   &H00FFFFFF&
         Height          =   300
         Index           =   1
         Left            =   1740
         Style           =   2
         TabIndex        =   3
         Text            =   ""
         Top             =   360
         Width           =   615
      End
      Begin Label Label4
         BackStyle       =   0
         Caption         =   "From"
         Height          =   255
         Left            =   120
         TabIndex        =   4
         Top             =   390
         Width           =   555
      End
      Begin Label Label5
         BackStyle       =   0
         Caption         =   "To"
         Height          =   315
         Left            =   1380
         TabIndex        =   5
         Top             =   390
         Width           =   375
      End
   End
   Begin Frame Frame2
      Caption         =   "Offset Options"
      Height          =   2055
      Left            =   180
      TabIndex        =   13
      Top             =   1650
      Width           =   2535
      Begin CheckBox optOffset
         BackColor       =   &H00FFFFFF&
         Caption         =   "Centered"
         Height          =   315
         Left            =   120
         TabIndex        =   18
         Top             =   360
         Value           =   1
         Width           =   1455
      End
      Begin TextBox OffsetX
         BackColor       =   &H00FFFFFF&
         Enabled         =   0   'False
         Height          =   288
         Left            =   120
         TabIndex        =   15
         Top             =   990
         Width           =   1032
      End
      Begin TextBox OffsetY
         BackColor       =   &H00FFFFFF&
         Enabled         =   0   'False
         Height          =   288
         Left            =   120
         TabIndex        =   14
         Top             =   1620
         Width           =   1032
      End
      Begin Label Label1
         BackStyle       =   0
         Caption         =   "Left (inches)"
         Height          =   285
         Left            =   120
         TabIndex        =   17
         Top             =   750
         Width           =   1215
      End
      Begin Label Label3
         BackStyle       =   0
         Caption         =   "Top (inches)"
         Height          =   255
         Left            =   120
         TabIndex        =   16
         Top             =   1350
         Width           =   1095
      End
   End
   Begin Frame Frame1
      Caption         =   "Scale Options"
      Height          =   1425
      Left            =   180
      TabIndex        =   9
      Top             =   120
      Width           =   2535
      Begin CheckBox Optbox
         BackColor       =   &H00FFFFFF&
         Caption         =   "Scale-to-Fit"
         Height          =   315
         Left            =   180
         TabIndex        =   12
         Top             =   420
         Width           =   1455
      End
      Begin ComboBox Scaleval
         BackColor       =   &H00FFFFFF&
         Height          =   300
         Left            =   1080
         TabIndex        =   10
         Text            =   "Combo1"
         Top             =   840
         Width           =   1155
      End
      Begin Label Label2
         BackStyle       =   0
         Caption         =   "Scale (%)"
         Height          =   255
         Left            =   180
         TabIndex        =   11
         Top             =   870
         Width           =   855
      End
   End
   Begin CommandButton bSetupPrn
      Caption         =   "Printer Setup"
      Height          =   405
      Left            =   4440
      TabIndex        =   8
      Top             =   990
      Width           =   1395
   End
   Begin CommandButton bCancel
      Caption         =   "&Cancel"
      Height          =   375
      Left            =   4440
      TabIndex        =   7
      Top             =   570
      Width           =   1395
   End
   Begin CommandButton bOK
      Caption         =   "O&K"
      Height          =   375
      Left            =   4440
      TabIndex        =   6
      Top             =   150
      Width           =   1395
   End
   Begin PictureBox Sizebox
      BackColor       =   &H00FFFFFF&
      BorderStyle     =   0
      Height          =   1512
      Left            =   3000
      ScaleMode       =   1
      TabIndex        =   1
      Top             =   2190
      Width           =   2712
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [frmPrint] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [frmPrint] [event-tail] ff23 000000000000000000000000c13c000000000000893c000000000000000000000000000000000000000000000000 (raw, not a design property)
' [frmPrint] [no-picture] Icon sentinel len=-1 (not set at design time)
' [frmPrint] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Pageframe] [event-tail] ff0  (raw, not a design property)
' [Pagebox] [event-tail] ff0  (raw, not a design property)
' [Pagebox] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Frame2] [event-tail] ff0  (raw, not a design property)
' [optOffset] [event-tail] ff11 113e0000000000000000000000000000000000000000 (raw, not a design property)
' [OffsetX] [event-tail] ff17 000000000000f93c000000000000000000000000313d000000000000000000000000 (raw, not a design property)
' [OffsetY] [event-tail] ff17 000000000000693d000000000000000000000000a13d000000000000000000000000 (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Optbox] [event-tail] ff11 d93d0000000000000000000000000000000000000000 (raw, not a design property)
' [Scaleval] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [bSetupPrn] [event-tail] ff11 513c0000000000000000000000000000000000000000 (raw, not a design property)
' [bCancel] [event-tail] ff11 e13b0000000000000000000000000000000000000000 (raw, not a design property)
' [bOK] [event-tail] ff11 193c0000000000000000000000000000000000000000 (raw, not a design property)
' [Sizebox] [event-tail] ff0  (raw, not a design property)
' [Sizebox] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)

Sub bCancel_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001e.method_vt30()  ' @0x2；vtable offset 0x30 method，名稱未定
End Sub

Sub bOK_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x61c  ' @0x12
    If ((((Val(var_seg12_0044) * 1440) >= global_004a.prop_10) Or ((Val(var_seg12_004e) * 1440) >= global_004a.prop_11))) Then  ' @0x18
        MsgBox "Offset parameters are incompatible", 0, -1  ' @0x5c
    Else
        If ((var_seg12_0054 = 1)) Then  ' @0x9a
            local_0020 = (global_004a.prop_10 / 2)  ' @0xaa
            local_0022 = ((global_004a.prop_11 / 2) * (-1))  ' @0xc0
        End If
        local_005e = (var_seg12_005a((0)) - 1)  ' @0xe2
        local_0062 = (var_seg12_005a(1) - 1)  ' @0xf8
        local_006a = Right$(global_0068.prop_03.prop_17, 3)  ' @0x10e
        If (((UCase$(local_006a) = "TIF") Or (UCase$(local_006a) = "DCX"))) Then  ' @0x12c
            If ((local_0062 > (global_0068.prop_03.prop_43 - 1))) Then  ' @0x16c
                local_0062 = (global_0068.prop_03.prop_43 - 1)  ' @0x18c
            End If
        Else
            local_005e = (0)  ' @0x1ae
            local_0062 = (0)  ' @0x1b8
        End If
        For var_seg12_006e = local_005e To local_0062  ' @0x1c6
            If (((UCase$(local_006a) = "TIF") Or (UCase$(local_006a) = "DCX"))) Then  ' @0x1da
                If ((local_006e <> global_0068.prop_03.prop_44)) Then  ' @0x21a
                    global_0068.prop_03 = local_006e  ' @0x232
                    Call seg4_Proc3()  ' @0x244
                    global_0068.prop_03 = (global_0072 * var_seg12_0074)  ' @0x24c
                    global_0068.prop_03.method_4()  ' @0x268
                    local_0076 = Timer()  ' @0x28a
                    global_0068.prop_00 = (Left$(global_0068.prop_00, (InStr(global_0068.prop_00, "Page") - 1)) & var_seg12_007a)  ' @0x294
                End If
            End If
            local_0026 = ((global_0068.prop_03.prop_18 * 1440) / var_seg12_001a)  ' @0x2de
            local_002a = ((global_0068.prop_03.prop_19 * 1440) / var_seg12_001a)  ' @0x300
            local_003e = (Val(var_seg12_0044) * 1440)  ' @0x322
            local_0040 = ((Val(var_seg12_004e) * 1440) * (-1))  ' @0x33a
            If ((var_seg12_007e.prop_13 = 1)) Then  ' @0x35a
                local_002e = ((global_004a.prop_10 - local_003e) / local_0026)  ' @0x36e
                local_0032 = ((global_004a.prop_11 + local_0040) / local_002a)  ' @0x38c
                If ((local_002e > local_0032)) Then  ' @0x3aa
                    local_0036 = (local_0026 * local_0032)  ' @0x3ba
                    local_003a = (local_002a * local_0032)  ' @0x3ca
                Else
                    local_0036 = (local_0026 * local_002e)  ' @0x3e0
                    local_003a = (local_002a * local_002e)  ' @0x3f0
                End If
            Else
                local_0036 = ((local_0026 * var_seg12_0084) / 100)  ' @0x40a
                local_003a = ((local_002a * var_seg12_0084) / 100)  ' @0x422
            End If
            If ((var_seg12_0054 = 1)) Then  ' @0x43e
                global_0068.prop_03 = (local_0020 - (local_0036 / 2))  ' @0x44e
                global_0068.prop_03 = (local_0022 + (local_003a / 2))  ' @0x46e
                global_0068.prop_03 = (local_0020 + (local_0036 / 2))  ' @0x48c
                global_0068.prop_03 = (local_0022 - (local_003a / 2))  ' @0x4ac
            Else
                global_0068.prop_03 = local_003e  ' @0x4d0
                global_0068.prop_03 = local_0040  ' @0x4e4
                global_0068.prop_03 = (local_003e + local_0036)  ' @0x4f8
                global_0068.prop_03 = (local_0040 - local_003a)  ' @0x512
            End If
            global_004a.Print ""  ' @0x530
            global_0068.prop_03 = global_004a.prop_0b  ' @0x546
            Call SetMapMode(global_004a.prop_0b, 6)  ' @0x55c
            global_0068.prop_0b = 11  ' @0x574
            global_0068.prop_03 = 1  ' @0x584
            If ((global_0068.prop_03.prop_39 <> (0))) Then  ' @0x596
                MsgBox global_0068.prop_03.prop_3a, 0, -1  ' @0x5ae
                global_0068.prop_0b = (0)  ' @0x5c4
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x5d2
            End If
            global_004a.method_17()  ' @0x5dc；method_17 推定 PrintForm（Tier B 名稱）
        Next var_seg12_006e  ' @0x5fa
        global_0068.prop_0b = (0)  ' @0x606
        global_001e.method_vt30()  ' @0x614；vtable offset 0x30 method，名稱未定
        If ((Err <> 0)) Then  ' @0x624
            MsgBox "Cannot print", 0, -1  ' @0x630
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub bSetupPrn_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x660
    global_0068.prop_04 = 5  ' @0x666
    If (((global_0068.prop_04.prop_14 <> (0)) And (global_0068.prop_04.prop_15 <> (0)))) Then  ' @0x678
        var_seg12_005a((0)).prop_14 = (global_0068.prop_04.prop_14 - 1)  ' @0x6a4
        var_seg12_005a(1).prop_14 = (global_0068.prop_04.prop_15 - 1)  ' @0x6c6
    End If
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg12_008a.prop_11 = -1  ' @0x6f4
    var_seg12_008a.Print "Size (original):"  ' @0x702
    var_seg12_008a.prop_11 = (0)  ' @0x728
    var_seg12_008a.Print ""  ' @0x736
    var_seg12_008a.Print "Page width"  ' @0x74c
    var_seg12_008a.Print Tab(15);
    var_seg12_008a.Print "";
    var_seg12_008a.Print Format$((global_004a.prop_10 / 1440), "###.00")
    var_seg12_008a.Print "Page height"  ' @0x798
    var_seg12_008a.Print Tab(15);
    var_seg12_008a.Print "";
    var_seg12_008a.Print Format$((global_004a.prop_11 / 1440), "###.00")
    var_seg12_008a.Print "Image width"  ' @0x7e4
    var_seg12_008a.Print Tab(15);
    var_seg12_008a.Print "";
    var_seg12_008a.Print Format$((global_0068.prop_03.prop_18 / var_seg12_001a), "###.00")
    var_seg12_008a.Print "Image height"  ' @0x834
    var_seg12_008a.Print Tab(15);
    var_seg12_008a.Print "";
    var_seg12_008a.Print Format$((global_0068.prop_03.prop_19 / var_seg12_001a), "###.00")
    local_008e = UCase$(Right$(global_0068.prop_03.prop_17, 3))  ' @0x886
    If (((local_008e = "TIF") Or (local_008e = "DCX"))) Then  ' @0x8ac
        var_seg12_005a((0)).method_12()  ' @0x8dc；method_12 推定 Clear（Tier B 名稱）
        var_seg12_005a(1).method_12()  ' @0x900；method_12 推定 Clear（Tier B 名稱）
        For var_seg12_0092 = 1 To global_0068.prop_03.prop_43  ' @0x924
            var_seg12_005a((0)).method_2(local_0092)  ' @0x940；method_2 推定 AddItem（Tier B 名稱）
            var_seg12_005a(1).method_2(local_0092)  ' @0x96e；method_2 推定 AddItem（Tier B 名稱）
        Next var_seg12_0092  ' @0x99c
        var_seg12_005a((0)).prop_14 = global_0068.prop_03.prop_44  ' @0x9a8
        var_seg12_005a(1).prop_14 = global_0068.prop_03.prop_44  ' @0x9c4
        var_seg12_0098.prop_0a = -1  ' @0x9e0
    Else
        var_seg12_005a((0)).method_2("1")  ' @0x9f4；method_2 推定 AddItem（Tier B 名稱）
        var_seg12_005a(1).method_2("1")  ' @0xa26；method_2 推定 AddItem（Tier B 名稱）
        var_seg12_005a((0)).prop_14 = (0)  ' @0xa58
        var_seg12_005a(1).prop_14 = (0)  ' @0xa6c
        var_seg12_0098.prop_0a = (0)  ' @0xa80
    End If
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_004a.prop_12 = 1  ' @0xa9a
    var_seg12_001a = global_0068.prop_03.prop_30  ' @0xaa8
    If ((var_seg12_001a = 0)) Then  ' @0xabc
        var_seg12_001a = 300
    End If
    var_seg12_0084.method_2("25")  ' @0xad2；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.method_2("50")  ' @0xb00；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.method_2("75")  ' @0xb2e；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.method_2("100")  ' @0xb5c；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.method_2("150")  ' @0xb8a；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.method_2("200")  ' @0xbb8；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.method_2("300")  ' @0xbe6；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.method_2("400")  ' @0xc14；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.method_2("500")  ' @0xc42；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0084.prop_14 = 3  ' @0xc70
End Sub

Sub OffsetX_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg12_0044.prop_19 = (0)  ' @0xc86
    var_seg12_0044.prop_1a = Len(var_seg12_0044)  ' @0xc94
End Sub

Sub OffsetX_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((LTrim$(var_seg12_0044) <> "")) Then  ' @0xcb0
        If ((Not (var_seg12_0044 <> 0))) Then  ' @0xcd0
            MsgBox "Invalid number", 0, -1  ' @0xcde
            var_seg12_0044.method_19()  ' @0xcfe
        End If
    End If
End Sub

Sub OffsetY_GotFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 3）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg12_004e.prop_19 = (0)  ' @0xd32
    var_seg12_004e.prop_1a = Len(var_seg12_004e)  ' @0xd40
End Sub

Sub OffsetY_LostFocus()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 10）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((LTrim$(var_seg12_004e) <> "")) Then  ' @0xd5c
        If ((Not (var_seg12_004e <> 0))) Then  ' @0xd7c
            MsgBox "Invalid number", 0, -1  ' @0xd8a
            var_seg12_004e.method_19()  ' @0xdaa
        End If
    End If
End Sub

Sub Optbox_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg12_007e.prop_13 = 1)) Then  ' @0xdde
        var_seg12_0084.prop_08 = (0)  ' @0xdf2
    Else
        var_seg12_0084.prop_08 = -1  ' @0xe06
    End If
End Sub

Sub optOffset_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg12_0054 = 1)) Then  ' @0xe20
        var_seg12_0044 = ""  ' @0xe30
        var_seg12_004e = ""  ' @0xe42
        var_seg12_0044.prop_08 = (0)  ' @0xe54
        var_seg12_004e.prop_08 = (0)  ' @0xe62
    Else
        var_seg12_0044 = (0)  ' @0xe76
        var_seg12_004e = (0)  ' @0xe80
        var_seg12_0044.prop_08 = -1  ' @0xe8a
        var_seg12_004e.prop_08 = -1  ' @0xe98
        var_seg12_0044.method_19()  ' @0xea6
    End If
End Sub

Sub frmPrint_Proc11(arg1 As Variant)  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7（kind/回傳/參數數證實；參數型別/ByVal-ByRef 未解，Variant 推定）；w7 為引數框 word 數，參數數未證實（推定）
    var_seg12_0084.prop_08 = (0)  ' @0xed0
End Sub

