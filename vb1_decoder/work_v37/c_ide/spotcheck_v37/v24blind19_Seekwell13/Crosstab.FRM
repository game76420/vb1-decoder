VERSION 2.00
Begin Form Crosstabform
   BackColor       =   &H00C0C0C0&
   Caption         =   "CrossTab"
   ClientHeight    =   5745
   ClientLeft      =   1410
   ClientTop       =   2040
   ClientWidth     =   6255
   Height          =   5745
   HelpContextID   =   1401
   Left            =   1410
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Top             =   2040
   Width           =   6255
   Begin CommandButton Cancelbutton
      Caption         =   "&Close"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   615
      Left            =   5040
      TabIndex        =   15
      Top             =   120
      Width           =   915
   End
   Begin CommandButton OKbutton
      Caption         =   "&OK"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   615
      Left            =   4080
      TabIndex        =   14
      Top             =   120
      Width           =   915
   End
   Begin ListBox Formatlist
      Height          =   1785
      Left            =   4200
      TabIndex        =   12
      Top             =   3780
      Width           =   1815
   End
   Begin ListBox Sortlist
      Height          =   1785
      Left            =   2220
      TabIndex        =   10
      Top             =   3780
      Width           =   1815
   End
   Begin TextBox Productbox
      BackColor       =   &H00C0C0C0&
      Height          =   288
      Left            =   420
      TabIndex        =   8
      Top             =   360
      Visible         =   0   'False
      Width           =   2772
   End
   Begin ListBox Grouplist
      Height          =   1785
      Left            =   240
      TabIndex        =   5
      Top             =   1440
      Width           =   1815
   End
   Begin ListBox Volumelist
      Height          =   1785
      Left            =   4200
      TabIndex        =   3
      Top             =   1440
      Width           =   1815
   End
   Begin ListBox Agrlist
      Height          =   1785
      Left            =   240
      TabIndex        =   1
      Top             =   3780
      Width           =   1815
   End
   Begin ListBox Productlist
      Height          =   1785
      Left            =   2220
      TabIndex        =   0
      Top             =   1440
      Width           =   1815
   End
   Begin Label Label7
      BackStyle       =   0
      Caption         =   "Format"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      Height          =   315
      Left            =   4260
      TabIndex        =   13
      Top             =   3300
      Width           =   1275
   End
   Begin Label Label6
      BackStyle       =   0
      Caption         =   "Sort"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      Height          =   315
      Left            =   2220
      TabIndex        =   11
      Top             =   3300
      Width           =   1275
   End
   Begin Label Label5
      BackColor       =   &H00C0C0C0&
      Caption         =   "Pivot (for advanced use)"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   252
      Left            =   420
      TabIndex        =   9
      Top             =   120
      Visible         =   0   'False
      Width           =   2292
   End
   Begin Label Label4
      BackColor       =   &H00C0C0C0&
      Caption         =   "Aggregates (Summaries)"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      Height          =   435
      Left            =   240
      TabIndex        =   2
      Top             =   3300
      Width           =   1695
   End
   Begin Label Label3
      BackColor       =   &H00C0C0C0&
      Caption         =   "Data"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      Height          =   315
      Left            =   4200
      TabIndex        =   4
      Top             =   960
      Width           =   795
   End
   Begin Label Label2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Horizontal Axis (X) Product"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      Height          =   435
      Left            =   2220
      TabIndex        =   7
      Top             =   960
      Width           =   1695
   End
   Begin Label Label1
      BackStyle       =   0
      Caption         =   "Vertical Axis (Y) Group"
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   -1
      Height          =   435
      Left            =   240
      TabIndex        =   6
      Top             =   960
      Width           =   1515
   End
   Begin Menu helpmenu
      Caption         =   "&Help"
      Begin Menu helsubmenu
         Caption         =   "Online &Help"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Crosstabform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Crosstabform] [event-tail] ff23 000000000000000000000000111d000000000000d91c000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Crosstabform] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Crosstabform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Cancelbutton] [event-tail] ff11 a11c0000000000000000000000000000000000000000 (raw, not a design property)
' [OKbutton] [event-tail] ff11 f11d0000000000000000000000000000000000000000 (raw, not a design property)
' [Formatlist] [event-tail] ff12 491d00000000000000000000000000000000000000000000 (raw, not a design property)
' [Sortlist] [event-tail] ff12 611e00000000000000000000000000000000000000000000 (raw, not a design property)
' [Productbox] [event-tail] ff0  (raw, not a design property)
' [Grouplist] [event-tail] ff12 811d00000000000000000000000000000000000000000000 (raw, not a design property)
' [Volumelist] [event-tail] ff12 991e00000000000000000000000000000000000000000000 (raw, not a design property)
' [Agrlist] [event-tail] ff12 691c00000000000000000000000000000000000000000000 (raw, not a design property)
' [Productlist] [event-tail] ff12 291e00000000000000000000000000000000000000000000 (raw, not a design property)
' [Label7] [event-tail] ff0  (raw, not a design property)
' [Label6] [event-tail] ff0  (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [event-tail] ff0  (raw, not a design property)
' [helpmenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [helsubmenu] [event-tail] ff1 b91d (raw, not a design property)

Sub Agrlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg12_0020 = var_seg12_002a.prop_13  ' @0x2
End Sub

Sub Cancelbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x1a
    global_002e = 0  ' @0x20
    global_0030 = 1  ' @0x28
    global_0034.method_vt30()  ' @0x30；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Activate()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0038.ctl_8.prop_1c = 1  ' @0x40
    var_seg12_003c.method_12()  ' @0x52；method_12 推定 Clear（Tier B 名稱）
    var_seg12_0042.method_12()  ' @0x70；method_12 推定 Clear（Tier B 名稱）
    var_seg12_0048.method_12()  ' @0x8e；method_12 推定 Clear（Tier B 名稱）
    var_seg12_002a.method_12()  ' @0xac；method_12 推定 Clear（Tier B 名稱）
    For var_seg12_004c = 1 To (global_0038.ctl_8.prop_17 - 1)  ' @0xca
        global_0038.ctl_8.prop_1b = local_004c  ' @0xec
        local_0050 = global_0038.ctl_8  ' @0xfe
        If ((global_0038.ctl_8.prop_27 = (0))) Then  ' @0x10c
            local_0054 = InStr(local_0050, ".")  ' @0x124
            If ((local_0054 = (0))) Then  ' @0x13c
                local_0050 = (("[" & local_0050) & "]")  ' @0x14c
            Else
                local_0050 = (((("[" & Left$(local_0050, (local_0054 - 1))) & "].[") & Mid$(local_0050, (local_0054 + 1))) & "]")  ' @0x178
            End If
        End If
        local_0054 = InStr(UCase$(local_0050), "AS")  ' @0x1e4
        If ((local_0054 = (0))) Then  ' @0x206
            local_0058 = local_0050  ' @0x216
        Else
            local_0058 = Left$(local_0050, (local_0054 - 1))  ' @0x226
        End If
        var_seg12_003c.method_2(local_0050)  ' @0x248；method_2 推定 AddItem（Tier B 名稱）
        var_seg12_0042.method_2(local_0058)  ' @0x270；method_2 推定 AddItem（Tier B 名稱）
        var_seg12_0048.method_2(local_0058)  ' @0x298；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg12_004c  ' @0x2c0
    var_seg12_003c.prop_13 = var_seg12_001a  ' @0x2cc
    var_seg12_0042.prop_13 = var_seg12_001c  ' @0x2dc
    var_seg12_0048.prop_13 = var_seg12_001e  ' @0x2ec
    var_seg12_002a.prop_13 = var_seg12_0020  ' @0x2fc
    var_seg12_005e.prop_13 = var_seg12_0022  ' @0x30c
    var_seg12_0064.prop_13 = var_seg12_0024  ' @0x31c
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg12_0074 = ((global_006a.prop_03 - var_seg12_006e) / 2)  ' @0x334
    var_seg12_0080 = ((global_006a.prop_02 - var_seg12_007a) / 2)  ' @0x350
    var_seg12_0026 = 1  ' @0x36c
    var_seg12_005e.method_2("ASC")  ' @0x374；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_005e.method_2("DESC")  ' @0x3a2；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_005e.prop_13 = (0)  ' @0x3d2
    var_seg12_0064.method_2("(none)")  ' @0x3e0；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.method_2("Currency")  ' @0x412；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.method_2("Standard")  ' @0x446；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.method_2("Fixed")  ' @0x47a；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.method_2("#,##0.0000")  ' @0x4aa；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.method_2("#,##0.00")  ' @0x4e0；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.method_2("#,##0")  ' @0x514；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.method_2("Percent")  ' @0x544；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.method_2("Short Date")  ' @0x576；method_2 推定 AddItem（Tier B 名稱）
    var_seg12_0064.prop_13 = (0)  ' @0x5ac
    var_seg12_0026 = 0  ' @0x5ba
End Sub

Sub Formatlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg12_0026 = 1)) Then  ' @0x5ca
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg12_0024 = var_seg12_0064.prop_13  ' @0x5e2
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Grouplist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg12_001a = var_seg12_003c.prop_13  ' @0x5fa
End Sub

Sub helsubmenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    SendKeys "{F1}", 0  ' @0x612
End Sub

Sub OKbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg12_003c.prop_13 = var_seg12_0042.prop_13)) Then  ' @0x62e
        MsgBox "Group and Product cannot be the same.", 0, -1  ' @0x646
    ElseIf ((var_seg12_003c.prop_13 = var_seg12_0048.prop_13)) Then  ' @0x686
        MsgBox "Group and Data cannot be the same.", 0, -1  ' @0x69e
    ElseIf ((var_seg12_0042.prop_13 = var_seg12_0048.prop_13)) Then  ' @0x6dc
        MsgBox "Product and Data cannot be the same.", 0, -1  ' @0x6f4
    Else
        local_0084 = (((var_seg12_002a & "(") & var_seg12_0048) & ")")  ' @0x734
        local_0088 = var_seg12_003c  ' @0x760
        local_008c = InStr(UCase$(local_0088), "AS")  ' @0x76a
        If ((local_008c <> (0))) Then  ' @0x78c
            local_0090 = Left$(local_0088, (local_008c - 1))  ' @0x79c
        Else
            local_0090 = local_0088  ' @0x7c0
        End If
        local_0088 = (Chr$(9) & local_0088)  ' @0x7ce
        local_0090 = (Chr$(9) & local_0090)  ' @0x7e0
        local_009a = var_seg12_0096  ' @0x7f2
        global_009e = (((((((("TRANSFORM " & Chr$(13)) & Chr$(10)) & Chr$(9)) & local_0084) & Chr$(13)) & Chr$(10)) & "SELECT ") & local_0088)  ' @0x7fc
        global_00a0 = (((((((((((((((("GROUP BY " & Chr$(13)) & Chr$(10)) & local_0090) & Chr$(13)) & Chr$(10)) & "ORDER BY ") & Chr$(13)) & Chr$(10)) & local_0090) & " ") & var_seg12_005e) & Chr$(13)) & Chr$(10)) & "PIVOT ") & Chr$(9)) & local_009a)  ' @0x864
        global_00a2 = var_seg12_0064  ' @0x91e
        global_0034.method_16()  ' @0x928；method_16 推定 Hide（Tier B 名稱）
    End If
End Sub

Sub Productlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg12_0096 = var_seg12_0042  ' @0x94e
    var_seg12_001c = var_seg12_0042.prop_13  ' @0x958
End Sub

Sub Sortlist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((var_seg12_0026 = 1)) Then  ' @0x970
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        var_seg12_0022 = var_seg12_005e.prop_13  ' @0x988
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Volumelist_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0xfffe  ' @0x9a0
    var_seg12_001e = var_seg12_0048.prop_13  ' @0x9a6
    var_seg12_002a.method_12()  ' @0x9b6；method_12 推定 Clear（Tier B 名稱）
    local_00a8 = InStr(var_seg12_0048, ".")  ' @0x9d4
    If ((local_00a8 = (0))) Then  ' @0x9ec
        local_00ae = var_seg12_00ac  ' @0x9fc
        local_00b2 = var_seg12_0048  ' @0xa06
    Else
        local_00ae = Left$(var_seg12_0048, (local_00a8 - 1))  ' @0xa16
        local_00b2 = Mid$(var_seg12_0048, (local_00a8 + 1))  ' @0xa34
    End If
    var_seg12_0001.prop_07  ' partial @0xa56；堆疊殘留 1 個運算式（跨敘述延續或遺失未區分）；bare 殘留未被下一敘述消費，降 partial（第十一輪 D 誠實降級）
    Err = 0  ' @0xa6c
    local_00ba = var_seg12_00a6(local_00b2).prop_03  ' @0xa72
    If ((((local_00ba > 2) And (local_00ba < 8)) Or (Err <> 0))) Then  ' @0xa86
        var_seg12_002a.method_2("Sum")  ' @0xaae；method_2 推定 AddItem（Tier B 名稱）
        var_seg12_002a.method_2("Max")  ' @0xadc；method_2 推定 AddItem（Tier B 名稱）
        var_seg12_002a.method_2("Min")  ' @0xb0a；method_2 推定 AddItem（Tier B 名稱）
        var_seg12_002a.method_2("Avg")  ' @0xb38；method_2 推定 AddItem（Tier B 名稱）
        var_seg12_002a.method_2("Count")  ' @0xb66；method_2 推定 AddItem（Tier B 名稱）
    Else
        var_seg12_002a.method_2("Count")  ' @0xb9c；method_2 推定 AddItem（Tier B 名稱）
    End If
    If ((var_seg12_0020 = 0)) Then  ' @0xbd0
        var_seg12_002a.prop_13 = (0)  ' @0xbde
    End If
    var_seg12_002a.method_2("Avg")  ' @0xbf0
End Sub

