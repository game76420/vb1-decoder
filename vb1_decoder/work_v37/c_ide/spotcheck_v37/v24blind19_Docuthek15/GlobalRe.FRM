VERSION 2.00
Begin Form GlobalReformat
   BackColor       =   &H00FFFFFF&
   BorderStyle     =   3
   Caption         =   "Global  File Re-formatting"
   ClientHeight    =   5790
   ClientLeft      =   1965
   ClientTop       =   1410
   ClientWidth     =   6840
   Height          =   5790
   HelpContextID   =   201
   Left            =   1965
   LinkTopic       =   "Form1"
   MaxButton       =   0   'False
   MDIChild        =   -1   'True
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1410
   Width           =   6840
   Begin ImageMan ImageMan1
      AppendImage     =   0   ' [inferred VBX prop name]
      AutoDraw        =   255   ' [inferred VBX prop name]
      AutoScale       =   0   ' [inferred VBX prop name]
      BackColor       =   &H00FFFFFF&   ' [inferred VBX prop name]
      Compression     =   0   ' [inferred VBX prop name]
      DitherMethod    =   1   ' [inferred VBX prop name]
      Ext             =   0   ' [inferred VBX prop name]
      Height          =   2535
      Left            =   7200
      Overwrite       =   0   ' [inferred VBX prop name]
      Quality         =   0   ' [inferred VBX prop name]
      ScaleHeight     =   0   ' [inferred VBX prop name]
      ScaleLeft       =   0   ' [inferred VBX prop name]
      ScaleTop        =   0   ' [inferred VBX prop name]
      ScaleWidth      =   0   ' [inferred VBX prop name]
      Scrollbars      =   0   ' [inferred VBX prop name]
      Select          =   0   ' [inferred VBX prop name]
      TabIndex        =   20   ' [inferred VBX prop name]
      Top             =   540
      Width           =   2535
   End
   Begin CommandButton Stopbutton
      Caption         =   "Stop"
      Height          =   525
      Left            =   5640
      TabIndex        =   13
      Top             =   1470
      Width           =   915
   End
   Begin FileListBox Filelist
      Height          =   1590
      Left            =   120   ' [inferred: geometry from scan, prop slot absent]
      Top             =   3870
      Width           =   2475
   End
   Begin Frame Frame1
      Caption         =   "Save Options"
      Height          =   1695
      Left            =   2760
      TabIndex        =   8
      Top             =   3780
      Width           =   3735
      Begin OptionButton Neithercheck
         Caption         =   "Neither"
         Height          =   255
         Left            =   180
         TabIndex        =   16
         TabStop         =   0   'False
         Top             =   750
         Width           =   2655
      End
      Begin OptionButton Overwritecheck
         Caption         =   "Alert if destination file exists"
         Height          =   285
         Left            =   180
         TabIndex        =   15
         TabStop         =   0   'False
         Top             =   480
         Width           =   2955
      End
      Begin OptionButton Appendcheck
         Caption         =   "Append as new page"
         Height          =   285
         Left            =   180
         TabIndex        =   14
         TabStop         =   0   'False
         Top             =   240
         Value           =   -1   'True
         Width           =   2115
      End
      Begin CheckBox Deletecheck
         Caption         =   "Automatic deletion of source file"
         Height          =   255
         Left            =   180
         TabIndex        =   9
         Top             =   1110
         Width           =   3135
      End
   End
   Begin ComboBox Typelist
      Height          =   300
      Index           =   1
      Left            =   2880
      Style           =   2
      TabIndex        =   7
      Text            =   ""
      Top             =   3270
      Width           =   2475
   End
   Begin DirListBox Dirlist
      Height          =   1830
      Index           =   1
      Left            =   2880
      TabIndex        =   6
      Top             =   1140
      Width           =   2475
   End
   Begin DriveListBox Drivelist
      Height          =   315
      Index           =   1
      Left            =   2880
      TabIndex        =   5
      Top             =   780
      Width           =   2475
   End
   Begin ComboBox Typelist
      Height          =   300
      Index           =   0
      Left            =   120
      Style           =   2
      TabIndex        =   4
      Text            =   ""
      Top             =   3270
      Width           =   2475
   End
   Begin DirListBox Dirlist
      Height          =   1830
      Index           =   0
      Left            =   120
      TabIndex        =   3
      Top             =   1140
      Width           =   2475
   End
   Begin DriveListBox Drivelist
      Height          =   315
      Index           =   0
      Left            =   120
      TabIndex        =   2
      Top             =   780
      Width           =   2475
   End
   Begin CommandButton OKButton
      Caption         =   "&OK"
      Height          =   525
      Left            =   5640
      TabIndex        =   1
      Top             =   780
      Width           =   915
   End
   Begin Label Label5
      Caption         =   "Files"
      Height          =   255
      Left            =   120
      TabIndex        =   19
      Top             =   3630
      Width           =   1515
   End
   Begin Label Label4
      Caption         =   "File Type"
      Height          =   255
      Left            =   2880
      TabIndex        =   18
      Top             =   3030
      Width           =   1335
   End
   Begin Label Label3
      Caption         =   "File Type"
      Height          =   255
      Left            =   120
      TabIndex        =   17
      Top             =   3030
      Width           =   1515
   End
   Begin Label Label2
      Caption         =   "Destination"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00800000&
      Height          =   375
      Left            =   2880
      TabIndex        =   11
      Top             =   450
      Width           =   2475
   End
   Begin Label Label1
      Caption         =   "Source"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00800000&
      Height          =   345
      Left            =   120
      TabIndex        =   10
      Top             =   450
      Width           =   2415
   End
   Begin Label Statusbox
      BackStyle       =   0
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   8.25
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   345
      Left            =   60
      TabIndex        =   0
      Top             =   30
      Width           =   6315
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [GlobalReformat] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [GlobalReformat] [event-tail] ff23 000000000000000000000000894e0000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [GlobalReformat] [no-picture] Icon sentinel len=-1 (not set at design time)
' [GlobalReformat] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [ImageMan1] [VBX class ImageMan: requires the original .VBX; class name inferred from stream]
' [ImageMan1] [event-tail] ff0  (raw, not a design property)
' [ImageMan1] [unresolved] prop_23 (Picture) = 0 (picture-like name, integer value preserved)
' [Stopbutton] [event-tail] ff11 f94e0000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [Neithercheck] [event-tail] ff0  (raw, not a design property)
' [Overwritecheck] [event-tail] ff0  (raw, not a design property)
' [Appendcheck] [event-tail] ff0  (raw, not a design property)
' [Deletecheck] [event-tail] ff0  (raw, not a design property)
' [Typelist] [event-tail] ff11 0000314f000000000000000000000000000000000000 (raw, not a design property)
' [Dirlist] [event-tail] ff12 e14d194e0000000000000000000000000000000000000000 (raw, not a design property)
' [Drivelist] [event-tail] ff8 514e0000000000000000000000000000 (raw, not a design property)
' [Typelist] [event-tail] ff11 0000314f000000000000000000000000000000000000 (raw, not a design property)
' [Dirlist] [event-tail] ff12 e14d194e0000000000000000000000000000000000000000 (raw, not a design property)
' [Drivelist] [event-tail] ff8 514e0000000000000000000000000000 (raw, not a design property)
' [OKButton] [event-tail] ff11 c14e0000000000000000000000000000000000000000 (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Statusbox] [event-tail] ff0  (raw, not a design property)

Sub Dirlist_Change(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg21_0020 = ""  ' @0x2
    var_seg21_002c.prop_0c = var_seg21_0026((0))  ' @0x14
    If ((local_001c = 0)) Then  ' @0x28
        var_seg21_002c.method_4()  ' @0x36
    End If
End Sub

Sub Dirlist_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DirListBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg21_0020 = "Please DOUBLE-CLICK to change the directory."  ' @0x60
End Sub

Sub Drivelist_Change(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（DriveListBox（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    var_seg21_0026(local_0032).prop_0c = var_seg21_0036(local_0032)  ' @0xa6
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    For var_seg21_003a = (0) To 1  ' @0xcc
        var_seg21_0040(local_003a).method_2(".bmp")  ' @0xe0；method_2 推定 AddItem（Tier B 名稱）
        var_seg21_0040(local_003a).method_2(".tif")  ' @0x116；method_2 推定 AddItem（Tier B 名稱）
        var_seg21_0040(local_003a).method_2(".gif")  ' @0x14c；method_2 推定 AddItem（Tier B 名稱）
        var_seg21_0040(local_003a).method_2(".jpg")  ' @0x182；method_2 推定 AddItem（Tier B 名稱）
        var_seg21_0040(local_003a).method_2(".pcx")  ' @0x1b8；method_2 推定 AddItem（Tier B 名稱）
        var_seg21_0040(local_003a).method_2(".dcx")  ' @0x1ee；method_2 推定 AddItem（Tier B 名稱）
    Next var_seg21_003a  ' @0x224
    var_seg21_0040((0)).prop_14 = (0)  ' @0x230
    var_seg21_0040(1).prop_14 = 1  ' @0x244
End Sub

Sub OKButton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    On Error GoTo @0x7a0  ' @0x260
    var_seg21_001a = 0  ' @0x266
    For var_seg21_0044 = (0) To (var_seg21_002c.prop_14 - 1)  ' @0x26e
        If ((var_seg21_002c.prop_25(local_0044) = -1)) Then  ' @0x28c
            local_0048 = 1  ' @0x2a6
            GoTo Label_02c6  ' 保留標籤：user_goto_or_exit_unknown；@0x2b0
        End If
    Next var_seg21_0044  ' @0x2ba
    Label_02c6:  ' 保留標籤（結構化證據不足）
    If ((local_0048 <> 1)) Then  ' @0x2c6
        MsgBox "Please select at least one file.", 0, -1  ' @0x2d6
    Else
        local_004c = (((("All the selected files will be converted to " & UCase$(Mid$(var_seg21_0040(1), 2))) & " format and saved in the ") & UCase$(var_seg21_0026(1))) & " directory ")  ' @0x312
        If ((var_seg21_0052 = 1)) Then  ' @0x3c2
            local_004c = (((local_004c & Chr$(13)) & Chr$(10)) & "The source files will be DELETED.")  ' @0x3d2
        End If
        If ((MsgBox(local_004c, 33, "File Reformatting") = 2)) Then  ' @0x420
            GoTo Label_end  ' 空 Then 本體（原 GoTo join）
        Else
            If ((var_seg21_0058 = -1)) Then  ' @0x45c
                var_seg21_005e.prop_4e = 2  ' @0x46c
            Else
                var_seg21_005e.prop_4e = 1  ' @0x480
            End If
            If ((var_seg21_0064 = -1)) Then  ' @0x492
                var_seg21_005e.prop_4f = 1  ' @0x4a2
            End If
            global_006a.prop_08 = 11  ' @0x4b4
            If ((Right$(var_seg21_0026((0)), 1) = "\")) Then  ' @0x4c4
                local_006c = var_seg21_0026((0))  ' @0x4ee
            Else
                local_006c = (var_seg21_0026((0)) & "\")  ' @0x504
            End If
            If ((Right$(var_seg21_0026(1), 1) = "\")) Then  ' @0x526
                local_0070 = var_seg21_0026(1)  ' @0x550
            Else
                local_0070 = (var_seg21_0026(1) & "\")  ' @0x566
            End If
            For var_seg21_0044 = (0) To (var_seg21_002c.prop_14 - 1)  ' @0x588
                local_0074 = Timer()  ' @0x5a6
                If ((var_seg21_001a = 1)) Then  ' @0x5b0
                    If ((MsgBox("Stop Requested?", 36, "STOP") = 6)) Then  ' @0x5be
                        global_006a.prop_08 = (0)  ' @0x5f6
                        GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x604
                    End If
                End If
                If ((var_seg21_002c.prop_25(local_0044) = -1)) Then  ' @0x612
                    local_0078 = var_seg21_002c.prop_16(local_0044)  ' @0x62c
                    var_seg21_005e.prop_17 = (local_006c & local_0078)  ' @0x640
                    var_seg21_005e.method_4()  ' @0x654
                    local_007c = (Left$(local_0078, (Len(local_0078) - 4)) & var_seg21_0040(1))  ' @0x672
                    var_seg21_005e.prop_36 = (local_0070 & local_007c)  ' @0x6a0
                    var_seg21_0020 = ((local_0078 & " converted to ") & local_007c)  ' @0x6b4
                    local_0074 = Timer()  ' @0x6e0
                    If ((var_seg21_0052 = 1)) Then  ' @0x6ea
                        If ((var_seg21_005e.prop_39 = (0))) Then  ' @0x6fa
                            Kill (local_006c & local_0078)  ' @0x70e
                            var_seg21_0020 = ((((var_seg21_0020 & " ") & local_006c) & local_0078) & " deleted")  ' @0x71e
                            local_0074 = Timer()  ' @0x758
                        End If
                    End If
                    var_seg21_002c.prop_25 = (0)  ' @0x76a
                End If
            Next var_seg21_0044  ' @0x782
            var_seg21_0020 = ""  ' @0x78e
            global_006a.prop_08 = (0)  ' @0x7a8
            If ((Err <> 0)) Then  ' @0x7b6
                MsgBox Error$(Err), 0, -1  ' @0x7c2
            End If
        End If
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

Sub Stopbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    var_seg21_001a = 1  ' @0x7e4
End Sub

Sub Typelist_Click(ByVal Index As Integer)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ComboBox（推定），index 1）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    If ((local_0080 = 0)) = False Then GoTo @0x850  ' 保留標籤：target_mid_stmt；@0x7f4
    var_seg21_002c.prop_0d = ("*" & var_seg21_0040((0)))  ' @0x802
    local_0082 = Timer()  ' @0x824
    var_seg21_002c.method_4()  ' @0x82e
    GoTo Label_end  ' 保留標籤：branch_semantics_unverified；@0x84c
    If ((local_0080 = 1)) = False Then GoTo Label_end  ' 保留標籤：unreachable_part
    If (((var_seg21_0040(1) <> ".tif") And (var_seg21_0040(1) <> ".dcx"))) Then  ' @0x85e
        If ((var_seg21_0064.prop_13 = -1)) Then  ' @0x89e
            MsgBox "This file format does not support 'Append'.", 0, -1  ' @0x8b2
        End If
        var_seg21_0064.prop_09 = (0)  ' @0x8f2
    Else
        var_seg21_0064.prop_09 = -1  ' @0x906
    End If
    Label_end:  ' 保留標籤（程序尾/清理）
End Sub

