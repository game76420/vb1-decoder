VERSION 2.00
Begin Form Saveform
   BackColor       =   &H00808080&
   BorderStyle     =   3
   Caption         =   "Save Lotto PC Record"
   ControlBox      =   0   'False
   Enabled         =   0   'False
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "System"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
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
   Begin CommandButton cmdOk
      BackColor       =   &H00808080&
      Caption         =   "Save"
      Height          =   420
      Left            =   4290
      TabIndex        =   1
      Top             =   840
      Width           =   1125
   End
   Begin TextBox txtFileName
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   375
      Left            =   240
      MaxLength       =   8
      TabIndex        =   3
      Top             =   360
      Width           =   1155
   End
   Begin CommandButton Donebutton
      BackColor       =   &H00808080&
      Cancel          =   -1   'True
      Caption         =   "Done"
      Height          =   420
      Left            =   4320
      TabIndex        =   2
      Top             =   1770
      Width           =   1125
   End
   Begin FileListBox filFiles
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   1395
      Left            =   240
      Pattern         =   "*.txt"
      TabIndex        =   6
      TabStop         =   0   'False
      Top             =   840
      Width           =   1620
   End
   Begin DirListBox dirDirs
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   1425
      Left            =   2040
      TabIndex        =   4
      Top             =   840
      Width           =   2100
   End
   Begin ComboBox cboFiletype
      BackColor       =   &H00808080&
      ForeColor       =   &H00000000&
      Height          =   300
      Left            =   240
      Style           =   2
      TabIndex        =   12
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
      TabIndex        =   5
      Top             =   2640
      Width           =   2115
   End
   Begin Label Label2
      BackColor       =   &H00808080&
      Caption         =   ".Lpc"
      ForeColor       =   &H00000000&
      Height          =   285
      Left            =   1470
      TabIndex        =   12
      Top             =   420
      Width           =   465
   End
   Begin Label Label1
      BackColor       =   &H00808080&
      Caption         =   "List Files of &Type:"
      ForeColor       =   &H00000000&
      Height          =   255
      Left            =   240
      TabIndex        =   11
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
      TabIndex        =   7
      Top             =   150
      Width           =   1200
   End
   Begin Label lblCurrentDir
      BackColor       =   &H00808080&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00000000&
      Height          =   225
      Left            =   2040
      TabIndex        =   8
      Top             =   480
      Width           =   2085
   End
   Begin Label lblDrives
      BackColor       =   &H00808080&
      Caption         =   "Dri&ves:"
      ForeColor       =   &H00000000&
      Height          =   255
      Left            =   2340
      TabIndex        =   9
      Top             =   2400
      Width           =   765
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Saveform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Saveform] [event-tail] ff23 000000000000000000000000711c0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Saveform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [cmdOk] [event-tail] ff8 e91a0000000000000000000000000000 (raw, not a design property)
' [txtFileName] [event-tail] ff12 a91c00000000000000000000000000000000000000000000 (raw, not a design property)
' [Donebutton] [event-tail] ff8 591b0000000000000000000000000000 (raw, not a design property)
' [filFiles] [event-tail] ff14 0000c91b0000000000000000000000000000000000000000011c391c (raw, not a design property)
' [dirDirs] [event-tail] ff12 211b00000000000000000000000000000000000000000000 (raw, not a design property)
' [cboFiletype] [event-tail] ff11 0000b11a000000000000000000000000000000000000 (raw, not a design property)
' [drvDrives] [event-tail] ff8 911b0000000000000000000000000000 (raw, not a design property)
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
        On Error GoTo @0x17c  ' @0x74
        local_002a = FreeFile()  ' @0x7a
        global_002e = (local_0026.prop_0b + ".Lpc")  ' @0x84
        global_0032.prop_02 = ("File -  " & UCase$(global_002e))  ' @0xa6
        If ((global_0034 > 9)) Then  ' @0xd0
            local_0036 = 1  ' @0xde
        Else
            local_0036 = 0  ' @0xee
        End If
        Open global_002e For mode_2 As #local_002a  ' @0xfc
        print_file.Print global_0034  ' @0x10e
        For local_003a = local_0036 To global_0034  ' @0x126
            print_file.Print var_seg13_003e(local_003a)  ' @0x13c
        Next local_003a  ' @0x15c
        Close #local_002a  ' @0x168
        GoTo @0x1d8  ' 保留標籤：target_mid_stmt；@0x176
        Close  ' @0x186
        MsgBox "Error Saving Lotto Record File", 48, "Lotto PC"  ' @0x18c
        Resume Next  ' @0x1ce
        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x1d2
        global_0044 = 0  ' @0x1e0
        If ((global_0048.prop_2f = "view")) Then  ' @0x1e8
            global_0032.prop_09 = -1
        End If
        If ((global_0048.prop_2f = "edit")) Then  ' @0x214
            global_004c.prop_09 = -1
        End If
        If ((global_0048.prop_2f = "quit")) Then  ' @0x240
        End If
        global_0048.prop_09 = 0  ' @0x262
        global_0048.prop_2e = 0  ' @0x270
        global_0048.method_vt30()  ' @0x27e；vtable offset 0x30 method，名稱未定
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub dirDirs_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0020.prop_0c = local_0050.prop_0c  ' @0x28e
    local_0056.prop_00 = local_0050.prop_0c  ' @0x2a0
    ChDir local_0050.prop_0c  ' @0x2b2
End Sub

Sub Donebutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_0048.prop_2f = "quit")) Then  ' @0x2c8
        global_005c.prop_09 = -1  ' @0x2e8
        global_0048.prop_09 = 0  ' @0x2f6
        global_0048.prop_2e = 0  ' @0x304
        global_0048.method_vt30()  ' @0x312；vtable offset 0x30 method，名稱未定
    End If
    If ((global_0048.prop_2f = "view")) Then  ' @0x31e
        global_0032.prop_09 = -1
    End If
    If ((global_0048.prop_2f = "edit")) Then  ' @0x34a
        global_004c.prop_09 = -1
    End If
    global_0048.prop_09 = 0  ' @0x376
    global_0048.prop_2e = 0  ' @0x384
    global_0048.method_vt30()  ' @0x392；vtable offset 0x30 method，名稱未定
End Sub

Sub drvDrives_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x3d0  ' @0x3a2
    local_0050.prop_0c = local_0060.prop_0c  ' @0x3a8
    ChDrive local_0060.prop_0c  ' @0x3ba
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x3ca
    End  ' @0x3d8；END_STMT 渲染 End（handler 推測，第二十二輪 D）
    If (((Err = 68) Or (Err = 71))) Then  ' @0x3dc
        global_0064 = (("Errr #" & Str$(Err)) & "  No Floppy in Drive!")  ' @0x3f4；Str$（dispatch id45）
        MsgBox global_0064, 48, -1  ' @0x430
    Else
        global_0064 = ("Error #" & Str$(Err))  ' @0x444；Str$（dispatch id45）
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub filFiles_DblClick()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call cmdOk_Click()  ' @0x478
End Sub

Sub filFiles_PathChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 12）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0050.prop_0c = local_0020.prop_0c  ' @0x488
    local_0060.prop_0c = local_0020.prop_0c  ' @0x49a
End Sub

Sub filFiles_PatternChange()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（FileListBox（推定），index 13）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x4cc  ' @0x4b4
    local_0050.prop_0c = local_0020.prop_0c  ' @0x4ba
    Resume Next  ' @0x4d4
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0066 = 0)) Then  ' @0x4e0
        frame_words.method_21(((global_006c.prop_02 - global_0048.prop_07) / 2), ((global_006c.prop_03 - global_0048.prop_08) / 2))  ' @0x4f0；method_21 推定 Move（Tier B 名稱）
    End If
    global_0070.prop_09 = 0  ' @0x548
    local_0056.prop_00 = local_0050.prop_0c  ' @0x556
    local_0074.method_2("Lotto Rec (*.LPC)")  ' @0x568；method_2 推定 AddItem（Tier B 名稱）
    local_0020.method_4()  ' @0x5a4
    local_0074.prop_14 = (-1)  ' @0x5c2
    local_0074.prop_14 = 0  ' @0x5d2
    local_0026.prop_0b = Left$(global_002e, (Len(global_002e) - 4))  ' @0x5e0
    global_0048.prop_02 = 8  ' @0x602
    global_0048.prop_02 = Len(global_0070.prop_02.prop_0b)  ' @0x614
    local_0060.prop_08 = -1  ' @0x634
End Sub

Sub txtFileName_Change()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（TextBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_007a.prop_08 = (Len(local_0026.prop_0b) > 0)  ' @0x64a
End Sub

