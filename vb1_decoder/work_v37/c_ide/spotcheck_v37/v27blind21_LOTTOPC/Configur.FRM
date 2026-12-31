VERSION 2.00
Begin Form Configure
   BackColor       =   &H00808080&
   BorderStyle     =   3
   Caption         =   "Configure Lotto PC Settings"
   ControlBox      =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "Courier"
   FontSize        =   12
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   6480
   Left            =   2715
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   3705
   Width           =   7755
   Begin CheckBox Defaultcheck
      BackColor       =   &H00808080&
      Caption         =   "Default (startup)"
      ForeColor       =   &H00000000&
      Height          =   285
      Left            =   5130
      TabIndex        =   8
      Top             =   3060
      Width           =   1755
   End
   Begin CommandButton Changebutton
      Caption         =   "Change"
      Height          =   405
      Left            =   6810
      TabIndex        =   11
      Top             =   4290
      Width           =   795
   End
   Begin CommandButton Removebutton
      Caption         =   "Remove"
      Height          =   405
      Left            =   6810
      TabIndex        =   12
      Top             =   4800
      Width           =   795
   End
   Begin CommandButton Addbutton
      Caption         =   "Add"
      Height          =   405
      Left            =   6810
      TabIndex        =   10
      Top             =   3810
      Width           =   795
   End
   Begin TextBox Text3
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   375
      Left            =   2910
      MaxLength       =   15
      TabIndex        =   4
      Top             =   3030
      Width           =   1875
   End
   Begin CommandButton Donebutton
      Caption         =   "Done"
      Height          =   405
      Left            =   6810
      TabIndex        =   14
      Top             =   5730
      Width           =   795
   End
   Begin ListBox List1
      BackColor       =   &H00FFFFFF&
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   2175
      Left            =   60
      TabIndex        =   9
      Top             =   4005
      Width           =   6615
   End
   Begin CheckBox RepeatsCheck
      BackColor       =   &H00808080&
      Caption         =   "Repeats Allowed"
      ForeColor       =   &H00000000&
      Height          =   225
      Left            =   810
      TabIndex        =   3
      Top             =   2610
      Width           =   1875
   End
   Begin CommandButton Savebutton
      Caption         =   "Save"
      Height          =   405
      Left            =   6810
      TabIndex        =   13
      Top             =   5250
      Width           =   795
   End
   Begin TextBox Text2
      BackColor       =   &H00808080&
      Enabled         =   0   'False
      ForeColor       =   &H00000000&
      Height          =   375
      Left            =   6360
      MaxLength       =   2
      TabIndex        =   6
      Top             =   1740
      Width           =   495
   End
   Begin CheckBox PBcheck
      BackColor       =   &H00808080&
      Caption         =   "Powerball Option"
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   5070
      TabIndex        =   5
      Top             =   1320
      Width           =   1965
   End
   Begin HScrollBar HScroll2
      Enabled         =   0   'False
      Height          =   285
      LargeChange     =   2
      Left            =   4860
      Max             =   99
      Min             =   10
      TabIndex        =   7
      Top             =   2250
      Value           =   10
      Width           =   2325
   End
   Begin HScrollBar HScroll1
      Height          =   285
      LargeChange     =   2
      Left            =   510
      Max             =   99
      Min             =   9
      TabIndex        =   2
      Top             =   2250
      Value           =   54
      Width           =   2325
   End
   Begin TextBox Text1
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   375
      HideSelection   =   0   'False
      Left            =   2040
      MaxLength       =   2
      TabIndex        =   1
      Text            =   "54"
      Top             =   1740
      Width           =   465
   End
   Begin Frame Frame1
      BackColor       =   &H00808080&
      Caption         =   "Picks per Line"
      ForeColor       =   &H00000000&
      Height          =   1065
      Left            =   480
      TabIndex        =   16
      Top             =   150
      Width           =   6675
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Seven"
         ForeColor       =   &H00000000&
         Height          =   315
         Index           =   7
         Left            =   5100
         TabIndex        =   19
         Top             =   330
         Width           =   885
      End
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Six"
         ForeColor       =   &H00000000&
         Height          =   315
         Index           =   6
         Left            =   3000
         TabIndex        =   18
         Top             =   630
         Value           =   -1   'True
         Width           =   915
      End
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Five"
         ForeColor       =   &H00000000&
         Height          =   315
         Index           =   5
         Left            =   3000
         TabIndex        =   17
         Top             =   330
         Width           =   1155
      End
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Four"
         ForeColor       =   &H00000000&
         Height          =   285
         Index           =   4
         Left            =   630
         TabIndex        =   15
         Top             =   630
         Width           =   1125
      End
      Begin OptionButton Option1
         BackColor       =   &H00808080&
         Caption         =   "Three"
         ForeColor       =   &H00000000&
         Height          =   225
         Index           =   3
         Left            =   630
         TabIndex        =   0
         Top             =   330
         Width           =   1125
      End
   End
   Begin Label Label3
      BackColor       =   &H00808080&
      Caption         =   "Name (15 char max) :"
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   990
      TabIndex        =   24
      Top             =   3090
      Width           =   1935
   End
   Begin Label Label1
      BackColor       =   &H00808080&
      Caption         =   " Name         #Picks  High# PB Repeats Default"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   285
      Left            =   90
      TabIndex        =   23
      Top             =   3690
      Width           =   7185
   End
   Begin Line Line2
      BorderColor     =   &H00000000&
      BorderWidth     =   2
      X1              =   0
      X2              =   7740
      Y1              =   3540
      Y2              =   3540
   End
   Begin Label PBlabel
      BackColor       =   &H00808080&
      Caption         =   "Range 1  -"
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   5160
      TabIndex        =   22
      Top             =   1770
      Width           =   1185
   End
   Begin Label Label2
      BackColor       =   &H00808080&
      Caption         =   "Main Selections"
      ForeColor       =   &H00000000&
      Height          =   285
      Left            =   990
      TabIndex        =   21
      Top             =   1350
      Width           =   1845
   End
   Begin Label MainLabel
      BackColor       =   &H00808080&
      Caption         =   "Range 1  -"
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   840
      TabIndex        =   20
      Top             =   1770
      Width           =   1215
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Configure] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Configure] [event-tail] ff23 000000000000000000000000d1110000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Configure] [no-picture] Icon sentinel len=-1 (not set at design time)
' [Configure] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Defaultcheck] [event-tail] ff0  (raw, not a design property)
' [Changebutton] [event-tail] ff8 f1100000000000000000000000000000 (raw, not a design property)
' [Removebutton] [event-tail] ff8 21130000000000000000000000000000 (raw, not a design property)
' [Addbutton] [event-tail] ff8 b9100000000000000000000000000000 (raw, not a design property)
' [Text3] [event-tail] ff0  (raw, not a design property)
' [Donebutton] [event-tail] ff8 99110000000000000000000000000000 (raw, not a design property)
' [List1] [event-tail] ff12 b11200000000000000000000000000000000000000000000 (raw, not a design property)
' [RepeatsCheck] [event-tail] ff0  (raw, not a design property)
' [Savebutton] [event-tail] ff8 59130000000000000000000000000000 (raw, not a design property)
' [Text2] [event-tail] ff12 c91300000000000000000000000000000000000000000000 (raw, not a design property)
' [PBcheck] [event-tail] ff8 e9120000000000000000000000000000 (raw, not a design property)
' [HScroll2] [event-tail] ff9 791200000000000000000000000000000000 (raw, not a design property)
' [HScroll1] [event-tail] ff9 411200000000000000000000000000000000 (raw, not a design property)
' [Text1] [event-tail] ff12 911300000000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Option1] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Line2] [event-tail] ff0  (raw, not a design property)
' [Line2] [duplicate-suppressed] X1 = 0   ' [inferred: line endpoints] (same property already emitted)
' [PBlabel] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [MainLabel] [event-tail] ff0  (raw, not a design property)

Sub Addbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0020.prop_12 > 9)) Then  ' @0x2
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        Call Configure_Proc6()  ' @0x1a
        If ((var_seg9_001a = "")) Then  ' @0x22
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            local_0020.method_2(var_seg9_001a)  ' @0x3c；method_2 推定 AddItem（Tier B 名稱）
            local_0026.prop_0b = ""  ' @0x62
            local_002c.prop_13 = 0  ' @0x78
            global_0032.prop_0b = 0  ' @0x86
            global_0032.prop_0f = 0  ' @0x98
            global_0032.prop_0a = 0  ' @0xaa
            local_0026.method_19()  ' @0xbc
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Changebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0034 = local_0020.prop_13  ' @0xe2
    If ((local_0034 = (-1))) Then  ' @0xf0
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        Call Configure_Proc6()  ' @0x106
        local_0020.prop_14(local_0034) = var_seg9_001a  ' @0x10e
        local_0026.prop_0b = ""  ' @0x124
        local_0026.method_19()  ' @0x13a
        local_0020.prop_13 = (-1)  ' @0x158
        local_002c.prop_13 = 0  ' @0x168
        global_0032.prop_0b = 0  ' @0x176
        local_003a.prop_08 = 0  ' @0x188
        global_0032.prop_0a = 0  ' @0x196
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Configure_Proc2()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
End Sub

Sub Configure_Proc3()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
End Sub

Sub Donebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0032.prop_09 = 0  ' @0x1c0
    global_0040.prop_09 = -1  ' @0x1ce
    global_0032.prop_2e = 0  ' @0x1dc
    global_0032.method_vt30()  ' @0x1ea；vtable offset 0x30 method，名稱未定
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0042 = 0)) Then  ' @0x1fa
        frame_words.method_21(((global_0048.prop_02 - global_0032.prop_07) / 2), ((global_0048.prop_03 - global_0032.prop_08) / 2))  ' @0x20a；method_21 推定 Move（Tier B 名稱）
    End If
    If (((global_0048.prop_02 = 9600) And (global_0048.prop_03 = 7000))) Then  ' @0x262
        local_0020.prop_0d = 0  ' @0x28a
        local_004c.prop_0e = 0  ' @0x298
    End If
    For local_0050 = 1 To Val(var_seg9_0054(0))  ' @0x2aa
        local_0020.method_2(var_seg9_0054(local_0050))  ' @0x2c6；method_2 推定 AddItem（Tier B 名稱）
    Next local_0050  ' @0x2f4
    local_005c.prop_19 = 2  ' @0x300
End Sub

Sub Configure_Proc6()  ' 推定（模組+序號；原名不在 exe 內）
' 簽名：程序描述子 w6/w7
    var_seg9_001a = ""  ' @0x316
    If ((Len(local_0026.prop_0b) = 0)) Then  ' @0x326
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_0060 = Len(local_0026.prop_0b)  ' @0x344
        If ((local_0060 > 15)) Then  ' @0x358
            local_0026.prop_0b = Left$(local_0026.prop_0b, 15)
        End If
        global_0064 = local_0026.prop_0b  ' @0x386
        If ((local_0060 < 15)) Then  ' @0x396
            global_0064 = (global_0064 & Space$((15 - local_0060)))
        End If
        For local_0060 = 3 To 7  ' @0x3c2
            If ((var_seg9_0068(local_0060).prop_13 = -1)) Then  ' @0x3d6
                global_006c = local_0060
            End If
        Next local_0060  ' @0x3fa
        global_0064 = (((global_0064 & "  ") & global_006c) & "     ")  ' @0x406
        If ((Len(local_005c.prop_0b) < 2)) Then  ' @0x434
            global_0064 = (global_0064 & " ")
        End If
        global_0064 = ((global_0064 + local_005c.prop_0b) + "   ")  ' @0x462
        If ((local_0070.prop_13 = 1)) Then  ' @0x48a
            global_0064 = (global_0064 + local_003a.prop_0b)  ' @0x49e
        Else
            global_0064 = (global_0064 & "  ")  ' @0x4bc
        End If
        global_0064 = (global_0064 & "    ")  ' @0x4d8
        If ((local_0076.prop_13 = 1)) Then  ' @0x4f2
            global_0064 = (global_0064 & "Y    ")  ' @0x506
        Else
            global_0064 = (global_0064 & "N    ")  ' @0x526
        End If
        If ((local_002c.prop_13 = 1)) Then  ' @0x544
            global_0064 = (global_0064 & "  Y")
        End If
        var_seg9_001a = global_0064  ' @0x56e
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub HScroll1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（HScrollBar（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_005c.prop_0b = local_007c.prop_0e  ' @0x580
    If ((local_007c.prop_0e = 9)) Then  ' @0x596
        local_0082.prop_00 = "Range 0  -"  ' @0x5aa
    Else
        local_0082.prop_00 = "Range 1  -"  ' @0x5d0
    End If
End Sub

Sub HScroll2_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（HScrollBar（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_003a.prop_0b = local_0088.prop_0e  ' @0x5fc
End Sub

Sub List1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_008c = local_0020.prop_13  ' @0x61a
    If ((local_008c = (-1))) Then  ' @0x628
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        global_0090 = local_0020.prop_14(local_008c)  ' @0x63e
        local_0026.prop_0b = RTrim$(Left$(global_0090, 15))  ' @0x654
        var_seg9_0068(Val(Mid$(global_0090, 18, 1))).prop_13 = 1  ' @0x66e
        local_005c.prop_0b = Mid$(global_0090, 24, 2)  ' @0x692
        If ((Val(Mid$(global_0090, 29, 2)) > single_const#)) Then  ' @0x6ae
            local_003a.prop_08 = -1  ' @0x6cc
            local_003a.prop_0b = Mid$(global_0090, 29, 2)  ' @0x6da
            local_0070.prop_13 = 1  ' @0x6f6
            local_0088.prop_06 = -1  ' @0x704
            local_0088.prop_0e = Val(local_003a.prop_0b)  ' @0x712
        Else
            local_003a.prop_0b = ""  ' @0x730
            local_003a.prop_08 = 0  ' @0x746
            local_0070.prop_13 = 0  ' @0x754
            local_0088.prop_06 = 0  ' @0x762
        End If
        If ((Mid$(global_0090, 35, 1) = "Y")) Then  ' @0x774
            local_0076.prop_13 = 1  ' @0x796
        Else
            local_0076.prop_13 = 0  ' @0x7aa
        End If
        If ((Len(global_0090) > 40)) Then  ' @0x7bc
            local_002c.prop_13 = 1  ' @0x7d2
        Else
            local_002c.prop_13 = 0  ' @0x7e6
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub PBcheck_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CheckBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0070.prop_13 = 1)) Then  ' @0x800
        local_003a.prop_08 = -1  ' @0x814
        local_0088.prop_06 = -1  ' @0x822
        local_0092 = 1  ' @0x830
        If (((global_0096 < 10) And (Val(local_005c.prop_0b) > single_const#))) Then  ' @0x83a
            local_0088.prop_0e = Val(local_005c.prop_0b)
        End If
        local_003a.prop_0b = local_0088.prop_0e  ' @0x872
    Else
        local_003a.prop_08 = 0  ' @0x88e
        local_0088.prop_06 = 0  ' @0x89c
        local_003a.prop_0b = ""  ' @0x8aa
        local_0092 = 0  ' @0x8c0
    End If
End Sub

Sub Removebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0098 = local_0020.prop_13  ' @0x8d6
    If ((local_0098 = (-1))) Then  ' @0x8e4
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        local_002c.prop_13 = 0  ' @0x8fa
        local_0020.method_3(local_0098)  ' @0x908；method_3 推定 RemoveItem（Tier B 名稱）
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Savebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0020.prop_12 = 0)) Then  ' @0x936
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        If ((Val(var_seg9_0054(0)) >= 1#)) Then  ' @0x94e
            local_009c = Val(var_seg9_0054(0))  ' @0x964
            For local_00a0 = 1 To local_009c  ' @0x976
                ctl_59(local_00a0).method_vt30()  ' @0x98a；vtable offset 0x30 method，名稱未定
            Next local_00a0  ' @0x99c
        End If
        var_seg9_0054(0) = local_0020.prop_12  ' @0x9ac
        For local_00a0 = 1 To local_0020.prop_12  ' @0x9c0
            var_seg9_0054(local_00a0) = local_0020.prop_14((local_00a0 - 1))  ' @0x9d8
        Next local_00a0  ' @0x9fc
        For local_009c = 1 To local_0020.prop_12  ' @0xa08
            ctl_59(local_009c).method_vt2c()  ' @0xa20
            ctl_59(local_009c).prop_03 = Left$(var_seg9_0054(local_009c), 15)  ' @0xa32
        Next local_009c  ' @0xa5c
        Call seg4_Proc0()  ' @0xa68
        global_00a4 = (global_00a4 & "Lottopc.ini")  ' @0xa70
        On Error GoTo @0xb80  ' @0xa90
        local_00a6 = FreeFile()  ' @0xa96
        Open global_00a4 For mode_2 As #local_00a6  ' @0xaa0
        print_file.Print var_seg9_0054(0)  ' @0xab2
        For local_009c = 1 To Val(var_seg9_0054(0))  ' @0xacc
            print_file.Print var_seg9_0054(local_009c)  ' @0xae8
        Next local_009c  ' @0xb06
        Close #local_00a6  ' @0xb12
        global_00aa = "Custom Settings have been saved to disk"  ' @0xb20
        MsgBox global_00aa, 0, "Lotto PC Setup"  ' @0xb56
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0xb7a
        Close #local_00a6  ' @0xb88
        global_00aa = "Unable to save settings to disk"  ' @0xb96
        MsgBox global_00aa, 48, "Lotto PC Setup"  ' @0xbc4
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Text1_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Val(local_005c.prop_0b) > 99)) Then  ' @0xbfe
        local_005c.prop_0b = "99"
    End If
    If (((Val(local_005c.prop_0b) > single_const#) And (Val(local_005c.prop_0b) < 100))) Then  ' @0xc30
        local_007c.prop_0e = Val(local_005c.prop_0b)
    End If
End Sub

Sub Text2_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Val(local_003a.prop_0b) > 99)) Then  ' @0xc7e
        local_003a.prop_0b = "99"
    End If
    If (((Val(local_003a.prop_0b) > single_const#) And (Val(local_003a.prop_0b) < 100))) Then  ' @0xcb0
        local_0088.prop_0e = Val(local_003a.prop_0b)
    End If
End Sub

