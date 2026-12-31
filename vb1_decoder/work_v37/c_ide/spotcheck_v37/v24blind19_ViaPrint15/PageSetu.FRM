VERSION 2.00
Begin Form PageSetup2
   BackColor       =   &H00C0C0C0&
   BorderStyle     =   3
   Caption         =   "Setup For Custom Labels"
   ClientHeight    =   4785
   ClientLeft      =   2490
   ClientTop       =   1740
   ClientWidth     =   5640
   ControlBox      =   0   'False
   ForeColor       =   &H00C0C0C0&
   Height          =   4785
   Left            =   2490
   LinkTopic       =   "Form2"
   MaxButton       =   0   'False
   MinButton       =   0   'False
   ScaleMode       =   1
   Top             =   1740
   Width           =   5640
   Begin Frame Frame5
      BackColor       =   &H00C0C0C0&
      Caption         =   "Grid"
      ForeColor       =   &H00000080&
      Height          =   1245
      Left            =   60
      TabIndex        =   26
      Top             =   2160
      Width           =   2565
      Begin CheckBox Check2
         Alignment       =   1
         BackColor       =   &H00C0C0C0&
         Caption         =   "Snap To Grid"
         Height          =   345
         Left            =   270
         TabIndex        =   30
         Top             =   450
         Width           =   1545
      End
      Begin TextBox TextGradation
         Height          =   315
         Left            =   1590
         TabIndex        =   28
         Top             =   810
         Width           =   765
      End
      Begin CheckBox Check1
         Alignment       =   1
         BackColor       =   &H00C0C0C0&
         Caption         =   "Show Grid"
         Height          =   345
         Left            =   540
         TabIndex        =   27
         Top             =   150
         Width           =   1275
      End
      Begin Label Label8
         BackColor       =   &H00C0C0C0&
         Caption         =   "Grid Spacing:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   270
         TabIndex        =   29
         Top             =   870
         Width           =   1305
      End
   End
   Begin Frame Frame4
      BackColor       =   &H00C0C0C0&
      Caption         =   "Show Measurements In:"
      ForeColor       =   &H00000080&
      Height          =   945
      Left            =   60
      TabIndex        =   23
      Top             =   1080
      Width           =   2565
      Begin OptionButton Option2
         BackColor       =   &H00C0C0C0&
         Caption         =   "Centimetres"
         Height          =   255
         Left            =   1170
         TabIndex        =   25
         Top             =   360
         Width           =   1305
      End
      Begin OptionButton Option1
         BackColor       =   &H00C0C0C0&
         Caption         =   "Inches"
         Height          =   255
         Left            =   120
         TabIndex        =   24
         Top             =   360
         Width           =   945
      End
   End
   Begin Frame Frame3
      BackColor       =   &H00C0C0C0&
      Caption         =   "Pre-Loaded Settings"
      ForeColor       =   &H00000080&
      Height          =   675
      Left            =   60
      TabIndex        =   20
      Top             =   3450
      Width           =   5505
      Begin ComboBox Combo1
         Height          =   300
         Left            =   90
         TabIndex        =   2
         Text            =   "Combo1"
         Top             =   300
         Width           =   5265
      End
   End
   Begin CommandButton Com_Close
      Cancel          =   -1   'True
      Caption         =   "&Close"
      Default         =   -1   'True
      Height          =   525
      Left            =   60
      TabIndex        =   3
      Top             =   4230
      Width           =   5505
   End
   Begin Frame Frame1
      BackColor       =   &H00C0C0C0&
      Caption         =   ""   ' [inferred: caption from scan, prop slot absent]
      ForeColor       =   &H00000080&
      Height          =   915
      Left            =   60
      TabIndex        =   0
      Top             =   30
      Width           =   2565
      Begin TextBox TextAcross
         Height          =   315
         Left            =   1710
         TabIndex        =   1
         Top             =   420
         Width           =   735
      End
      Begin Label Label3
         BackColor       =   &H00C0C0C0&
         Caption         =   "Number of labels         across page:"
         ForeColor       =   &H00000000&
         Height          =   495
         Left            =   120
         TabIndex        =   12
         Top             =   330
         Width           =   1545
      End
   End
   Begin Frame Frame2
      BackColor       =   &H00C0C0C0&
      Caption         =   "Label Page Settings"
      ForeColor       =   &H00000080&
      Height          =   3375
      Left            =   2700
      TabIndex        =   13
      Top             =   30
      Width           =   2865
      Begin TextBox TextVertGutter
         Height          =   315
         Left            =   1740
         TabIndex        =   10
         Top             =   2490
         Width           =   765
      End
      Begin TextBox TextHorizGutter
         Height          =   315
         Left            =   1740
         TabIndex        =   11
         Top             =   2850
         Width           =   765
      End
      Begin TextBox TextPageWidth
         Height          =   315
         Left            =   1740
         TabIndex        =   9
         Top             =   2130
         Width           =   765
      End
      Begin TextBox TextPageLength
         Height          =   315
         Left            =   1740
         TabIndex        =   8
         Top             =   1770
         Width           =   765
      End
      Begin TextBox TextRightMargin
         Height          =   315
         Left            =   1740
         TabIndex        =   7
         Top             =   1410
         Width           =   765
      End
      Begin TextBox TextLeftMargin
         Height          =   315
         Left            =   1740
         TabIndex        =   6
         Top             =   1050
         Width           =   765
      End
      Begin TextBox TextBotMargin
         Height          =   315
         Left            =   1740
         TabIndex        =   5
         Top             =   690
         Width           =   765
      End
      Begin TextBox TextTopMargin
         Height          =   315
         Left            =   1740
         TabIndex        =   4
         Top             =   330
         Width           =   765
      End
      Begin Label Label2
         BackColor       =   &H00C0C0C0&
         Caption         =   "Vertical Divider:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   22
         Top             =   2550
         Width           =   1515
      End
      Begin Label Label1
         BackColor       =   &H00C0C0C0&
         Caption         =   "Horiz. Divider:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   21
         Top             =   2910
         Width           =   1365
      End
      Begin Label Label11
         BackColor       =   &H00C0C0C0&
         Caption         =   "Page Width:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   19
         Top             =   2190
         Width           =   1365
      End
      Begin Label Label10
         BackColor       =   &H00C0C0C0&
         Caption         =   "Page Length:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   18
         Top             =   1830
         Width           =   1335
      End
      Begin Label Label7
         BackColor       =   &H00C0C0C0&
         Caption         =   "Right Margin:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   17
         Top             =   1470
         Width           =   1395
      End
      Begin Label Label6
         BackColor       =   &H00C0C0C0&
         Caption         =   "Left Margin:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   16
         Top             =   1110
         Width           =   1425
      End
      Begin Label Label5
         BackColor       =   &H00C0C0C0&
         Caption         =   "Bottom Margin:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   15
         Top             =   750
         Width           =   1425
      End
      Begin Label Label4
         BackColor       =   &H00C0C0C0&
         Caption         =   "Top Margin:"
         ForeColor       =   &H00000000&
         Height          =   255
         Left            =   180
         TabIndex        =   14
         Top             =   390
         Width           =   1425
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [PageSetup2] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [PageSetup2] [event-tail] ff23 000000000000000000000000c9330000013400009133000000000000000000000000000000000000000000000000 (raw, not a design property)
' [PageSetup2] [no-picture] Icon sentinel len=-1 (not set at design time)
' [PageSetup2] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Frame5] [event-tail] ff0  (raw, not a design property)
' [Check2] [event-tail] ff11 41320000000000000000000000000000000000000000 (raw, not a design property)
' [TextGradation] [event-tail] ff17 000000000000f9350000000000000000000000003136000000000000000000000000 (raw, not a design property)
' [Check1] [event-tail] ff11 09320000000000000000000000000000000000000000 (raw, not a design property)
' [Label8] [event-tail] ff0  (raw, not a design property)
' [Frame4] [event-tail] ff0  (raw, not a design property)
' [Option2] [event-tail] ff12 713400000000000000000000000000000000000000000000 (raw, not a design property)
' [Option1] [event-tail] ff12 393400000000000000000000000000000000000000000000 (raw, not a design property)
' [Frame3] [event-tail] ff0  (raw, not a design property)
' [Combo1] [event-tail] ff11 0000e932000000000000000000000000000000000000 (raw, not a design property)
' [Com_Close] [event-tail] ff11 79320000000000000000000000000000000000000000 (raw, not a design property)
' [Frame1] [event-tail] ff0  (raw, not a design property)
' [TextAcross] [event-tail] ff17 000000000000a934e134000000000000000000001935000000000000000000000000 (raw, not a design property)
' [Label3] [event-tail] ff0  (raw, not a design property)
' [Frame2] [event-tail] ff0  (raw, not a design property)
' [TextVertGutter] [event-tail] ff17 000000000000593a913a00000000000000000000c93a000000000000000000000000 (raw, not a design property)
' [TextHorizGutter] [event-tail] ff17 0000000000006936a13600000000000000000000d936000000000000000000000000 (raw, not a design property)
' [TextPageWidth] [event-tail] ff17 0000000000006138993800000000000000000000d138000000000000000000000000 (raw, not a design property)
' [TextPageLength] [event-tail] ff17 000000000000b937f137000000000000000000002938000000000000000000000000 (raw, not a design property)
' [TextRightMargin] [event-tail] ff17 00000000000009394139000000000000000000007939000000000000000000000000 (raw, not a design property)
' [TextLeftMargin] [event-tail] ff17 00000000000011374937000000000000000000008137000000000000000000000000 (raw, not a design property)
' [TextBotMargin] [event-tail] ff17 0000000000005135893500000000000000000000c135000000000000000000000000 (raw, not a design property)
' [TextTopMargin] [event-tail] ff17 000000000000b139e93900000000000000000000213a000000000000000000000000 (raw, not a design property)
' [Label2] [event-tail] ff0  (raw, not a design property)
' [Label1] [event-tail] ff0  (raw, not a design property)
' [Label11] [event-tail] ff0  (raw, not a design property)
' [Label10] [event-tail] ff0  (raw, not a design property)
' [Label7] [event-tail] ff0  (raw, not a design property)
' [Label6] [event-tail] ff0  (raw, not a design property)
' [Label5] [event-tail] ff0  (raw, not a design property)
' [Label4] [event-tail] ff0  (raw, not a design property)

Sub PageSetup2_Proc0()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    var_seg10_0022.prop_0b = LTrim$(Str$(global_001e))  ' @0x2¡FStr$¡]dispatch id45¡^
    var_seg10_002a.prop_0b = LTrim$(Str$(var_seg10_0026))  ' @0x16¡FStr$¡]dispatch id45¡^
    var_seg10_0032.prop_0b = LTrim$(Str$(var_seg10_002e))  ' @0x2a¡FStr$¡]dispatch id45¡^
    var_seg10_003a.prop_0b = LTrim$(Str$(var_seg10_0036))  ' @0x3e¡FStr$¡]dispatch id45¡^
    var_seg10_0042.prop_0b = LTrim$(Str$(var_seg10_003e))  ' @0x52¡FStr$¡]dispatch id45¡^
    var_seg10_004a.prop_0b = LTrim$(Str$(var_seg10_0046))  ' @0x66¡FStr$¡]dispatch id45¡^
    var_seg10_0052.prop_0b = LTrim$(Str$(var_seg10_004e))  ' @0x7a¡FStr$¡]dispatch id45¡^
    var_seg10_005a.prop_0b = LTrim$(Str$(var_seg10_0056))  ' @0x8e¡FStr$¡]dispatch id45¡^
    var_seg10_0062.prop_0b = LTrim$(Str$(var_seg10_005e))  ' @0xa2¡FStr$¡]dispatch id45¡^
End Sub

Sub Check1_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CheckBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0066) Then  ' @0xbe
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf ((var_seg10_006a.prop_13 = (0))) Then  ' @0xcc
        global_006e = 0  ' @0xe0
    Else
        global_006e = 1  ' @0xee
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Check2_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CheckBox¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If (global_0066) Then  ' @0x102
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    ElseIf ((var_seg10_0072.prop_13 = 1)) Then  ' @0x110
        global_0076 = 1  ' @0x124
    Else
        global_0076 = 0  ' @0x132
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Com_Close_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]CommandButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call PageSetup2_Proc10(local_0078)  ' @0x146
    var_seg10_0080 = Val(var_seg10_007c.prop_0b)  ' @0x152
    If (local_0078) Then  ' @0x164¡Fvtable offset 0x30 method¡A¦WºÙ¥¼©w
    End If
End Sub

Sub Combo1_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]ComboBox¡]±À©w¡^¡Aindex 1¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    If ((global_0066 = 1)) Then  ' @0x17c
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    Else
        If (((global_0086 <> 21953) And (var_seg10_008a.prop_14 > 19))) Then  ' @0x18e
            MsgBox "This Avery® Preset Size is available for design purposes only in this shareware version - it will not print.  If you're desperate like I get sometimes, you may note the sizes shown in the 'Page Setup' Window and enter them as a 'Custom' label for printing - so don't call this crippling!  It's... uh...  a non-convenience!  Yeah, that's it!  <smile>  Please support shareware and Register soon.  Thanks!  --Casey--", 48, "ViaPrint"  ' @0x1b2
        End If
        global_008e = 1  ' @0x378
        global_0090 = var_seg10_008a.prop_14  ' @0x380
        global_0092 = 1  ' @0x390
        Call PageSetup2_Proc6()  ' @0x398
        Call seg5_Proc9()  ' @0x3a0
        Call PageSetup2_Proc0()  ' @0x3a8
        Call seg5_Proc6()  ' @0x3b0
        Call seg5_Proc5()  ' @0x3b8
        If ((global_0090 <> 0)) Then  ' @0x3c0
        End If
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub PageSetup2_Proc5()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    var_seg10_0022.prop_08 = (0)  ' @0x3dc
    var_seg10_004a.prop_08 = (0)  ' @0x3ea
    var_seg10_0052.prop_08 = (0)  ' @0x3f8
    global_0096.prop_34 = (0)  ' @0x406
    global_0096.prop_33 = (0)  ' @0x418
    global_0096.prop_31 = (0)  ' @0x42a
    global_0096.prop_32 = (0)  ' @0x43c
End Sub

Sub PageSetup2_Proc6()  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7
    var_seg10_0022.prop_08 = (-1)  ' @0x456
    var_seg10_0032.prop_08 = (-1)  ' @0x466
    var_seg10_002a.prop_08 = (-1)  ' @0x476
    var_seg10_003a.prop_08 = (-1)  ' @0x486
    var_seg10_0042.prop_08 = (-1)  ' @0x496
    var_seg10_004a.prop_08 = (-1)  ' @0x4a6
    var_seg10_0052.prop_08 = (-1)  ' @0x4b6
    global_0096.prop_34 = (-1)  ' @0x4c6
    global_0096.prop_33 = (-1)  ' @0x4da
    global_0096.prop_31 = (-1)  ' @0x4ee
    global_0096.prop_32 = (-1)  ' @0x502
End Sub

Sub Form_Activate()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    Call PageSetup2_Proc0()  ' @0x51e
    global_009a.prop_08 = (0)  ' @0x526
    var_seg10_007c.prop_0b = LTrim$(Str$(var_seg10_0080))  ' @0x534¡FStr$¡]dispatch id45¡^
End Sub

Sub Form_Load()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_0084.prop_05 = ((global_009a.prop_02 - global_0084.prop_07) / 2)  ' @0x550
    global_0084.prop_06 = ((global_009a.prop_03 - global_0084.prop_08) / 2)  ' @0x574
    var_seg10_009e.prop_09 = (0)  ' @0x598
    var_seg10_00a4.prop_09 = (0)  ' @0x5a6
    var_seg10_00aa.prop_09 = (0)  ' @0x5b4
    global_0066 = 1  ' @0x5c2
    For local_00ae = 0 To 29  ' @0x5ca
        If ((global_0086 <> 21953)) Then  ' @0x5dc
            If ((local_00ae > 19)) Then  ' @0x5ec
                var_seg10_00b0 = "*** "
            End If
            var_seg10_008a.method_2((var_seg10_00b0 & var_seg10_00b2(local_00ae)))  ' @0x60e¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
        Else
            var_seg10_008a.method_2(var_seg10_00b2(local_00ae))  ' @0x646¡Fmethod_2 ±À©w AddItem¡]Tier B ¦WºÙ¡^
        End If
        If ((local_00ae = global_0090)) Then  ' @0x676
            var_seg10_008a.prop_14 = local_00ae
        End If
    Next local_00ae  ' @0x694
    global_0066 = 0  ' @0x6a0
    If ((global_0090 <> 0)) Then  ' @0x6a8
        Call PageSetup2_Proc5()  ' @0x6b6
    End If
    global_0066 = 1  ' @0x6c2
    If (global_006e) = False Then GoTo @0x6e2  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x6ca
    var_seg10_006a.prop_13 = 1
    GoTo Label_06f0  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    var_seg10_006a.prop_13 = (0)
    Label_06f0:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_0066 = 0  ' @0x6f0
    global_0066 = 1  ' @0x6f8
    If (global_0076) = False Then GoTo @0x718  ' «O¯d¼ÐÅÒ¡Gtarget_mid_stmt¡F@0x700
    var_seg10_0072.prop_13 = 1
    GoTo Label_0726  ' «O¯d¼ÐÅÒ¡Guser_goto_or_exit_unknown
    var_seg10_0072.prop_13 = (0)
    Label_0726:  ' «O¯d¼ÐÅÒ¡]µ²ºc¤ÆÃÒ¾Ú¤£¨¬¡^
    global_0066 = 0  ' @0x726
End Sub

Sub Form_Unload(Cancel As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡]ªí³æ§À¬q index + runtime Form eventmap¡^¡F­ì¦W«÷ªk Form_ ¬° VB ºD¨Ò±À©w
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    If (((var_seg10_0080 < 0.05#) And (global_006e = 1))) Then  ' @0x736
        MsgBox "Minimum VISUAL Grid Spacing Is .05 Inches.  Keyboard Grid Is In Effect But Visual Grid Cannot Be Shown.", 48, "ViaPrint"  ' @0x758
    Else
        Call seg5_Proc14()  ' @0x7ec
    End If
End Sub

Sub PageSetup2_Proc10(arg1 As Integer)  ' ±À©w¡]¼Ò²Õ+§Ç¸¹¡F­ì¦W¤£¦b exe ¤º¡^
' Ã±¦W¡Gµ{§Ç´y­z¤l w6/w7+heap ¼ÒªO°Ñ¼Æ´y­z¤l frame offset tiling¡]°Ñ¼Æ¼Æ/¶¶§ÇÃÒ¹ê¡F«¬§O¦s¨ú§Î¤ÀÃþÃÒ¹ê¡^¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    local_00ba = 1  ' @0x7fc
    var_seg10_0046 = Val(var_seg10_004a.prop_0b)  ' @0x804
    var_seg10_004e = Val(var_seg10_0052.prop_0b)  ' @0x816
    local_00bc = Val(var_seg10_0022.prop_0b)  ' @0x828
    local_00bc = (var_seg10_00be * local_00bc)  ' @0x83a
    If ((((local_00bc + var_seg10_003e) + var_seg10_0036) > (var_seg10_004e + 1#))) Then  ' @0x84a
        MsgBox "Labels and Margins as sized are too WIDE for the page.  Check the LABEL WIDTH and LABELS ACROSS PAGE entered.", 48, "ViaBase Labels"  ' @0x870
        local_00ba = 0  ' @0x906
    End If
    If ((local_00ba = 0)) Then  ' @0x912
        GoTo Label_end  ' ªÅ Then ¥»Åé¡]­ì GoTo join¡^
    Else
        global_001e = Val(var_seg10_0022.prop_0b)  ' @0x92c
        var_seg10_0026 = Val(var_seg10_002a.prop_0b)  ' @0x940
        var_seg10_002e = Val(var_seg10_0032.prop_0b)  ' @0x952
        var_seg10_003e = Val(var_seg10_0042.prop_0b)  ' @0x964
        var_seg10_0036 = Val(var_seg10_003a.prop_0b)  ' @0x976
        var_seg10_0056 = Val(var_seg10_005a.prop_0b)  ' @0x988
        var_seg10_005e = Val(var_seg10_0062.prop_0b)  ' @0x99a
        Call PageSetup2_Proc0()  ' @0x9ac
    End If
    Label_end:  ' «O¯d¼ÐÅÒ¡]µ{§Ç§À/²M²z¡^
End Sub

Sub Option1_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]OptionButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_008e = 1  ' @0x9bc
End Sub

Sub Option2_Click()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]OptionButton¡]±À©w¡^¡Aindex 0¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    global_008e = 1  ' @0x9cc
End Sub

Sub TextAcross_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_0022.prop_0b  ' @0x9dc
    If ((Len(var_seg10_0022.prop_0b) > (0))) Then  ' @0x9ec
        var_seg10_0022.prop_19 = (0)  ' @0xa06
        var_seg10_0022.prop_1a = Len(var_seg10_0022.prop_0b)  ' @0xa14
    End If
End Sub

Sub TextAcross_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0xa38
End Sub

Sub TextAcross_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00c4 = var_seg10_0022.prop_0b  ' @0xa48
    If ((Int(Val(var_seg10_00c4)) > 0#)) Then  ' @0xa58
        var_seg10_001a = var_seg10_00c4  ' @0xa6c
    End If
    var_seg10_0022.prop_0b = var_seg10_001a  ' @0xa7a
End Sub

Sub TextBotMargin_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_0032.prop_0b  ' @0xa92
    If ((Len(var_seg10_0032.prop_0b) > (0))) Then  ' @0xaa2
        var_seg10_0032.prop_19 = (0)  ' @0xabc
        var_seg10_0032.prop_1a = Len(var_seg10_0032.prop_0b)  ' @0xaca
    End If
End Sub

Sub TextBotMargin_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0xaee
End Sub

Sub TextBotMargin_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00ca = var_seg10_0032.prop_0b  ' @0xafe
    Call seg5_Proc8(var_seg10_00ca, local_00cc)  ' @0xb0e
    If (local_00cc) Then  ' @0xb1e
        If ((Val(var_seg10_00ca) >= 0#)) Then  ' @0xb28
            var_seg10_001a = var_seg10_00ca  ' @0xb3a
        End If
    End If
    var_seg10_0032.prop_0b = var_seg10_001a  ' @0xb4c
End Sub

Sub TextGradation_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_007c.prop_0b  ' @0xb64
    If ((Len(var_seg10_007c.prop_0b) > (0))) Then  ' @0xb74
        var_seg10_007c.prop_19 = (0)  ' @0xb8e
        var_seg10_007c.prop_1a = Len(var_seg10_007c.prop_0b)  ' @0xb9c
    End If
End Sub

Sub TextGradation_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00ce = var_seg10_007c.prop_0b  ' @0xbc0
    Call seg5_Proc8(var_seg10_00ce, local_00d0)  ' @0xbd0
    If (local_00d0) Then  ' @0xbe0
        If ((Val(var_seg10_00ce) >= 0#)) Then  ' @0xbea
            var_seg10_001a = var_seg10_00ce  ' @0xbfc
        End If
    End If
    var_seg10_007c.prop_0b = var_seg10_001a  ' @0xc0e
End Sub

Sub TextHorizGutter_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_0062.prop_0b  ' @0xc26
    If ((Len(var_seg10_0062.prop_0b) > (0))) Then  ' @0xc36
        var_seg10_0062.prop_19 = (0)  ' @0xc50
        var_seg10_0062.prop_1a = Len(var_seg10_0062.prop_0b)  ' @0xc5e
    End If
End Sub

Sub TextHorizGutter_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0xc82
End Sub

Sub TextHorizGutter_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00d6 = var_seg10_0062.prop_0b  ' @0xc92
    Call seg5_Proc7(var_seg10_00d6, local_00d8)  ' @0xca2
    If (local_00d8) Then  ' @0xcb2
        If ((Val(var_seg10_00d6) >= 0#)) Then  ' @0xcbc
            var_seg10_001a = var_seg10_00d6  ' @0xcce
        End If
    End If
    var_seg10_0062.prop_0b = var_seg10_001a  ' @0xce0
End Sub

Sub TextLeftMargin_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_0042.prop_0b  ' @0xcf8
    If ((Len(var_seg10_0042.prop_0b) > (0))) Then  ' @0xd08
        var_seg10_0042.prop_19 = (0)  ' @0xd22
        var_seg10_0042.prop_1a = Len(var_seg10_0042.prop_0b)  ' @0xd30
    End If
End Sub

Sub TextLeftMargin_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0xd54
End Sub

Sub TextLeftMargin_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00de = var_seg10_0042.prop_0b  ' @0xd64
    Call seg5_Proc8(var_seg10_00de, local_00e0)  ' @0xd74
    If (local_00e0) Then  ' @0xd84
        If ((Val(var_seg10_00de) >= 0#)) Then  ' @0xd8e
            var_seg10_001a = var_seg10_00de  ' @0xda0
        End If
    End If
    var_seg10_0042.prop_0b = var_seg10_001a  ' @0xdb2
End Sub

Sub TextPageLength_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_004a.prop_0b  ' @0xdca
    If ((Len(var_seg10_004a.prop_0b) > (0))) Then  ' @0xdda
        var_seg10_004a.prop_19 = (0)  ' @0xdf4
        var_seg10_004a.prop_1a = Len(var_seg10_004a.prop_0b)  ' @0xe02
    End If
End Sub

Sub TextPageLength_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0xe26
End Sub

Sub TextPageLength_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00e6 = var_seg10_004a.prop_0b  ' @0xe36
    Call seg5_Proc8(var_seg10_00e6, local_00e8)  ' @0xe46
    If (local_00e8) Then  ' @0xe56
        If ((Val(var_seg10_00e6) <= 11.5#)) Then  ' @0xe60
            var_seg10_001a = var_seg10_00e6  ' @0xe7a
        End If
    End If
    var_seg10_004a.prop_0b = var_seg10_001a  ' @0xe8c
End Sub

Sub TextPageWidth_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_0052.prop_0b  ' @0xea4
    If ((Len(var_seg10_0052.prop_0b) > (0))) Then  ' @0xeb4
        var_seg10_0052.prop_19 = (0)  ' @0xece
        var_seg10_0052.prop_1a = Len(var_seg10_0052.prop_0b)  ' @0xedc
    End If
End Sub

Sub TextPageWidth_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0xf00
End Sub

Sub TextPageWidth_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00ee = var_seg10_0052.prop_0b  ' @0xf10
    Call seg5_Proc8(var_seg10_00ee, local_00f0)  ' @0xf20
    If (local_00f0) Then  ' @0xf30
        If ((Val(var_seg10_00ee) <= 8.5#)) Then  ' @0xf3a
            var_seg10_001a = var_seg10_00ee  ' @0xf54
        End If
    End If
    var_seg10_0052.prop_0b = var_seg10_001a  ' @0xf66
End Sub

Sub TextRightMargin_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_003a.prop_0b  ' @0xf7e
    If ((Len(var_seg10_003a.prop_0b) > (0))) Then  ' @0xf8e
        var_seg10_003a.prop_19 = (0)  ' @0xfa8
        var_seg10_003a.prop_1a = Len(var_seg10_003a.prop_0b)  ' @0xfb6
    End If
End Sub

Sub TextRightMargin_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0xfda
End Sub

Sub TextRightMargin_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00f6 = var_seg10_003a.prop_0b  ' @0xfea
    Call seg5_Proc8(var_seg10_00f6, local_00f8)  ' @0xffa
    If (local_00f8) Then  ' @0x100a
        If ((Val(var_seg10_00f6) >= 0#)) Then  ' @0x1014
            var_seg10_001a = var_seg10_00f6  ' @0x1026
        End If
    End If
    var_seg10_003a.prop_0b = var_seg10_001a  ' @0x1038
End Sub

Sub TextTopMargin_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_002a.prop_0b  ' @0x1050
    If ((Len(var_seg10_002a.prop_0b) > (0))) Then  ' @0x1060
        var_seg10_002a.prop_19 = (0)  ' @0x107a
        var_seg10_002a.prop_1a = Len(var_seg10_002a.prop_0b)  ' @0x1088
    End If
End Sub

Sub TextTopMargin_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0x10ac
End Sub

Sub TextTopMargin_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_00fe = var_seg10_002a.prop_0b  ' @0x10bc
    Call seg5_Proc8(var_seg10_00fe, local_0100)  ' @0x10cc
    If (local_0100) Then  ' @0x10dc
        If ((Val(var_seg10_00fe) >= 0#)) Then  ' @0x10e6
            var_seg10_001a = var_seg10_00fe  ' @0x10f8
        End If
    End If
    var_seg10_002a.prop_0b = var_seg10_001a  ' @0x110a
End Sub

Sub TextVertGutter_GotFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 3¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_001a = var_seg10_005a.prop_0b  ' @0x1122
    If ((Len(var_seg10_005a.prop_0b) > (0))) Then  ' @0x1132
        var_seg10_005a.prop_19 = (0)  ' @0x114c
        var_seg10_005a.prop_1a = Len(var_seg10_005a.prop_0b)  ' @0x115a
    End If
End Sub

Sub TextVertGutter_KeyDown(KeyCode As Integer, ByVal Shift As Integer)  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 4¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7¡F°Ñ¼Æ¦W/ByVal-ByRef ¬°¼Ð·ÇºD¨Ò±À©w
    global_008e = 1  ' @0x117e
End Sub

Sub TextVertGutter_LostFocus()  ' ¨Æ¥ó³B²z¾¹ÃÒ¹ê¡G±±¨î¶µ¯u¦W¡]ªí³æ©w¸q¡^+¨Æ¥ó¦W¡]§À¬q index + ¨Æ¥óªí¡^¡F­ì¦W«÷ªk±À©w¡]TextBox¡]±À©w¡^¡Aindex 10¡^
' Ã±¦W¡G¨Æ¥ó´y­z¤l¡]runtime/VBX MODEL¡^+µ{§Ç´y­z¤l w6/w7
    var_seg10_0106 = var_seg10_005a.prop_0b  ' @0x118e
    Call seg5_Proc8(var_seg10_0106, local_0108)  ' @0x119e
    If (local_0108) Then  ' @0x11ae
        If ((Val(var_seg10_0106) >= 0#)) Then  ' @0x11b8
            var_seg10_001a = var_seg10_0106  ' @0x11ca
        End If
    End If
    var_seg10_005a.prop_0b = var_seg10_001a  ' @0x11dc
End Sub

