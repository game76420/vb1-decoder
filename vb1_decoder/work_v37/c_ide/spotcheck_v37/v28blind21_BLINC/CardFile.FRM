VERSION 2.00
Begin Form CardFile
   BackColor       =   &H8000000C&
   Caption         =   "Sticky Note - (untitled)"
   FontBold        =   -1
   FontItalic      =   0
   FontName        =   "System"
   FontSize        =   9.75
   FontStrikethru  =   0
   FontUnderline   =   0
   Height          =   3525
   Icon            =   CardFile.FRX:0000
   Left            =   1245
   LinkMode        =   1
   LinkTopic       =   "Form1"
   ScaleMode       =   1
   Tag             =   "MainForm"
   Top             =   2160
   Width           =   6330
   Begin ListBox LBX_CardHeaders
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "System"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   3390
      Left            =   -15
      TabIndex        =   4
      Top             =   285
      Visible         =   0   'False
      Width           =   6360
   End
   Begin PictureBox PIC_CardsClip
      BackColor       =   &H8000000C&
      BorderStyle     =   0
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "System"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   3240
      Left            =   -15
      ScaleMode       =   1
      TabIndex        =   9
      Top             =   300
      Visible         =   0   'False
      Width           =   6345
      Begin PictureBox PIC_Cards
         BackColor       =   &H8000000C&
         BorderStyle     =   0
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "System"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   2940
         Left            =   0
         ScaleMode       =   1
         TabIndex        =   5
         Top             =   80
         Width           =   5565
         Begin PictureBox PIC_CardBorder
            FontBold        =   -1
            FontItalic      =   0
            FontName        =   "System"
            FontSize        =   9.75
            FontStrikethru  =   0
            FontUnderline   =   0
            Height          =   2280
            Left            =   105
            ScaleMode       =   1
            TabIndex        =   2
            Top             =   380
            Width           =   4845
            Begin TextBox TXT_CardBody
               FontBold        =   -1
               FontItalic      =   0
               FontName        =   "System"
               FontSize        =   9.75
               FontStrikethru  =   0
               FontUnderline   =   0
               Height          =   2260
               Left            =   -15
               MultiLine       =   -1   'True
               TabIndex        =   3
               Top             =   20
               Width           =   4845
            End
         End
         Begin PictureBox PIC_BackCard
            BorderStyle     =   0
            FontBold        =   -1
            FontItalic      =   0
            FontName        =   "System"
            FontSize        =   9.75
            FontStrikethru  =   0
            FontUnderline   =   0
            Height          =   2280
            Index           =   2
            Left            =   4950
            ScaleMode       =   1
            TabIndex        =   10
            Top             =   160
            Visible         =   0   'False
            Width           =   300
         End
         Begin Label LAB_CardHeader
            BorderStyle     =   1
            Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
            FontBold        =   -1
            FontItalic      =   0
            FontName        =   "System"
            FontSize        =   9.75
            FontStrikethru  =   0
            FontUnderline   =   0
            Height          =   240
            Index           =   1
            Left            =   105
            TabIndex        =   1
            Top             =   160
            Width           =   4845
         End
      End
   End
   Begin PictureBox PIC_StatusBar
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "System"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   320
      Left            =   -15
      ScaleMode       =   1
      TabIndex        =   5
      Top             =   -20
      Width           =   9630
      Begin HScrollBar HSC_CardScroll
         Height          =   280
         Left            =   2775
         Max             =   2
         TabIndex        =   7
         Top             =   0
         Value           =   1
         Width           =   570
      End
      Begin Label LAB_CardCount
         Alignment       =   2
         Caption         =   "1 Card"
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "System"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   340
         Left            =   3450
         TabIndex        =   8
         Top             =   0
         Width           =   2955
      End
      Begin Label LAB_View
         Alignment       =   2
         Caption         =   "Card View"
         FontBold        =   -1
         FontItalic      =   0
         FontName        =   "System"
         FontSize        =   9.75
         FontStrikethru  =   0
         FontUnderline   =   0
         Height          =   340
         Left            =   0
         TabIndex        =   6
         Top             =   0
         Width           =   2775
      End
   End
   Begin Menu MNU_FileMenu
      Caption         =   "&File"
      Begin Menu MNU_File_New
         Caption         =   "&New"
      End
      Begin Menu MNU_File_Open
         Caption         =   "&Open..."
      End
      Begin Menu MNU_File_Save
         Caption         =   "&Save"
      End
      Begin Menu MNU_File_SaveAs
         Caption         =   "Save &As..."
      End
      Begin Menu MNU_File_Print
         Caption         =   "&Print"
      End
      Begin Menu MNU_File_PrintAll
         Caption         =   "Print A&ll"
      End
      Begin Menu MNU_File_PageSetup
         Caption         =   "Page Se&tup..."
      End
      Begin Menu MNU_File_Merge
         Caption         =   "&Merge..."
      End
      Begin Menu MNU_Separator1
         Caption         =   "-"
      End
      Begin Menu MNU_File_Exit
         Caption         =   "E&xit"
         Shortcut        =   {F7}   ' [F7]
      End
   End
   Begin Menu MNU_EditMenu
      Caption         =   "&Edit"
      Begin Menu MNU_Edit_Undo
         Caption         =   "&Undo"
      End
      Begin Menu MNU_Separator2
         Caption         =   "-"
      End
      Begin Menu MNU_Edit_Cut
         Caption         =   "Cu&t"
      End
      Begin Menu MNU_Edit_Copy
         Caption         =   "&Copy"
      End
      Begin Menu MNU_Edit_Paste
         Caption         =   "&Paste"
      End
      Begin Menu MNU_Edit_Index
         Caption         =   "&Index..."
      End
      Begin Menu MNU_Edit_Restore
         Caption         =   "&Restore"
      End
   End
   Begin Menu MNU_ViewMenu
      Caption         =   "&View"
      Begin Menu MNU_View_Card
         Caption         =   "&Card"
         Checked         =   -1   'True
      End
      Begin Menu MNU_View_List
         Caption         =   "&List"
      End
   End
   Begin Menu MNU_CardMenu
      Caption         =   "&Card"
      Begin Menu MNU_Card_Add
         Caption         =   "&Add..."
      End
      Begin Menu MNU_Card_Delete
         Caption         =   "&Delete"
      End
      Begin Menu MNU_Card_Duplicate
         Caption         =   "Du&plicate"
      End
   End
   Begin Menu MNU_SearchMenu
      Caption         =   "&Search"
      Begin Menu MNU_Search_Goto
         Caption         =   "&Go to..."
         Shortcut        =   {F2}   ' [F2]
      End
      Begin Menu MNU_Search_Find
         Caption         =   "&Find..."
      End
      Begin Menu MNU_Search_FindNext
         Caption         =   "Find &Next"
         Shortcut        =   {F3}   ' [F3]
      End
   End
   Begin Menu MNU_HelpMenu
      Caption         =   "&Help"
      Begin Menu MNU_HelpItem
         Caption         =   "&Index"
         Index           =   1
      End
      Begin Menu MNU_HelpItem
         Caption         =   "&Keyboard"
         Index           =   2
      End
      Begin Menu MNU_HelpItem
         Caption         =   "&Commands"
         Index           =   3
      End
      Begin Menu MNU_HelpItem
         Caption         =   "&Procedures"
         Index           =   4
      End
      Begin Menu MNU_HelpItem
         Caption         =   "&Using Help"
         Index           =   5
      End
      Begin Menu MNU_Separator4
         Caption         =   "-"
      End
      Begin Menu MNU_Help_About
         Caption         =   "&About Sticky Note..."
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [CardFile] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [CardFile] [event-tail] ff23 00000000000000000000000029226122992200000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [CardFile] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [LBX_CardHeaders] [event-tail] ff12 39257125000000000000000000000000a925000000000000 (raw, not a design property)
' [PIC_CardsClip] [event-tail] ff0  (raw, not a design property)
' [PIC_CardsClip] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [PIC_Cards] [event-tail] ff0  (raw, not a design property)
' [PIC_Cards] [structural] prop_98 = 0 (container stream marker, not a design property; inferred)
' [PIC_CardBorder] [event-tail] ff0  (raw, not a design property)
' [PIC_CardBorder] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [TXT_CardBody] [event-tail] ff12 d92e000000000000000000000000000000000000112f0000 (raw, not a design property)
' [PIC_BackCard] [event-tail] ff19 0000392c00000000000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [PIC_BackCard] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [LAB_CardHeader] [event-tail] ff12 00009124c924000000000000000000000000000000000000 (raw, not a design property)
' [PIC_StatusBar] [event-tail] ff0  (raw, not a design property)
' [PIC_StatusBar] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [HSC_CardScroll] [event-tail] ff9 412300000000000000000000000000000000 (raw, not a design property)
' [LAB_CardCount] [event-tail] ff0  (raw, not a design property)
' [LAB_View] [event-tail] ff12 000000000125000000000000000000000000000000000000 (raw, not a design property)
' [MNU_FileMenu] [event-tail] ff0  (raw, not a design property)
' [MNU_FileMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [MNU_File_New] [event-tail] ff1 4928 (raw, not a design property)
' [MNU_File_Open] [event-tail] ff1 8128 (raw, not a design property)
' [MNU_File_Save] [event-tail] ff1 6129 (raw, not a design property)
' [MNU_File_SaveAs] [event-tail] ff1 9929 (raw, not a design property)
' [MNU_File_Print] [event-tail] ff1 f128 (raw, not a design property)
' [MNU_File_PrintAll] [event-tail] ff1 2929 (raw, not a design property)
' [MNU_File_PageSetup] [event-tail] ff1 b928 (raw, not a design property)
' [MNU_File_Merge] [event-tail] ff1 1128 (raw, not a design property)
' [MNU_Separator1] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [MNU_File_Exit] [event-tail] ff1 d927 (raw, not a design property)
' [MNU_File_Exit] [structural] prop_8 = 33 (Shortcut code, encoded as Shortcut line below)
' [MNU_EditMenu] [event-tail] ff0  (raw, not a design property)
' [MNU_EditMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [MNU_Edit_Undo] [event-tail] ff0  (raw, not a design property)
' [MNU_Separator2] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [MNU_Edit_Cut] [event-tail] ff1 f926 (raw, not a design property)
' [MNU_Edit_Copy] [event-tail] ff1 c126 (raw, not a design property)
' [MNU_Edit_Paste] [event-tail] ff1 6927 (raw, not a design property)
' [MNU_Edit_Index] [event-tail] ff1 3127 (raw, not a design property)
' [MNU_Edit_Restore] [event-tail] ff1 a127 (raw, not a design property)
' [MNU_ViewMenu] [event-tail] ff0  (raw, not a design property)
' [MNU_ViewMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [MNU_View_Card] [event-tail] ff1 e92a (raw, not a design property)
' [MNU_View_List] [event-tail] ff1 212b (raw, not a design property)
' [MNU_CardMenu] [event-tail] ff0  (raw, not a design property)
' [MNU_CardMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [MNU_Card_Add] [event-tail] ff1 1926 (raw, not a design property)
' [MNU_Card_Delete] [event-tail] ff1 5126 (raw, not a design property)
' [MNU_Card_Duplicate] [event-tail] ff1 8926 (raw, not a design property)
' [MNU_SearchMenu] [event-tail] ff0  (raw, not a design property)
' [MNU_SearchMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [MNU_Search_Goto] [event-tail] ff1 b12a (raw, not a design property)
' [MNU_Search_Goto] [structural] prop_8 = 28 (Shortcut code, encoded as Shortcut line below)
' [MNU_Search_Find] [event-tail] ff1 412a (raw, not a design property)
' [MNU_Search_FindNext] [event-tail] ff1 792a (raw, not a design property)
' [MNU_Search_FindNext] [structural] prop_8 = 29 (Shortcut code, encoded as Shortcut line below)
' [MNU_HelpMenu] [event-tail] ff0  (raw, not a design property)
' [MNU_HelpMenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [MNU_HelpItem] [event-tail] ff1 092a (raw, not a design property)
' [MNU_HelpItem] [event-tail] ff1 092a (raw, not a design property)
' [MNU_HelpItem] [event-tail] ff1 092a (raw, not a design property)
' [MNU_HelpItem] [event-tail] ff1 092a (raw, not a design property)
' [MNU_HelpItem] [event-tail] ff1 092a (raw, not a design property)
' [MNU_Separator4] [event-tail] ff3 012d06ffff00 (raw, not a design property)
' [MNU_Help_About] [event-tail] ff1 d129 (raw, not a design property)

Sub CardFile_Proc0(arg1 As Variant, ByVal arg2 As String)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F³¡¤À«¬§O¥¼¤ÀÃþ¡AVariant ±À©w©ú¼Ð¡^¡F©I¥sºÝ¼Ð°OÄY®æ¤É¯Å 1 ¼Ñ¡]1 ³B¥i¤À¬q©I¥sÂI¼Ð°O°ß¤@+plain ´y­z¤l+¼Ñ¼e/¦s¨ú¤@­P¡AÃÒ¹ê¡^
    Call CardFile_Proc19(local_0048, local_004a)  ' @0x2
    Call CardFile_Proc65(var_seg13_004c)  ' @0x12
    Call CardFile_Proc3()  ' @0x1e
End Sub

Sub CardFile_Proc1()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    local_0050 = global_004c  ' @0x2e
    For local_004e = 1 To seg4_Proc1(var_seg13_0052, var_seg13_0038)  ' @0x38¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x1e8
        var_seg13_0064(local_004e).prop_00 = var_seg13_005c(var_seg13_0056(local_0050))  ' @0x58
        local_0050 = CardFile_Proc16(local_0050)  ' @0x7c¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2378
    Next local_004e  ' @0x90
End Sub

Sub CardFile_Proc2(ByVal arg1 As String)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    MsgBox (((("Cannot find " & """") & local_0068) & """") & "."), 0, "Cardfile"  ' @0xa4
End Sub

Sub CardFile_Proc3()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    local_006e.method_vt28()  ' @0x106
    For local_006a = 2 To seg4_Proc1(var_seg13_0036, var_seg13_0052)  ' @0x110¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x1e8
        Call CardFile_Proc7(local_006a, var_seg13_0072)  ' @0x130
    Next local_006a  ' @0x146
End Sub

Sub CardFile_Proc4(arg1 As Variant)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F³¡¤À«¬§O¥¼¤ÀÃþ¡AVariant ±À©w©ú¼Ð¡^
    var_seg13_0078 = var_seg13_005c(var_seg13_0056(global_004c))  ' @0x15a
    If ((local_0076 <> global_0078)) Then  ' @0x170
        var_seg13_0042 = -1  ' @0x180
        local_007e.method_3((global_004c - 1))  ' @0x188¡Fmethod_3 ±À©w RemoveItem¡]Tier B ¦WºÙ¡^
        var_seg13_007a = var_seg13_0082(var_seg13_0056(global_004c))  ' @0x1ae
        If ((global_0052 = 1)) Then  ' @0x1c4
            global_0052 = 0  ' @0x1d2
        Else
            Call CardFile_Proc60(var_seg13_004c)  ' @0x1e0
        End If
        Call CardFile_Proc0(local_0076, global_007a)  ' @0x1f0
    End If
End Sub

Sub CardFile_Proc5(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_0052 = local_0088  ' @0x20c
    local_008c.prop_0b = (global_0052 + 1)  ' @0x216
    If ((global_0052 = 1)) Then  ' @0x22a
        local_0092.prop_00 = "1 Card"  ' @0x238
    Else
        local_0092.prop_00 = (Str$(global_0052) & " Cards")  ' @0x25a¡FStr$¡]dispatch id45¡^
    End If
End Sub

Sub CardFile_Proc6()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    local_0098 = 1  ' @0x28a
    local_0096 = 2  ' @0x292
    Do
        If ((local_0096 > global_0036)) Then  ' @0x29e¡FExit kind 0x3c¡]Exit For/Do ¨Ì¥Ø¼Ð±À©w¡^
            Exit Do ' kind3c ¸¨ÂI°j°é¥X¤f
        End If
        If (((((var_seg13_0064(local_0096).prop_06 + var_seg13_0064(1).prop_08) + local_006e.prop_06) > 0) And (var_seg13_0064(local_0096).prop_05 < local_009c.prop_07))) = False Then GoTo @0x328  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2b4
        local_0098 = local_0096  ' @0x30c
        local_0096 = (local_0096 + 1)  ' @0x316
        GoTo Label_0332  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x324¡FExit kind 0x3c¡]Exit For/Do ¨Ì¥Ø¼Ð±À©w¡^
        Exit Do ' kind3c ¸¨ÂI°j°é¥X¤f
    Loop  ' @0x332
    If ((global_0038 < local_0098)) = False Then GoTo @0x35e  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x338
    var_seg13_0038 = local_0098  ' @0x348
    Call CardFile_Proc1()  ' @0x352
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x35a
    var_seg13_0038 = local_0098
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub CardFile_Proc7(arg1 As Integer, arg2 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_00a4 = (var_seg13_0064(local_00a0).prop_05 - global_003a)  ' @0x374
    local_00aa = (var_seg13_0064(local_00a0).prop_06 - global_003c)  ' @0x394
    local_00a8 = ((local_00a4 + var_seg13_0064(local_00a0).prop_07) + global_003a)  ' @0x3b4
    local_00ae = (var_seg13_00b2(local_00a0).prop_06 + var_seg13_00b2(local_00a0).prop_08)  ' @0x3dc
    local_00a6 = (var_seg13_0064((local_00a0 - 1)).prop_05 + local_00b8.prop_06)  ' @0x406
    local_00ac = var_seg13_0064((local_00a0 - 1)).prop_06  ' @0x42c
    local_006e.prop_04 = local_00a2  ' @0x448
    local_006e.Line (local_00a4, local_00ac), (local_00a4, local_00aa)  ' @0x458
    local_006e.Line (local_00a4, local_00aa), (local_00a8, local_00aa)  ' @0x47a
    local_006e.Line (local_00a8, local_00aa), (local_00a8, local_00ae)  ' @0x49c
    local_006e.Line (local_00a8, local_00ae), (local_00a6, local_00ae)  ' @0x4be
End Sub

Sub CardFile_Proc8(ByVal arg1 As String)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    While (InStr(local_00bc, "&"))  ' @0x4e8
        Select Case UCase$(Mid$(local_00bc, (InStr(local_00bc, "&") + 1), 1))  ' @0x502¡FDUP_SELECT Select Case ÀY¡]²Ä¤G¤Q¤G½ü D¡^
        GoTo Label_0608  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x530¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
        Select Case UCase$(Mid$(local_00bc, (InStr(local_00bc, "&") + 1), 1))
        Case "D"
            var_seg13_00be = Date$()  ' @0x548
        Case "F"
            var_seg13_00be = var_seg13_0032  ' @0x568
        Case "P"
            var_seg13_00be = Mid$(global_00c4.prop_19, 2)  ' @0x58a
        Case "T"
            var_seg13_00be = Time$()  ' @0x5b8
        Case "&"
            var_seg13_00be = "Ç"  ' @0x5d8
        Case Else
            var_seg13_00be = ""  ' @0x5f0
        End Select
        Label_0608:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        var_seg13_00c0 = (Left$(local_00bc, (InStr(local_00bc, "&") - 1)) & global_00be)  ' @0x608
        If ((InStr(local_00bc, "&") < Len(local_00bc))) = False Then GoTo @0x690  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x636
        var_seg13_00be = Right$(local_00bc, ((Len(local_00bc) - InStr(local_00bc, "&")) - 1))  ' @0x65a
        GoTo Label_06a4  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x68c
        var_seg13_00be = ""
        Label_06a4:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        var_seg13_00bc = (global_00c0 & global_00be)  ' @0x6a4
    Wend  ' @0x6b4
    While (InStr(local_00bc, "Ç"))  ' @0x6ba
        Mid$(local_00bc, InStr(local_00bc, "Ç"), 1) = "&"  ' @0x6d4
    Wend  ' @0x700
End Sub

Sub CardFile_Proc9(ByVal arg1 As String)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_00c6 <> "")) Then  ' @0x70e
        var_seg13_00c8 = var_seg13_0044  ' @0x724
        var_seg13_0044 = local_00c6  ' @0x72e
        local_00d6 = global_004c  ' @0x738
        If (((var_seg13_0044 = var_seg13_00c8) And (local_00d6 = global_00cc))) = False Then GoTo @0x774  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x742
        local_00d0 = (global_00ce + 1)  ' @0x762
        GoTo Label_0780  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x770
        local_00d0 = 1
        Label_0780:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
        local_00d2 = InStr(local_00d0, var_seg13_0082(var_seg13_0056(local_00d6)), var_seg13_0044)  ' @0x780
        local_00d6 = CardFile_Proc16(local_00d6)  ' @0x7a6¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2378
        While (((local_00d2 = 0) And (local_00d6 <> global_004c)))  ' @0x7ba
            local_00d2 = InStr(1, var_seg13_0082(var_seg13_0056(local_00d6)), var_seg13_0044)  ' @0x7d8
            If ((local_00d2 > 0)) Then  ' @0x7fc
                global_004c = local_00d6  ' @0x80c
                Call CardFile_Proc65(var_seg13_004c)  ' @0x816
            End If
            local_00d6 = CardFile_Proc16(local_00d6)  ' @0x826¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2378
        Wend  ' @0x83a
        If ((local_00d2 = 0)) Then  ' @0x840
            local_00d2 = InStr(1, var_seg13_0082(var_seg13_0056(local_00d6)), var_seg13_0044)
        End If
        If ((local_00d2 > 0)) Then  ' @0x872
            var_seg13_00cc = global_004c  ' @0x882
            var_seg13_00ce = local_00d2  ' @0x88c
            local_00b8.prop_19 = (global_00ce - 1)  ' @0x898
            local_00b8.prop_1a = Len(local_00c6)  ' @0x8ac
        Else
            Call CardFile_Proc2(var_seg13_0044)  ' @0x8c4
        End If
    End If
End Sub

Sub Form_Load()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    local_00da.prop_03 = (("&Undo" & Chr$(9)) & "Alt+BkSp")  ' @0x8e0
    local_00e0.prop_03 = (("Cu&t" & Chr$(9)) & "Shift+Del")  ' @0x914
    local_00e6.prop_03 = (("&Copy" & Chr$(9)) & "Ctrl+Ins")  ' @0x948
    local_00ec.prop_03 = (("&Paste" & Chr$(9)) & "Shift+Ins")  ' @0x97c
    local_00b8.prop_0e = 0  ' @0x9b2
    var_seg13_0064(1).prop_0e = 0  ' @0x9c0
    Call CardFile_Proc18()  ' @0x9d4
    Call CardFile_Proc62()  ' @0x9dc
    Call CardFile_Proc61(1)  ' @0x9e4
    local_006e.prop_08 = (global_00f2.prop_03 - (global_00f6.prop_08 - global_00f6.prop_18))  ' @0x9f2
    local_006e.prop_07 = global_00f2.prop_02  ' @0xa1a
    local_00fa.prop_07 = (global_00f2.prop_02 + (2 * global_003a))  ' @0xa2c
    local_0100.prop_06 = ((local_006e.prop_08 - local_0100.prop_08) - 120)  ' @0xa4a
    var_seg13_0064(1).prop_06 = ((local_0100.prop_06 - var_seg13_0064(1).prop_08) + global_003c)  ' @0xa6e
    local_006e.prop_06 = (local_009c.prop_08 - local_006e.prop_08)  ' @0xa9e
    local_0106 = global_0104  ' @0xaba
    global_010a = local_0106  ' @0xac6
    global_010a = Right$(global_010a, (Len(global_010a) - 1))  ' @0xad2
    global_010a = (global_010a & ".CRD")  ' @0xaee
    var_seg13_0032 = global_010a  ' @0xb08
    global_00f6.prop_00 = ("Sticky Note - " & global_010a)  ' @0xb12
    Call CardFile_Proc54(global_010a)  ' @0xb3c
End Sub

Sub Form_Resize()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((var_seg13_0114 <> 1)) Then  ' @0xb50
        If ((global_010c <> global_00f6.prop_08)) Then  ' @0xb60
            local_007e.prop_09 = 0  ' @0xb76
            local_009c.prop_0a = 0  ' @0xb84
            var_seg13_010c = global_00f6.prop_08  ' @0xb92
            local_007e.prop_07 = (global_00f6.prop_18 - local_00fa.prop_08)  ' @0xba2
            local_009c.prop_08 = (global_00f6.prop_18 - local_00fa.prop_19)  ' @0xbbe
            local_006e.prop_06 = (local_009c.prop_08 - local_006e.prop_08)  ' @0xbda
            If ((local_007e.prop_07 < local_009c.prop_08)) Then  ' @0xbf6
                If ((var_seg13_0114 <> 2)) Then  ' @0xc0e
                    global_00f6.prop_08 = (global_00f6.prop_08 - (local_009c.prop_08 - local_007e.prop_07))  ' @0xc1e
                Else
                    local_007e.prop_07 = (local_007e.prop_07 + global_00f6.TextHeight("|"))  ' @0xc4c
                End If
            End If
            local_007e.prop_09 = (global_003e = global_002e)  ' @0xc80
            local_009c.prop_0a = (global_003e = global_0030)  ' @0xc98
        End If
        If ((global_010e <> global_00f6.prop_07)) Then  ' @0xcb4
            var_seg13_010e = global_00f6.prop_07  ' @0xcca
            local_007e.prop_06 = global_00f6.prop_17  ' @0xcda
            local_009c.prop_07 = global_00f6.prop_17  ' @0xcec
            Call CardFile_Proc67()  ' @0xcfe
        End If
        Call CardFile_Proc6()  ' @0xd0a
        If (((global_003e = global_0030) And local_006e.prop_0a)) Then  ' @0xd12
        End If
    End If
End Sub

Sub Form_Unload(Cancel As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((Not CardFile_Proc63())) Then  ' @0xd58¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2dc0
        local_0118 = -1  ' @0xd68
    Else
        local_variant_1 = WinHelp(global_00f6.prop_02, "CARDFILE.HLP", global_011a, 0)  ' @0xd76¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xc8
        local_011e = WinHelp(global_00f6.prop_02, "CARDFILE.HLP", global_011a, 0)
        global_00f6.method_vt30()  ' @0xdc4¡Fvtable offset 0x30 method¡A¦WºÙ¥¼©w
    End If
End Sub

Sub CardFile_Proc13()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If (global_0040) Then  ' @0xdd8
        var_seg13_0082(var_seg13_0056(global_004c)) = local_00b8.prop_0b  ' @0xde2
        var_seg13_0042 = -1  ' @0xdfe
        var_seg13_0040 = 0  ' @0xe06
    End If
End Sub

Function CardFile_Proc14(ByVal arg1 As String) As Integer  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg13_0126 = UCase$(local_0124)  ' @0xe1a
    local_012e = CardFile_Proc16(var_seg13_004c)  ' @0xe26¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2378
    While (((local_012e <> global_004c) And (local_012a = 0)))  ' @0xe3a
        var_seg13_0128 = UCase$(var_seg13_005c(var_seg13_0056(local_012e)))  ' @0xe5c
        If ((InStr(global_0128, global_0126) > 0)) Then  ' @0xe74
            local_012a = local_012e
        End If
        local_012e = CardFile_Proc16(local_012e)  ' @0xe98¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2378
    Wend  ' @0xeac
    If ((local_012a = 0)) Then  ' @0xeb2
        var_seg13_0128 = UCase$(var_seg13_005c(var_seg13_0056(global_004c)))  ' @0xec2
        If ((InStr(global_0128, global_0126) > 0)) Then  ' @0xeda
            local_012a = global_004c
        End If
    End If
    local_0122 = local_012a  ' @0xf02
End Function

Sub HSC_CardScroll_Change()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]HScrollBar¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call CardFile_Proc13()  ' @0xf16
    If ((local_008c.prop_0e > global_0052)) = False Then GoTo @0xf46  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xf1e
    local_008c.prop_0e = 1  ' @0xf34
    GoTo Label_0f6c  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0xf42
    If ((local_008c.prop_0e = 0)) = False Then GoTo Label_0f6c  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    local_008c.prop_0e = global_0052
    Label_0f6c:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_004c = local_008c.prop_0e  ' @0xf6c
    Call CardFile_Proc65(var_seg13_004c)  ' @0xf7c
End Sub

Function CardFile_Proc16(arg1 As Integer) As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_0134 = global_0052)) = False Then GoTo @0xfae  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0xf90
    local_0130 = 1  ' @0xfa0
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0xfaa
    local_0130 = (local_0134 + 1)
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Function

Sub CardFile_Proc17()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    var_seg13_0040 = 0  ' @0xfca
    var_seg13_0042 = 0  ' @0xfd2
    local_0136 = global_0052  ' @0xfda
    Call CardFile_Proc62()  ' @0xfe4
    Call CardFile_Proc61(local_0136)  ' @0xfec
End Sub

Sub CardFile_Proc18()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    global_0138 = 0  ' @0x1000
    var_seg13_0042 = 0  ' @0x1008
    var_seg13_003e = global_0030  ' @0x1010
    Call CardFile_Proc5(1)  ' @0x101a
    var_seg13_0036 = 1  ' @0x1028
    var_seg13_0038 = 1  ' @0x1030
    local_007e.prop_04 = (0 - global_003a)  ' @0x1038
    local_007e.prop_05 = (local_009c.prop_06 - global_003c)  ' @0x104c
    local_007e.prop_06 = local_009c.prop_07  ' @0x1066
    var_seg13_013a = 0.75#  ' @0x1078
    var_seg13_013c = 0.75#  ' @0x1088
    var_seg13_013e = 1#  ' @0x1098
    var_seg13_0140 = 1#  ' @0x10a0
    global_0142 = "&f"  ' @0x10a8
    global_0144 = "Page &p"  ' @0x10ba
    var_seg13_003a = ((local_0100.prop_07 - local_0100.prop_18) / 2)  ' @0x10d0
    var_seg13_003c = ((local_0100.prop_08 - local_0100.prop_19) / 2)  ' @0x10f2
End Sub

Sub CardFile_Proc19(arg1 As Variant, arg2 As Variant)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F³¡¤À«¬§O¥¼¤ÀÃþ¡AVariant ±À©w©ú¼Ð¡^
    local_014a = (global_0052 + 1)  ' @0x111c
    var_seg13_005c(local_014a) = local_0146  ' @0x112a
    var_seg13_0082(local_014a) = local_0148  ' @0x113a
    Call CardFile_Proc5((global_0052 + 1))  ' @0x114a
    global_004c = CardFile_Proc20(local_0146)  ' @0x115e¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2458
    Call seg4_Proc6(var_seg13_0056(), var_seg13_004c, (global_0052 - 1))  ' @0x1172
    var_seg13_0056(global_004c) = local_014a  ' @0x1192
    local_007e.method_2(local_0146)  ' @0x11a2¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
    If ((global_0052 <= global_0036)) Then  ' @0x11c8
        var_seg13_0064(global_0052).prop_0a = -1  ' @0x11d8
        If ((global_0052 > 1)) Then  ' @0x11ee
            var_seg13_00b2(global_0052).prop_0a = -1
        End If
    ElseIf (((var_seg13_0064(global_0036).prop_06 > 0) And (var_seg13_0064(global_0036).prop_05 < local_006e.prop_07))) Then  ' @0x1216
        var_seg13_0036 = (global_0036 + 1)  ' @0x1254
        Call CardFile_Proc52(var_seg13_0036)  ' @0x1262
    End If
End Sub

Function CardFile_Proc20(arg1 As Variant) As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F³¡¤À«¬§O¥¼¤ÀÃþ¡AVariant ±À©w©ú¼Ð¡^
    For local_0154 = 1 To (global_0052 - 1)  ' @0x127e
        var_seg13_0152 = seg4_Proc7(local_0150, var_seg13_005c(var_seg13_0056(local_0154)))  ' @0x1294¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x290
        If (((global_0152 = "<") Or (global_0152 = "="))) Then  ' @0x12b6
            local_014c = local_0154  ' @0x12de
            GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gbranch_semantics_unverified¡F@0x12ea
        End If
    Next local_0154  ' @0x12f4
    local_014c = global_0052  ' @0x1300
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Function

Sub LAB_CardHeader_Click(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 1¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    Call TXT_CardBody_LostFocus()  ' @0x1314
    If ((local_0158 <> 1)) Then  ' @0x131c
        Call CardFile_Proc65(CardFile_Proc53(local_0158))  ' @0x132a¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2b90
    End If
End Sub

Sub LAB_CardHeader_DblClick(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 2¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_015a = 1)) Then  ' @0x1350
        Call MNU_Edit_Index_Click()  ' @0x135e
    Else
        Call LAB_CardHeader_Click(local_015a)  ' @0x136c
    End If
End Sub

Sub LAB_View_DblClick()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Label¡]±À©w¡^¡Aindex 2¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_003e = global_0030)) Then  ' @0x1384
        Call MNU_View_List_Click()  ' @0x1394
    Else
        Call MNU_View_Card_Click()  ' @0x13a2
    End If
End Sub

Sub LBX_CardHeaders_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]ListBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    local_015c = local_007e.prop_13  ' @0x13b6
    Call CardFile_Proc65((local_015c + 1))  ' @0x13c6
    local_008c.prop_0e = (local_015c + 1)  ' @0x13da
End Sub

Sub LBX_CardHeaders_DblClick()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]ListBox¡]±À©w¡^¡Aindex 1¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call MNU_Edit_Index_Click()  ' @0x13f6
End Sub

Sub LBX_CardHeaders_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]ListBox¡]±À©w¡^¡Aindex 8¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (((global_003e = global_002e) And (global_00f2.prop_06.prop_2f = "MainForm"))) Then  ' @0x1406
    End If
End Sub

Function CardFile_Proc27(arg1 As Integer) As Integer  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_015e = 0  ' @0x1464
    For local_0162 = 1 To global_0052  ' @0x146c
        If ((var_seg13_0056(local_0162) = local_0160)) Then  ' @0x147e
            local_015e = local_0162
        End If
    Next local_0162  ' @0x149c
End Function

Sub MNU_Card_Add_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_0168.prop_02 = ""  ' @0x14b0
    global_0168.method_15(global_016a)  ' @0x14ca¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If (seg4_Proc0()) Then  ' @0x14ec¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
        var_seg13_0042 = -1  ' @0x14fa
        var_seg13_0164 = global_0168.prop_02.prop_0b  ' @0x1502
        local_variant_1 = CardFile_Proc0(global_0164, "")  ' @0x1516
    End If
End Sub

Sub MNU_Card_Delete_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg13_0042 = -1  ' @0x1542
    If ((global_0052 = 1)) = False Then GoTo @0x1560  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x154a
    local_016e = -1
    GoTo Label_1568  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    local_016e = 0
    Label_1568:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    Call CardFile_Proc60(var_seg13_004c)  ' @0x1568
    Call CardFile_Proc5(global_0052)  ' @0x1574
    local_007e.method_3((global_004c - 1))  ' @0x1586¡Fmethod_3 ±À©w RemoveItem¡]Tier B ¦WºÙ¡^
    If (local_016e) Then  ' @0x15ac
        local_007e.method_2("")  ' @0x15b6¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
    Else
        Call CardFile_Proc3()  ' @0x15e8
        If ((global_0052 < global_0036)) Then  ' @0x15f0
            var_seg13_0064((global_0052 + 1)).prop_0a = 0  ' @0x1600
            var_seg13_00b2((global_0052 + 1)).prop_0a = 0  ' @0x161a
        End If
    End If
    Call CardFile_Proc65(global_004c)  ' @0x163c
End Sub

Sub MNU_Card_Duplicate_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call CardFile_Proc13()  ' @0x1656
    var_seg13_0042 = -1  ' @0x165e
    local_0170 = var_seg13_0056(global_004c)  ' @0x1666
    Call CardFile_Proc0(var_seg13_005c(local_0170), var_seg13_0082(local_0170))  ' @0x1676
End Sub

Sub MNU_Edit_Copy_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((local_00b8.prop_1a > 0)) Then  ' @0x169a
        var_seg13_0172 = local_00b8.prop_1b  ' @0x16ae
        global_0176.method_10(global_0172)  ' @0x16be
    End If
End Sub

Sub MNU_Edit_Cut_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((local_00b8.prop_1a > 0)) Then  ' @0x16f0
        local_017a = local_00b8.prop_19  ' @0x1704
        var_seg13_0178 = local_00b8.prop_1b  ' @0x1714
        global_0176.method_10(global_0178)  ' @0x1724
        local_00b8.prop_0b = (Left$(local_00b8.prop_0b, local_00b8.prop_19) & Right$(local_00b8.prop_0b, (Len(local_00b8.prop_0b) - (local_00b8.prop_19 + local_00b8.prop_1a))))  ' @0x174a
        local_00b8.prop_19 = local_017a  ' @0x17a0
    End If
End Sub

Sub MNU_Edit_Index_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_0180.prop_02 = var_seg13_005c(var_seg13_0056(global_004c))  ' @0x17bc
    Call seg4_Proc4(global_0180.prop_02)  ' @0x17dc
    global_0180.method_15(global_016a)  ' @0x17f2¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If (seg4_Proc0()) Then  ' @0x1814¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
        var_seg13_017c = global_0180.prop_02.prop_0b  ' @0x1822
        Call CardFile_Proc4(global_017c)  ' @0x1836
    End If
End Sub

Sub MNU_Edit_Paste_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    local_0184 = local_00b8.prop_19  ' @0x184e
    var_seg13_0182 = (Left$(local_00b8.prop_0b, local_00b8.prop_19) & global_0176.method_8())  ' @0x185e¡Fmethod id ­ì©l½s½X 0xc008
    var_seg13_0182 = (global_0182 & Right$(local_00b8.prop_0b, (Len(local_00b8.prop_0b) - (local_00b8.prop_19 + local_00b8.prop_1a))))  ' @0x189c
    local_00b8.prop_0b = global_0182  ' @0x18da
    local_00b8.prop_19 = (local_0184 + Len(global_0176.method_8()))  ' @0x18ea¡Fmethod id ­ì©l½s½X 0xc008
End Sub

Sub MNU_Edit_Restore_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0040) Then  ' @0x1928
        local_00b8.prop_0b = var_seg13_0082(var_seg13_0056(global_004c))  ' @0x1932
        var_seg13_0040 = 0  ' @0x194e
    End If
End Sub

Sub MNU_File_Exit_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call CardFile_Proc13()  ' @0x1962
    If ((CardFile_Proc63() And seg4_Proc0())) Then  ' @0x196a¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2dc0¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
        global_00f6.method_vt30()  ' @0x1982¡Fvtable offset 0x30 method¡A¦WºÙ¥¼©w
    End If
End Sub

Sub MNU_File_Merge_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call CardFile_Proc13()  ' @0x1996
    global_018a.prop_00 = "File Merge"  ' @0x199e
    global_018a.prop_03.method_4()  ' @0x19be
    global_018a.method_15(global_016a)  ' @0x19e0¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If (seg4_Proc0()) Then  ' @0x1a02¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
        If ((global_003e = global_0030)) Then  ' @0x1a10
        End If
        var_seg13_0042 = -1  ' @0x1a2c
        var_seg13_0186 = global_018a.prop_02.prop_0b  ' @0x1a34
        Call CardFile_Proc54(global_0186)  ' @0x1a48
        If ((global_003e = global_0030)) Then  ' @0x1a54
        End If
    End If
End Sub

Sub MNU_File_New_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call CardFile_Proc13()  ' @0x1a7c
    If (CardFile_Proc63()) Then  ' @0x1a84¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2dc0
        If (seg4_Proc0()) Then  ' @0x1a92¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
            If ((global_003e = global_0030)) Then  ' @0x1aa0
            End If
            Call CardFile_Proc17()  ' @0x1abc
            If ((global_003e = global_0030)) Then  ' @0x1ac4
            End If
            var_seg13_0042 = 0  ' @0x1ae0
            var_seg13_0040 = 0  ' @0x1ae8
            global_00f6.prop_00 = ("Sticky Note - " & var_seg13_0028)  ' @0x1af0
        End If
    End If
End Sub

Sub MNU_File_Open_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call CardFile_Proc13()  ' @0x1b2a
    If (CardFile_Proc63()) Then  ' @0x1b32¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2dc0
        global_018a.prop_00 = "File Open"  ' @0x1b40
        global_018a.prop_03.method_4()  ' @0x1b5e
        global_018a.method_15(global_016a)  ' @0x1b80¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
        If (seg4_Proc0()) Then  ' @0x1ba2¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
            If ((global_003e = global_0030)) Then  ' @0x1bb0
            End If
            Call CardFile_Proc17()  ' @0x1bcc
            global_0052 = 0  ' @0x1bd4
            local_007e.method_3(0)  ' @0x1bdc¡Fmethod_3 ±À©w RemoveItem¡]Tier B ¦WºÙ¡^
            var_seg13_0032 = UCase$(global_018a.prop_02.prop_0b)  ' @0x1bfc
            global_00f6.prop_00 = ("Sticky Note - " & var_seg13_0032)  ' @0x1c12
            Call CardFile_Proc54(var_seg13_0032)  ' @0x1c3c
            var_seg13_0040 = 0  ' @0x1c48
            var_seg13_0042 = 0  ' @0x1c50
            Call CardFile_Proc1()  ' @0x1c58
            If ((global_003e = global_0030)) Then  ' @0x1c60
            End If
        End If
    End If
End Sub

Sub MNU_File_PageSetup_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_018e.prop_0a = Str$(var_seg13_013a)  ' @0x1c8c¡FStr$¡]dispatch id45¡^
    global_018e.prop_0c = Str$(var_seg13_013c)  ' @0x1ca2¡FStr$¡]dispatch id45¡^
    global_018e.prop_0e = Str$(var_seg13_013e)  ' @0x1cb8¡FStr$¡]dispatch id45¡^
    global_018e.prop_10 = Str$(var_seg13_0140)  ' @0x1cce¡FStr$¡]dispatch id45¡^
    global_018e.prop_04 = global_0142  ' @0x1ce4
    global_018e.prop_06 = global_0144  ' @0x1cf8
    global_018e.method_15(global_016a)  ' @0x1d0c¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If (seg4_Proc0()) Then  ' @0x1d2e¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
        var_seg13_013a = Val(global_018e.prop_0a.prop_0b)  ' @0x1d3c
        var_seg13_013c = Val(global_018e.prop_0c.prop_0b)  ' @0x1d52
        var_seg13_013e = Val(global_018e.prop_0e.prop_0b)  ' @0x1d68
        var_seg13_0140 = Val(global_018e.prop_10.prop_0b)  ' @0x1d7e
        global_0142 = global_018e.prop_04.prop_0b  ' @0x1d94
        global_0144 = global_018e.prop_06.prop_0b  ' @0x1da8
    End If
End Sub

Sub MNU_File_Print_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call CardFile_Proc13()  ' @0x1dc8
    Call CardFile_Proc57(var_seg13_0056(global_004c))  ' @0x1dd0
    global_00c4.method_17()  ' @0x1de2¡Fmethod_17 ±À©w PrintForm¡]Tier B ¦WºÙ¡^
End Sub

Sub MNU_File_PrintAll_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    For local_0190 = 1 To global_0052  ' @0x1e08
        If ((global_003e = global_0030)) Then  ' @0x1e1a
            Call CardFile_Proc57(var_seg13_0056(local_0190))  ' @0x1e2a
        Else
            Call CardFile_Proc58(local_0190)  ' @0x1e42
        End If
    Next local_0190  ' @0x1e52
    global_00c4.method_17()  ' @0x1e5e¡Fmethod_17 ±À©w PrintForm¡]Tier B ¦WºÙ¡^
End Sub

Sub MNU_File_Save_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((var_seg13_0032 = var_seg13_0028)) Then  ' @0x1e84
        Call MNU_File_SaveAs_Click()  ' @0x1e94
    Else
        Call CardFile_Proc64(var_seg13_0032)  ' @0x1ea2
        var_seg13_0042 = 0  ' @0x1eae
    End If
End Sub

Sub MNU_File_SaveAs_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_018a.prop_00 = "File Save As"  ' @0x1ec2
    global_018a.prop_03 = 0  ' @0x1ee4
    global_018a.prop_03.method_4()  ' @0x1ef6
    global_018a.method_15(global_016a)  ' @0x1f18¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    global_018a.prop_03 = -1  ' @0x1f3a
    If (seg4_Proc0()) Then  ' @0x1f4c¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
        var_seg13_0042 = 0  ' @0x1f5a
        var_seg13_0032 = UCase$(global_018a.prop_02.prop_0b)  ' @0x1f62
        Call CardFile_Proc64(var_seg13_0032)  ' @0x1f78
        global_00f6.prop_00 = ("Sticky Note - " & var_seg13_0032)  ' @0x1f84
    End If
End Sub

Sub MNU_Help_About_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_0194.method_15(global_016a)  ' @0x1fba¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
End Sub

Sub MNU_HelpItem_Click(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_0196 = 1)) = False Then GoTo @0x2042  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x1fe4
    local_variant_1 = WinHelp(global_00f6.prop_02, "CARDFILE.HLP", global_019c, 0)  ' @0x1ff2¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xc8
    local_019a = WinHelp(global_00f6.prop_02, "CARDFILE.HLP", global_019c, 0)
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x203e
    If ((local_0196 = 5)) = False Then GoTo Label_2096  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    local_variant_1 = WinHelp(global_00f6.prop_02, "", global_019e, 0)  ' @0x2050¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xc8
    local_019a = WinHelp(global_00f6.prop_02, "", global_019e, 0)
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x2090
    Label_2096:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    If (local_0196) = False Then GoTo @0x20a4  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x2096
    GoTo Label_20fc  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x20a0¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case local_0196
    Case 2
        local_0198 = global_01a0  ' @0x20b0
    Case 3
        local_0198 = global_01a2  ' @0x20cc
    Case 4
        local_0198 = global_01a4  ' @0x20e8
    End Select
    Label_20fc:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    local_variant_1 = WinHelp(global_00f6.prop_02, "CARDFILE.HLP", global_01a6, local_0198)  ' @0x20fc¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0xc8
    local_019a = WinHelp(global_00f6.prop_02, "CARDFILE.HLP", global_01a6, local_0198)
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub MNU_Search_Find_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_003e = global_0030)) Then  ' @0x2154
        global_01ac.prop_01 = var_seg13_0044  ' @0x2164
        Call seg4_Proc4(global_01ac.prop_01)  ' @0x2178
        global_01ac.method_15(global_016a)  ' @0x218e¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
        If (seg4_Proc0()) Then  ' @0x21b0¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
            var_seg13_01a8 = global_01ac.prop_01.prop_0b  ' @0x21be
            Call CardFile_Proc9(global_01a8)  ' @0x21d2
        End If
    End If
End Sub

Sub MNU_Search_FindNext_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_003e = global_0030)) Then  ' @0x21ee
        If ((var_seg13_0044 = "")) = False Then GoTo @0x2220  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x21fe
        Call MNU_Search_Find_Click()  ' @0x2214
    End If
End Sub

Sub MNU_Search_Goto_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_01b4.prop_03 = ""  ' @0x223c
    global_01b4.method_15(global_016a)  ' @0x2256¡Fmethod_15 ±À©w Show¡]Tier B ¦WºÙ¡^
    If (seg4_Proc0()) Then  ' @0x2278¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c8
        var_seg13_01b0 = global_01b4.prop_03.prop_0b  ' @0x2286
        local_01ae = CardFile_Proc14(global_01b0)  ' @0x229a¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2308
        If ((local_01ae > 0)) Then  ' @0x22ac
            Call CardFile_Proc65(local_01ae)  ' @0x22ba
        Else
            Call CardFile_Proc2(global_01b0)  ' @0x22cc
        End If
    End If
End Sub

Sub MNU_View_Card_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_003e = global_002e)) Then  ' @0x22e8
        local_01b8.prop_05 = -1  ' @0x22f8
        local_01be.prop_04 = 0  ' @0x2306
        local_01c4.prop_04 = -1  ' @0x2314
        var_seg13_003e = global_0030  ' @0x2322
        local_01ca.prop_00 = "Card View"  ' @0x232c
        Call CardFile_Proc65(global_004c)  ' @0x234a
        global_00f6.prop_03 = var_seg13_01ce  ' @0x235c
        local_007e.prop_09 = 0  ' @0x236c
        local_009c.prop_0a = -1  ' @0x237a
        local_00b8.method_19()  ' @0x2388
    End If
End Sub

Sub MNU_View_List_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]Menu¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_003e = global_0030)) Then  ' @0x23b2
        local_01b8.prop_05 = 0  ' @0x23c2
        local_01be.prop_04 = -1  ' @0x23d0
        local_01c4.prop_04 = 0  ' @0x23de
        var_seg13_003e = global_002e  ' @0x23ec
        local_01ca.prop_00 = "List View"  ' @0x23f6
        Call CardFile_Proc65(global_004c)  ' @0x2414
        global_00f6.prop_03 = var_seg13_01d2  ' @0x2426
        local_009c.prop_0a = 0  ' @0x2436
        local_007e.prop_09 = -1  ' @0x2444
        local_007e.method_19()  ' @0x2452
    End If
End Sub

Sub CardFile_Proc52(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((local_01d6 <> 1)) Then  ' @0x247c
        If ((local_01d6 = 2)) Then  ' @0x248a
            var_seg13_00b2(2).prop_05 = (local_0100.prop_05 + local_0100.prop_07)  ' @0x2498
            var_seg13_00b2(2).prop_06 = var_seg13_0064(1).prop_06  ' @0x24ba
            var_seg13_00b2(2).prop_08 = local_0100.prop_08  ' @0x24d8
            var_seg13_00b2(2).prop_0a = -1  ' @0x24f0
        Else
            var_seg13_00b2(local_01d6).method_vt2c()  ' @0x250a
            var_seg13_00b2(local_01d6).prop_24 = 0  ' @0x251a
            var_seg13_00b2(local_01d6).prop_05 = ((var_seg13_00b2((local_01d6 - 1)).prop_05 + var_seg13_00b2((local_01d6 - 1)).prop_07) + global_003a)  ' @0x2530
            var_seg13_00b2(local_01d6).prop_06 = ((var_seg13_00b2((local_01d6 - 1)).prop_06 - var_seg13_0064((local_01d6 - 1)).prop_08) - global_003c)  ' @0x2574
            var_seg13_00b2(local_01d6).prop_08 = var_seg13_00b2((local_01d6 - 1)).prop_08  ' @0x25b8
            var_seg13_00b2(local_01d6).prop_07 = (var_seg13_00b2(2).prop_07 - global_003a)  ' @0x25de
            var_seg13_00b2(local_01d6).prop_0a = -1  ' @0x2606
        End If
        var_seg13_0064(local_01d6).method_vt2c()  ' @0x2620
        var_seg13_0064(local_01d6).prop_13 = 0  ' @0x2630
        var_seg13_0064(local_01d6).prop_0e = 0  ' @0x2646
        var_seg13_0064(local_01d6).prop_0a = -1  ' @0x265c
        var_seg13_0064(local_01d6).prop_05 = (var_seg13_0064((local_01d6 - 1)).prop_05 + 300)  ' @0x2672
        var_seg13_0064(local_01d6).prop_06 = ((var_seg13_0064((local_01d6 - 1)).prop_06 - var_seg13_0064(local_01d6).prop_08) - global_003c)  ' @0x26a0
        If ((local_01d6 = 2)) Then  ' @0x26e0
            var_seg13_0064(local_01d6).prop_06 = (var_seg13_0064(local_01d6).prop_06 + global_003c)
        End If
    End If
End Sub

Function CardFile_Proc53(arg1 As Integer) As String  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_01de = ((global_004c - 1) + local_01dc)  ' @0x2722
    If ((local_01de > global_0052)) Then  ' @0x2736
        local_01de = (local_01de - global_0052)
    End If
    local_01d8 = local_01de  ' @0x2754
End Function

Sub CardFile_Proc54(ByVal arg1 As String)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_01e2 = FreeFile()  ' @0x2768
    local_00fa.method_4()  ' @0x2770
    Open local_01e0 For mode_32 As #local_01e2  ' @0x278e
    var_seg13_01f4 = 1  ' @0x279e
    If ((field_string_01f4 <> "MGC")) Then  ' @0x27b0
        Close #local_01e2  ' @0x27c8
        Open "Default.Crd" For mode_32 As #local_01e2  ' @0x27d4
    End If
    local_01ec.field_0002 = 4  ' @0x27f8
    var_seg13_01f0 = String$(global_002c, " ")  ' @0x280a
    For local_01ea = 1 To local_01ec  ' @0x2822
        local_01e4 = (12 + (52 * (local_01ea - 1)))  ' @0x2834
        local_01e6.field_0004 = local_01e4  ' @0x2850
        global_01f0 = (local_01e4 + 5)  ' @0x2864
        local_01e8.field_0002 = (local_01e6 + 3)  ' @0x287c
        var_seg13_01ee = String$(local_01e8, " ")  ' @0x2894
        global_01ee = (local_01e6 + 5)  ' @0x28ac
        local_variant_1 = CardFile_Proc19(seg4_Proc8(global_01f0), global_01ee)  ' @0x28c4¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x140
        local_0092.method_4()  ' @0x28e6
    Next local_01ea  ' @0x2904
    Close #local_01e2  ' @0x2910
    var_seg13_0032 = local_01e0  ' @0x291a
    Call CardFile_Proc65(1)  ' @0x2924
    Call Form_Resize()  ' @0x2932
    Call CardFile_Proc3()  ' @0x293a
End Sub

Function CardFile_Proc55(ByVal arg1 As String, ByVal arg2 As String) As Variant  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    var_seg13_01fe = ""  ' @0x294a
    local_0204 = (Len(local_01fa) - 1)  ' @0x295a
    While (local_0204)  ' @0x296e
        var_seg13_0202 = UCase$(Mid$(local_01fa, local_0204, 2))  ' @0x2978
        If ((((field_string_0202 = "&L") Or (field_string_0202 = "&C")) Or (field_string_0202 = "&R"))) Then  ' @0x2990
            If ((field_string_0202 = UCase$(local_01fc))) Then  ' @0x29d0
                var_seg13_01fe = (Mid$(local_01fa, (local_0204 + 2)) & global_01fe)
            End If
            var_seg13_01fa = Mid$(local_01fa, 1, (local_0204 - 1))  ' @0x29fe
            local_0204 = (local_0204 - 1)  ' @0x2a1a
        End If
        If ((local_0204 > 0)) Then  ' @0x2a2e
            local_0204 = (local_0204 - 1)
        End If
    Wend  ' @0x2a4c
    Call CardFile_Proc8(global_01fe)  ' @0x2a52
    Select Case UCase$(local_01fc)  ' @0x2a5e¡FDUP_SELECT Select Case ÀY¡]²Ä¤G¤Q¤G½ü D¡^
    GoTo Label_2b5a  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x2a6a¡FSelect dispatch Âù¥Ø¼Ð¤À¤ä
    Select Case UCase$(local_01fc)
    Case "&L"
        global_00c4.prop_0c = (var_seg13_013a * 1440)  ' @0x2a84
    Case "&C"
        var_seg13_01fe = (local_01fa & global_01fe)  ' @0x2ab6
        Call CardFile_Proc8(global_01fe)  ' @0x2ac6
        global_00c4.prop_0c = ((global_00c4.prop_10 / 2) - (global_00c4.TextWidth(global_01fe) / 2#))  ' @0x2ad2
    Case Else
        Select Case call:CardFile_Proc8(global_01fe)
        Case "&R"
            global_00c4.prop_0c = ((global_00c4.prop_10 - (var_seg13_013c * 1440)) - global_00c4.TextWidth(global_01fe))  ' @0x2b1c
        End Select
    End Select
    Label_2b5a:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    var_seg13_01f8 = global_01fe  ' @0x2b5a
End Function

Sub PIC_BackCard_Click(ByVal Index As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]PictureBox¡]±À©w¡^¡Aindex 1¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    Call LAB_CardHeader_Click(local_0208)  ' @0x2b6c
End Sub

Sub CardFile_Proc57(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((((global_00c4.prop_0d + var_seg13_0064(1).prop_08) + local_00b8.prop_07) > global_00c4.prop_11)) Then  ' @0x2b80
    End If
    If (((global_00c4.prop_0c = 0) And (global_00c4.prop_0d = 0))) Then  ' @0x2bce
        local_variant_2 = CardFile_Proc59(global_0142, global_0144)  ' @0x2bf2
        global_00c4.prop_0c = (var_seg13_013a * 1440)  ' @0x2c10
        global_00c4.prop_0d = (var_seg13_013e * 1440)  ' @0x2c28
    Else
        global_00c4.prop_0d = (global_00c4.prop_0d + 150)  ' @0x2c46
    End If
    local_020e = global_00c4.prop_0d  ' @0x2c64
    global_00c4.Line ((var_seg13_0064(1).prop_07 + 300), var_seg13_0064(1).prop_08) B  ' partial @0x2c72¡FGRAPHICS_COORD_GUESS ¨­¤À±À©w¡]Tier B¡^
    local_0212 = global_00c4.prop_0d  ' @0x2cb0
    global_00c4.Line (((-var_seg13_0064(1).prop_07) - 300), local_00b8.prop_07) B  ' @0x2cbe
    local_0216 = global_00c4.prop_0d  ' @0x2cf2
    global_00c4.prop_0c = ((var_seg13_013a * 1440) + 150)  ' @0x2d00
    global_00c4.prop_0d = (local_020e + 25)  ' @0x2d20
    global_00c4.Print var_seg13_005c(local_020a)  ' @0x2d36
    global_00c4.prop_0d = (local_0212 + 25)  ' @0x2d4c
    var_seg13_020c = ((var_seg13_0082(local_020a) & Chr$(13)) & Chr$(10))  ' @0x2d62
    While (InStr(global_020c, Chr$(10)))  ' @0x2d80
        global_00c4.prop_0c = ((var_seg13_013a * 1440) + 150)  ' @0x2d94
        global_00c4.Print Left$(global_020c, (InStr(global_020c, Chr$(10)) - 2))  ' @0x2db4
        var_seg13_020c = Right$(global_020c, (Len(global_020c) - InStr(global_020c, Chr$(10))))  ' @0x2ddc
    Wend  ' @0x2e02
    global_00c4.prop_0d = local_0216  ' @0x2e08
    global_00c4.prop_0c = (var_seg13_013a * 1440)  ' @0x2e16
End Sub

Sub CardFile_Proc58(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_00c4.Print var_seg13_005c(local_021a)  ' @0x2e36
End Sub

Sub CardFile_Proc59(ByVal arg1 As String, ByVal arg2 As String)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_0220 = global_00c4.prop_0c  ' @0x2e54
    local_0224 = global_00c4.prop_0d  ' @0x2e62
    global_00c4.prop_0d = 720  ' @0x2e72
    local_variant_2 = CardFile_Proc55(local_021c, "&C")  ' @0x2e82¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c00
    var_seg13_0226 = CardFile_Proc55(local_021c, "&C")
    global_00c4.Print global_0226  ' @0x2eae
    global_00c4.Print
    local_variant_2 = CardFile_Proc55(local_021c, "&L")  ' @0x2ec0¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c00
    var_seg13_0226 = CardFile_Proc55(local_021c, "&L")
    global_00c4.Print global_0226  ' @0x2eec
    global_00c4.Print
    local_variant_2 = CardFile_Proc55(local_021c, "&R")  ' @0x2efe¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c00
    var_seg13_0226 = CardFile_Proc55(local_021c, "&R")
    global_00c4.Print global_0226  ' @0x2f2a
    global_00c4.Print
    global_00c4.prop_0d = ((global_00c4.prop_11 - 720) - global_00c4.TextHeight(local_021e))  ' @0x2f3c
    local_variant_2 = CardFile_Proc55(local_021e, "&L")  ' @0x2f6a¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c00
    var_seg13_0226 = CardFile_Proc55(local_021e, "&L")
    global_00c4.Print global_0226  ' @0x2f96
    global_00c4.Print
    local_variant_2 = CardFile_Proc55(local_021e, "&C")  ' @0x2fa8¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c00
    var_seg13_0226 = CardFile_Proc55(local_021e, "&C")
    global_00c4.Print global_0226  ' @0x2fd4
    global_00c4.Print
    local_variant_2 = CardFile_Proc55(local_021e, "&R")  ' @0x2fe6¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x2c00
    var_seg13_0226 = CardFile_Proc55(local_021e, "&R")
    global_00c4.Print global_0226  ' @0x3012
    global_00c4.Print
    global_00c4.prop_0c = local_0220  ' @0x3024
    global_00c4.prop_0d = local_0224  ' @0x3032
End Sub

Sub CardFile_Proc60(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_0052 = 1)) Then  ' @0x304a
        var_seg13_0056(1) = 1  ' @0x3058
        var_seg13_005c(1) = ""  ' @0x3064
        var_seg13_0082(1) = ""  ' @0x3078
    Else
        local_022a = var_seg13_0056(local_0228)  ' @0x3092
        If ((local_022a <> global_0052)) Then  ' @0x30a2
            var_seg13_005c(local_022a) = var_seg13_005c(global_0052)  ' @0x30b2
            var_seg13_0082(local_022a) = var_seg13_0082(global_0052)  ' @0x30c8
            local_022e = CardFile_Proc27(local_022a)  ' @0x30de¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x25e0
            local_022c = CardFile_Proc27(var_seg13_0052)  ' @0x30f0¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x25e0
            var_seg13_0056(local_022c) = local_022a  ' @0x3102
        End If
        Call seg4_Proc5(var_seg13_0056(), (local_022e + 1), var_seg13_0052)  ' @0x3116
        global_0052 = (global_0052 - 1)  ' @0x3136
        If ((global_004c > global_0052)) Then  ' @0x3144
            global_004c = global_0052
        End If
    End If
End Sub

Sub CardFile_Proc61(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_006e.method_vt28()  ' @0x3168
    If ((local_0230 > 1)) Then  ' @0x3172
        Call CardFile_Proc3()  ' @0x3180
        For local_0232 = 2 To seg4_Proc1(local_0230, var_seg13_0036)  ' @0x3188¡F¶¡±µ©I¥s id2 ¼ÒªO©R¤¤ desc=0x1e8
            var_seg13_0064(local_0232).prop_0a = 0  ' @0x31a8
            var_seg13_00b2(local_0232).prop_0a = 0  ' @0x31be
        Next local_0232  ' @0x31d4
    End If
    local_00b8.prop_0b = ""  ' @0x31e4
    var_seg13_0064(1).prop_00 = ""  ' @0x31fa
    Call seg4_Proc3(local_007e)  ' @0x3216
    local_007e.method_2("")  ' @0x3228¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
    local_007e.prop_13 = 0  ' @0x3254
End Sub

Sub CardFile_Proc62()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    var_seg13_0038 = 1  ' @0x326a
    global_004c = 1  ' @0x3272
    Call CardFile_Proc5(1)  ' @0x327a
    var_seg13_0056(1) = 1  ' @0x3288
    var_seg13_005c(1) = ""  ' @0x3294
    var_seg13_0082(1) = ""  ' @0x32a8
End Sub

Function CardFile_Proc63() As Integer  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If (global_0042) Then  ' @0x32c4
        local_0236 = MsgBox(("Save current changes: " & var_seg13_0032), (3 + 32), "Cardfile")  ' @0x32ce
    End If
    local_0234 = -1  ' @0x331c
    If ((local_0236 = global_0238)) = False Then GoTo @0x3340  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x3324
    Call MNU_File_Save_Click()  ' @0x3334
    GoTo Label_end  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown¡F@0x333c
    If ((local_0236 = global_023a)) = False Then GoTo Label_end  ' «O¯d¼ÐÅÒ¡Gunreachable_part
    local_0234 = 0  ' @0x3350
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Function

Sub CardFile_Proc64(ByVal arg1 As String)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_023e = FreeFile()  ' @0x3364
    local_024a = 0  ' @0x336c
    Open local_023c For mode_32 As #local_023e  ' @0x3374
    var_seg13_0240 = "MGC"  ' @0x3384
    global_0240 = 1  ' @0x3396
    var_seg13_0052.field_0002 = 4  ' @0x33aa
    local_024a.field_0002 = 6  ' @0x33be
    local_0242 = ((global_0052 * 52) + 5)  ' @0x33d2
    For local_0248 = 0 To (global_0052 - 1)  ' @0x33e6
        local_0246 = (12 + (52 * local_0248))  ' @0x33fc
        local_0242.field_0002 = local_0246  ' @0x3412
        local_024a.field_0002 = (local_0246 + 2)  ' @0x3428
        local_024a.field_0002 = (local_0246 + 3)  ' @0x3442
        If ((Len(var_seg13_005c(var_seg13_0056((local_0248 + 1)))) > global_002c)) Then  ' @0x345c
            var_seg13_005c((local_0248 + 1)) = Left$(var_seg13_005c((local_0248 + 1)), global_002c)
        End If
        var_seg13_005c(var_seg13_0056((local_0248 + 1))) = (local_0246 + 5)  ' @0x34a6
        local_024a.field_0002 = local_023e  ' @0x34d0
        local_0244 = Len(var_seg13_0082(var_seg13_0056((local_0248 + 1))))  ' @0x34e0
        local_024a.field_0002 = (local_0242 + 1)  ' @0x3500
        local_0244.field_0002 = (local_0242 + 3)  ' @0x351a
        var_seg13_0082(var_seg13_0056((local_0248 + 1))) = (local_0242 + 5)  ' @0x3534
        local_0242 = ((local_0242 + local_0244) + 4)  ' @0x355e
    Next local_0248  ' @0x3572
    Close #local_023e  ' @0x357e
End Sub

Sub CardFile_Proc65(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_004c = local_024c  ' @0x3590
    If ((global_003e = global_0030)) Then  ' @0x359a
        Call CardFile_Proc1()  ' @0x35aa
        var_seg13_0064(1).method_4()  ' @0x35b2
        local_00b8.prop_0b = var_seg13_0082(var_seg13_0056(global_004c))  ' @0x35d6
        var_seg13_0040 = 0  ' @0x35f2
    ElseIf ((local_007e.prop_13 <> (global_004c - 1))) Then  ' @0x3600
        local_007e.prop_13 = (global_004c - 1)  ' @0x361a
    End If
End Sub

Sub CardFile_Proc66(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If ((global_003e = global_0030)) Then  ' @0x363e
        local_006e.prop_0a = local_024e  ' @0x364e
        If (local_024e) Then  ' @0x365e
        End If
    Else
        local_007e.prop_09 = local_024e  ' @0x368a
        If (local_024e) Then  ' @0x369a
        End If
    End If
    local_008c.method_4()  ' @0x36c4
End Sub

Sub CardFile_Proc67()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    If ((global_00f6.prop_0a <> 1)) Then  ' @0x36ea
        local_0250 = ((global_00f6.prop_07 - local_008c.prop_04) \ 2)  ' @0x36fe
        local_008c.prop_02 = local_0250  ' @0x3720
        local_0092.prop_05 = (local_008c.prop_02 + local_008c.prop_04)  ' @0x3730
        local_01ca.prop_07 = local_0250  ' @0x374c
        local_0092.prop_07 = local_0250  ' @0x375c
    End If
End Sub

Sub TXT_CardBody_Change()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg13_0040 = -1  ' @0x3778
End Sub

Sub TXT_CardBody_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call CardFile_Proc13()  ' @0x3788
    If (((global_003e = global_0030) And (global_00f2.prop_06.prop_2f = "MainForm"))) Then  ' @0x3790
    End If
End Sub

