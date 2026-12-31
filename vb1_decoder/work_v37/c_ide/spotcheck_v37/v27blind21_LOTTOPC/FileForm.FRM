VERSION 2.00
Begin Form FileForm
   BackColor       =   &H00808080&
   BorderStyle     =   3
   Caption         =   "Open Lotto PC Record"
   ControlBox      =   0   'False
   Enabled         =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "System"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   ForeColor       =   &H00000000&
   Height          =   3105
   Left            =   4830
   LinkMode        =   1
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   5880
   Visible         =   0   'False
   Width           =   5640
   Begin CommandButton Command1
      Caption         =   "Create"
      Height          =   435
      Left            =   4320
      TabIndex        =   6
      Top             =   810
      Width           =   1125
   End
   Begin CommandButton cmdOk
      Caption         =   "Load"
      Height          =   420
      Left            =   4320
      TabIndex        =   5
      Top             =   150
      Width           =   1125
   End
   Begin TextBox txtFileName
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   375
      Left            =   240
      MaxLength       =   8
      TabIndex        =   1
      Top             =   360
      Width           =   1155
   End
   Begin CommandButton Donebutton
      Cancel          =   -1   'True
      Caption         =   "Done"
      Height          =   420
      Left            =   4320
      TabIndex        =   7
      Top             =   1470
      Width           =   1125
   End
   Begin FileListBox filFiles
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   1395
      Left            =   240
      Pattern         =   "*.txt"
      TabIndex        =   2
      Top             =   840
      Width           =   1620
   End
   Begin DirListBox dirDirs
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   1425
      Left            =   2040
      TabIndex        =   3
      Top             =   840
      Width           =   2100
   End
   Begin ComboBox cboFiletype
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   300
      Left            =   240
      Style           =   2
      TabIndex        =   13
      TabStop         =   0   'False
      Text            =   ""
      Top             =   2640
      Width           =   1965
   End
   Begin DriveListBox drvDrives
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   315
      Left            =   2340
      TabIndex        =   4
      Top             =   2640
      Width           =   2115
   End
   Begin Label Label2
      BackColor       =   &H00808080&
      Caption         =   ".Lpc"
      ForeColor       =   &H00000000&
      Height          =   285
      Left            =   1470
      TabIndex        =   13
      Top             =   420
      Width           =   465
   End
   Begin Label Label1
      BackColor       =   &H00808080&
      Caption         =   "List Files of &Type:"
      ForeColor       =   &H00000000&
      Height          =   255
      Left            =   240
      TabIndex        =   12
      Top             =   2400
      Width           =   1935
   End
   Begin Label lblFileName
      BackColor       =   &H00808080&
      Caption         =   "File &Name:"
      ForeColor       =   &H00000000&
      Height          =   240
      Left            =   240
      TabIndex        =   0
      Top             =   120
      Width           =   1200
   End
   Begin Label lblDirectories
      BackColor       =   &H00808080&
      Caption         =   "&Directories:"
      ForeColor       =   &H00000000&
      Height          =   240
      Left            =   2040
      TabIndex        =   8
      Top             =   150
      Width           =   1200
   End
   Begin Label lblCurrentDir
      BackColor       =   &H00808080&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00000000&
      Height          =   225
      Left            =   2040
      TabIndex        =   9
      Top             =   480
      Width           =   2085
   End
   Begin Label lblDrives
      BackColor       =   &H00808080&
      Caption         =   "Dri&ves:"
      ForeColor       =   &H00000000&
      Height          =   255
      Left            =   2340
      TabIndex        =   10
      Top             =   2400
      Width           =   765
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [FileForm] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [FileForm] [event-tail] ff23 00000000000000000000000001180000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [FileForm] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command1] [event-tail] ff8 41160000000000000000000000000000 (raw, not a design property)
' [cmdOk] [event-tail] ff8 09160000000000000000000000000000 (raw, not a design property)
' [txtFileName] [event-tail] ff12 391800000000000000000000000000000000000000000000 (raw, not a design property)
' [Donebutton] [event-tail] ff8 b1160000000000000000000000000000 (raw, not a design property)
' [filFiles] [event-tail] ff14 2117591700000000000000000000000000000000000000009117c917 (raw, not a design property)
' [dirDirs] [event-tail] ff12 791600000000000000000000000000000000000000000000 (raw, not a design property)
' [cboFiletype] [event-tail] ff11 0000d115000000000000000000000000000000000000 (raw, not a design property)
' [drvDrives] [event-tail] ff8 e9160000000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [lblFileName] [event-tail] ff0  (raw, not a design property)
' [lblDirectories] [event-tail] ff0  (raw, not a design property)
' [lblCurrentDir] [event-tail] ff0  (raw, not a design property)
' [lblDrives] [event-tail] ff0  (raw, not a design property)

Sub cboFiletype_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ComboBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_001a = "*.Lpc"  ' @0x2
    local_0020.prop_0d = local_001a  ' @0x18
    local_0020.method_4()  ' @0x26
End Sub

Sub cmdOk_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Len(local_0026.prop_0b) < 1)) Then  ' @0x4c
        End  ' @0x66；END_STMT 渲染 End（handler 推測，第二十二輪 D）
    Else
        For local_002a = 0 To local_0020.prop_14  ' @0x74
            local_002e = (Len(local_0020.prop_16(local_002a)) - 4)  ' @0x8c
            If ((local_002e < 1)) Then  ' @0xae
                local_002e = 1
            End If
            global_0032 = UCase$(local_0020.prop_16(local_002a))  ' @0xc6
            If ((Left$(global_0032, local_002e) = UCase$(local_0026.prop_0b))) Then  ' @0xde
                local_0034 = 1
            End If
        Next local_002a  ' @0x106
        If ((local_0034 = 0)) Then  ' @0x112
            MsgBox "File not in Load path", 48, "Lotto PC"
        Else
            On Error GoTo @0x224  ' @0x15e
            local_0038 = FreeFile()  ' @0x164
            global_003c = (local_0026.prop_0b + ".Lpc")  ' @0x16e
            Open global_003c For mode_1 As #local_0038  ' @0x190
            Input #file, var_seg11_003e  ' @0x1a2
            If ((global_003e > 9)) Then  ' @0x1b6
                local_0040 = 1
            End If
            For local_002a = (0 + local_0040) To global_003e  ' @0x1cc
                Input #file, var_seg11_0044(local_002a)  ' @0x1e8
            Next local_002a  ' @0x204
            Close #local_0038  ' @0x210
            GoTo @0x292  ' 保留標籤：target_mid_stmt；@0x21e
            global_003e = 0  ' @0x22e
            global_003c = ""  ' @0x236
            Close  ' @0x246
            MsgBox "Error Loading Lotto Record File", 48, "Lotto PC"  ' @0x24c
            Resume Next  ' @0x28e
            global_004c.prop_09 = -1  ' @0x29a
            global_0050.prop_09 = 0  ' @0x2a8
            global_0050.prop_2e = 0  ' @0x2b6
            lblDrives(2).prop_0f = 0  ' @0x2c4
            global_0050.method_vt30()  ' @0x2dc；vtable offset 0x30 method，名稱未定
        End If
    End If
End Sub

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((Len(local_0026.prop_0b) < 1)) Then  ' @0x2ec
        GoTo Label_end  ' 空 Then 本體（原 GoTo join）
    Else
        If ((local_0020.prop_14 > 0)) Then  ' @0x30a
            For local_0052 = 0 To local_0020.prop_14  ' @0x31e
                global_0056 = local_0020.prop_16(local_0052)  ' @0x336
                local_0058 = (Len(local_0020.prop_16(local_0052)) - 4)  ' @0x34c
                If ((local_0058 > 0)) Then  ' @0x36c
                    global_0056 = Left$(global_0056, local_0058)
                End If
                If ((UCase$(global_0056) = UCase$(local_0026.prop_0b))) Then  ' @0x38c
                    local_005c = 1
                End If
            Next local_0052  ' @0x3ae
        End If
        If ((local_005c = 1)) Then  ' @0x3be
            global_0060 = "Can't Create Record - File already exists"  ' @0x3ce
            global_0062 = "Error"  ' @0x406
            MsgBox global_0060, 48, global_0062  ' @0x41a
        Else
            global_0060 = "Enter High number of Lottery Range (9 - 99)"  ' @0x434
            global_0062 = "Lotto PC Record"  ' @0x46e
            local_0064 = InputBox(global_0060, global_0062, -1)  ' @0x48c
            If (((Val(local_0064) < single_const#) Or (Val(local_0064) > 99))) Then  ' @0x4a2
                GoTo Label_end  ' 空 Then 本體（原 GoTo join）
            Else
                On Error GoTo @0x606  ' @0x4d2
                local_0068 = FreeFile()  ' @0x4d8
                global_006c = (local_0026.prop_0b + ".Lpc")  ' @0x4e2
                local_006e = Val(local_0064)  ' @0x504
                Open global_006c For mode_2 As #local_0068  ' @0x514
                print_file.Print local_006e  ' @0x526
                local_0072 = 0  ' @0x53e
                If ((local_006e = 9)) Then  ' @0x548
                    local_006e = 10
                End If
                For local_0052 = 1 To local_006e  ' @0x560
                    print_file.Print local_0072  ' @0x574
                Next local_0052  ' @0x58c
                Close #local_0068  ' @0x598
                MsgBox "Record File Created", 0, "Lotto PC"  ' @0x5a6
                local_0020.method_4()  ' @0x5da
                Call cmdOk_Click()  ' @0x5f8
                GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x600
                MsgBox "Error Creating File, Check File Name - Write protect etc..", 48, "Error"  ' @0x60e
                Close  ' @0x668
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub dirDirs_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0020.prop_0c = local_0078.prop_0c  ' @0x682
    local_007e.prop_00 = local_0078.prop_0c  ' @0x694
    ChDir local_0078.prop_0c  ' @0x6a6
End Sub

Sub Donebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_0050.prop_02 = local_0082  ' @0x6bc
    global_004c.prop_09 = -1  ' @0x6ce
    global_0050.prop_09 = 0  ' @0x6dc
    global_0050.prop_2e = 0  ' @0x6ea
    lblDrives(2).prop_0f = 0  ' @0x6f8
    global_0050.method_vt30()  ' @0x710；vtable offset 0x30 method，名稱未定
End Sub

Sub drvDrives_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x74e  ' @0x720
    local_0078.prop_0c = local_0088.prop_0c  ' @0x726
    ChDrive local_0088.prop_0c  ' @0x738
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x748
    End  ' @0x756；END_STMT 渲染 End（handler 推測，第二十二輪 D）
    If (((Err = 68) Or (Err = 71))) Then  ' @0x75a
        global_008c = (("Errr #" & Str$(Err)) & "  No Floppy in Drive!")  ' @0x772；Str$（dispatch id45）
        MsgBox global_008c, 48, -1  ' @0x7ae
    Else
        global_008c = ("Error #" & Str$(Err))  ' @0x7c2；Str$（dispatch id45）
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub filFiles_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0026.prop_0b = Left$(local_0020.prop_0e, (Len(local_0020.prop_0e) - 4))  ' @0x7f6
End Sub

Sub filFiles_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call cmdOk_Click()  ' @0x82c
End Sub

Sub filFiles_PathChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0078.prop_0c = local_0020.prop_0c  ' @0x83c
    local_0088.prop_0c = local_0020.prop_0c  ' @0x84e
End Sub

Sub filFiles_PatternChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x880  ' @0x868
    local_0078.prop_0c = local_0020.prop_0c  ' @0x86e
    Resume Next  ' @0x888
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_008e = 0)) Then  ' @0x894
        frame_words.method_21(((global_0094.prop_02 - global_0050.prop_07) / 2), ((global_0094.prop_03 - global_0050.prop_08) / 2))  ' @0x8a4；method_21 推定 Move（Tier B 名稱）
    End If
    local_007e.prop_00 = local_0078.prop_0c  ' @0x8fc
    local_0098.method_2("Lotto Rec (*.LPC)")  ' @0x90e；method_2 推定 AddItem（Tier B 名稱）
    local_0020.method_4()  ' @0x94a
    local_0098.prop_14 = (-1)  ' @0x968
    local_0098.prop_14 = 0  ' @0x978
    global_0050.prop_02 = 0  ' @0x986
    global_0050.prop_02 = Len(global_0050.prop_02.prop_0b)  ' @0x998
    local_0088.prop_08 = -1  ' @0x9b8
End Sub

Sub txtFileName_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_009e.prop_08 = (Len(local_0026.prop_0b) > 0)  ' @0x9ce
End Sub

