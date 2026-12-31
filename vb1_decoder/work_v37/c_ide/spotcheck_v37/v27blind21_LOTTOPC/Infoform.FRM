VERSION 2.00
Begin Form Infoform
   Caption         =   "Lotto PC  Information"
   ControlBox      =   0   'False
   Enabled         =   0   'False
   Height          =   4230
   Icon            =   Infoform.FRX:0000
   Left            =   2730
   LinkTopic       =   "Form3"
   MaxButton       =   0   'False
   ScaleMode       =   1
   Top             =   3810
   Visible         =   0   'False
   Width           =   8940
   Begin CommandButton Command2
      Caption         =   "&>>"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   315
      Left            =   1830
      TabIndex        =   3
      Top             =   0
      Width           =   675
   End
   Begin CommandButton Upbutton
      Caption         =   "&<<"
      FontBold        =   -1
      FontItalic      =   0
      FontName        =   "Courier"
      FontSize        =   12
      FontStrikethru  =   0
      FontUnderline   =   0
      Height          =   315
      Left            =   1050
      TabIndex        =   2
      Top             =   0
      Width           =   675
   End
   Begin ListBox List1
      BackColor       =   &H00FFFFFF&
      FontBold        =   0
      FontItalic      =   0
      FontName        =   "MS Sans Serif"
      FontSize        =   9.75
      FontStrikethru  =   0
      FontUnderline   =   0
      ForeColor       =   &H00000000&
      Height          =   3630
      Left            =   30
      TabIndex        =   1
      Top             =   390
      Width           =   8895
   End
   Begin CommandButton Command1
      Caption         =   "Close"
      Height          =   315
      Left            =   60
      TabIndex        =   0
      Top             =   0
      Width           =   825
   End
   Begin Shape Shape1
      BackColor       =   &H00808080&
      BorderColor     =   &H00808080&
      FillColor       =   &H00808080&
      FillStyle       =   0
      Height          =   345
      Left            =   -30
      Top             =   0
      Width           =   8985
   End
   Begin Menu Filemenu
      Caption         =   "&File"
      Begin Menu Closemenu
         Caption         =   "Close  Information Window"
      End
   End
End
' [design notes: relocated from the form design section; designer files contain only Begin/End/BeginProperty/property lines there]
' [Infoform] [exported by vb1_decoder v24: pseudo-recovery, not original source; see recovery report]
' [Infoform] [event-tail] ff23 00000000000000000000000041207920000000000000000000000000000000000000000000000000000000000000 (raw, not a design property)
' [Infoform] [structural] prop_66 = 0 (container stream marker, not a design property; inferred)
' [Command2] [event-tail] ff8 09200000000000000000000000000000 (raw, not a design property)
' [Upbutton] [event-tail] ff8 e9200000000000000000000000000000 (raw, not a design property)
' [List1] [event-tail] ff12 000000000000000000000000000000000000b12000000000 (raw, not a design property)
' [Command1] [event-tail] ff8 d11f0000000000000000000000000000 (raw, not a design property)
' [Shape1] [event-tail] ff0  (raw, not a design property)
' [Filemenu] [event-tail] ff0  (raw, not a design property)
' [Filemenu] [structural] prop_7 = 255 (has-children flag, encoded as menu nesting)
' [Closemenu] [event-tail] ff1 991f (raw, not a design property)

Sub Closemenu_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（Menu（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    global_001e.prop_2e = 0  ' @0x2
    global_001e.prop_09 = 0  ' @0x10
    global_001e.method_vt30()  ' @0x1e；vtable offset 0x30 method，名稱未定
End Sub

Sub Command1_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    Call Closemenu_Click()  ' @0x2e
End Sub

Sub Command2_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0022.prop_13 = (local_0022.prop_12 - 1)  ' @0x3e
    Call List1_MouseDown(1, 1, 1#, 1#)  ' @0x56
End Sub

Sub Form_Load()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((local_0026 = 0)) Then  ' @0x7e
        frame_words.method_21((((global_002c.prop_02 - global_001e.prop_07) / 2) + 280), (((global_002c.prop_03 - global_001e.prop_08) / 2) - 1000))  ' @0x8e；method_21 推定 Move（Tier B 名稱）
    End If
    local_0022.method_2("          Lotto PC v1.3 General Information")  ' @0xf6；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" ")  ' @0x14c；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" Note:  Lotto PC is not to be used in violation of any law, by running this")  ' @0x178；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" program, the operator assumes all responsibility regarding its use.")  ' @0x1ee；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" The author of Lotto PC makes no guarantees concerning its output and will")  ' @0x25e；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" not be liable for any losses incurred.   Have Fun - Gamble responsibly!")  ' @0x2d4；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("")  ' @0x348；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("Select Button - Click to produce a line of picks using the current settings.")  ' @0x374；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("Choose 'Current Settings' from the Settings Menu or click on the top toolbar")  ' @0x3ec；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("icon to set the range parameters for your game.")  ' @0x464；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" ")  ' @0x4be；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("Print Button - Click to save the current selections to the print record.  The")  ' @0x4ea；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("Plus & Minus buttons control the number of selections added to the record.")  ' @0x562；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("Some people like to leave the number of picks at one and only print selections")  ' @0x5d8；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("they like, others will just make a number of quick picks.  After the picks are")  ' @0x652；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("added to the record a new set of picks is made.  Choose 'Print Page' or click")  ' @0x6cc；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("on the bottom toolbar icon to print the selections.")  ' @0x744；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" ")  ' @0x7a2；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("Configure Lotto PC - (File Menu) This enables you to customize the settings Menu")  ' @0x7ce；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("for your particular needs.  Adjust settings in the top portion of the form, then")  ' @0x84a；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("click on the Add button to include it in the list.  Highlight a line in the list")  ' @0x8c6；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("and those settings can be changed or the line removed from the list.  Click on")  ' @0x942；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("the Default check box to select the settings the program will use upon startup.")  ' @0x9bc；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("Mark only one line as the default.  After Saving and Exiting, the Settings Menu")  ' @0xa36；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("will reflect the New parameters.")  ' @0xab0；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" ")  ' @0xafc；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("Load Lotto Record - (File Menu) A Lottery Record must first be created before any")  ' @0xb28；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("information can be entered or viewed.  Type a file name for the record, do not")  ' @0xba4；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("include an extension as '.LPC' will be added to identify Lotto PC records.  Click")  ' @0xc1e；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("on the Create button after a name is entered.  Load Record files in the usual")  ' @0xc9a；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("windows manner.  Choose 'Modify Record' from the 'Analysis Menu' to view or make")  ' @0xd12；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("a large number of changes.  We recommend obtaining a one or two year history of the")  ' @0xd8e；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("frequency counts for your game and adding the values to the record.  After that,")  ' @0xe0c；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("enter the individual drawing results from the 'Enter Data' form to keep the record")  ' @0xe88；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("current.  The Picks displayed by the 'View Hot/Due List' and the selections")  ' @0xf06；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2("produced while using Biased Selections will be derived from this information.")  ' @0xf7c；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" ")  ' @0xff4；method_2 推定 AddItem（Tier B 名稱）
    local_0022.method_2(" ")  ' @0x1020；method_2 推定 AddItem（Tier B 名稱）
End Sub

Sub Form_Resize()  ' 事件處理器證實（表單尾段 index + runtime Form eventmap）；原名拼法 Form_ 為 VB 慣例推定
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    If ((global_001e.prop_08 > 4920)) Then  ' @0x1054
        global_001e.prop_08 = 4920
    End If
    If ((global_001e.prop_07 > 9060)) Then  ' @0x1078
        global_001e.prop_07 = 9060
    End If
End Sub

Sub List1_MouseDown(ByVal Button As Integer, ByVal Shift As Integer, ByVal X As Single, ByVal Y As Single)  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（ListBox（推定），index 9）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7；參數名/ByVal-ByRef 為標準慣例推定
    local_0038.method_19()  ' @0x10a4
    local_0022.prop_13 = (-1)  ' @0x10c2
End Sub

Sub Upbutton_Click()  ' 事件處理器證實：控制項真名（表單定義）+事件名（尾段 index + 事件表）；原名拼法推定（CommandButton（推定），index 0）
' 簽名：事件描述子（runtime/VBX MODEL）+程序描述子 w6/w7
    local_0022.prop_13 = 0  ' @0x10da
    Call List1_MouseDown(1, 1, 1#, 1#)  ' @0x10e8
End Sub

