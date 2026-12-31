Attribute VB_Name = "Module6"
' [exported by vb1_decoder v22-E: pseudo-Basic, not original source]
' [generated-name] module name not recovered (segment/rcdata None/7)

' [module init / declarations: pseudo-Basic, not original source]
' === 模組初始化（GLB） ===
    ' ENDPROC  ' @01d2

Sub HighLight(C, InOut, D)  ' desc=2926
    ' PROCENTRY 參數描述子  ' @01e5
    C.Parent.scalemode = 3  ' @0213
    FrameWidth = D  ' @0225
    If (InOut = CTLRAISED) Then  ' @022f
        TLShade = LIGHTGRAY  ' @023f
        BRShade = DARKGRAY  ' @0253
        GoTo @0299  ' @0267
    Else
    TLShade = DARKGRAY  ' @026d
    BRShade = LIGHTGRAY  ' @0281
    ' End If/Else 標記（kind35）  ' @0295
    For I = 1 To FrameWidth  ' @029d
        T = (C.Top - I)  ' @02af
        L = (C.Left - I)  ' @02c7
        H = (C.Height + (2 * I))  ' @02df
        W = (C.Width + (2 * I))  ' @02fb
        C.Parent.Line (L, T)-Step(0, H), TLShade  ' @0319
        C.Parent.Line (L, T)-Step(W, 0), TLShade  ' @0341
        C.Parent.Line ((L + W), T)-Step(0, H), BRShade  ' @0369
        C.Parent.Line (L, (T + H))-Step(W, 0), BRShade  ' @0397
    Next ' 本體跳回 @02af  ' @03c5
    ' 程序尾清理（epilogue，非 Return/Exit）  ' @03d3
End Sub

