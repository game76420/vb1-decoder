# v28 B 路：產生統一 Declare 型別轉移表（四層來源，皆推定層）
# A: VB2/VB3 語料 >=2 donor 呼叫端證據唯一簽名（含零引數 donor）
# B: 同法單 donor；C: VB1 語料 Declare 記錄真型別（唯一簽名）
# D: Win16 API 標準 VB 宣告（API Viewer 慣例手寫表，未實測；
#    v28 大幅擴表 user/gdi/kernel/keyboard/sound，僅補
#    A/B/C 未覆蓋鍵；與 A/B/C 同鍵但標準形不同者入 fallback
#    表，主表守衛衝突時才試 fallback，來源仍標 D）
# 衝突鍵（同鍵多簽名）不入 A/B/C。另產 Alias 推定表與
# VB1 引數名表（皆推定，分開計）。
# 用法: python3 gen_transfer_v28.py <quant_v28a.json> <vb1_table.json> <vb1_declares.json>
import collections, json, sys
WIDTH = {"Integer": 2, "Long": 4, "Single": 4, "Double": 8,
         "Currency": 8, "String": 4, "Any": 4}
CODE = {"Integer": "I", "Long": "L", "String": "S", "Any": "A",
        "Single": "F", "Double": "D", "Currency": "C"}
def normdll(d):
    d = (d or "").lower()
    for suf in (".exe", ".dll", ".drv", ".vbx", "."):
        if d.endswith(suf):
            d = d[:-len(suf)]; break
    return d
def encode(sig):
    out = []
    for t, bv in sig:
        if t.startswith("UDT:"):
            out.append(f"U:{t[4:]}4")
        else:
            c = CODE[t]
            if not bv and c != "A":
                c = c.lower()
            out.append(f"{c}{WIDTH[t]}")
    return ",".join(out)
I=("Integer",1);L=("Long",1);S=("String",1);A=("Any",0)
def U(n): return (f"UDT:{n}",0)
def r(t): return (t[0],0)  # ByRef
# D 層：Win16 API 標準 VB 宣告（API Viewer 慣例，未實測）。
# 型別碼同上；UDT:<名> 為 ByRef UDT（寬 4）。僅列標準宣告
# 把握高者；把握不足者（GetTempDrive、PrinterDialog、
# MicroHelp、第三方 DLL）不入表，維持未解。
WINAPI_D = {
 # --- v27 既有 ---
 "user|sendmessage|4": [I,I,I,L],
 "user|winhelp|4": [I,S,I,L],
 "kernel|getprivateprofilestring|6": [S]*4+[I,S],
 "kernel|getprofilestring|5": [S]*4+[I],
 "kernel|writeprivateprofilestring|4": [S]*4,
 "kernel|writeprofilestring|3": [S]*3,
 "gdi|gettextmetrics|2": [I,U("TEXTMETRIC")],
 "user|getcursorpos|1": [U("POINTAPI")],
 "user|intersectrect|3": [U("RECT")]*3,
 "user|unionrect|3": [U("RECT")]*3,
 "user|copyrect|2": [U("RECT")]*2,
 "user|equalrect|2": [U("RECT")]*2,
 "user|inflaterect|3": [U("RECT"),I,I],
 "user|offsetrect|3": [U("RECT"),I,I],
 "user|isrectempty|1": [U("RECT")],
 "user|setrect|5": [U("RECT")]+[I]*4,
 "user|invertrect|2": [I,U("RECT")],
 "user|drawfocusrect|2": [I,U("RECT")],
 "user|fillrect|3": [I,U("RECT"),I],
 "user|adjustwindowrect|3": [U("RECT"),L,I],
 "gdi|getnearestcolor|2": [I,L],
 "gdi|createfontindirect|1": [U("LOGFONT")],
 "commdlg|choosecolor|1": [U("CHOOSECOLOR")],
 "commdlg|getopenfilename|1": [U("OPENFILENAME")],
 "commdlg|getsavefilename|1": [U("OPENFILENAME")],
 "kernel|openfile|3": [S,U("OFSTRUCT"),I],
 "gdi|polygon|3": [I,U("POINTAPI"),I],
 "gdi|createpolygonrgn|3": [U("POINTAPI"),I,I],
 "gdi|fillrgn|3": [I]*3,
 "gdi|framergn|5": [I]*5,
 "gdi|offsetrgn|3": [I]*3,
 "gdi|ptinregion|3": [I]*3,
 "user|getcommstate|2": [I,U("DCB")],
 "user|setcommstate|1": [U("DCB")],
 "user|buildcommdcb|2": [S,U("DCB")],
 "user|enablecommnotification|4": [I]*4,
 "user|getcommerror|2": [I,U("COMSTAT")],
 "user|setcommbreak|1": [I],
 "user|getmessage|4": [U("MSG"),I,I,I],
 "kernel|globalcompact|1": [L],
 "user|hidecaret|1": [I],
 "user|showcaret|1": [I],
 "user|ansinext|1": [S],
 "kernel|lstrcmpi|2": [S,S],
 "gdi|gettextalign|1": [I],
 "mmsystem|mcisendstring|4": [S,S,I,I],
 "kernel|_lclose|1": [I],
 "user|systemparametersinfo|4": [I,L,A,I],
 "user|postquitmessage|1": [I],
 "kernel|getversion|0": [], "kernel|getwinflags|0": [],
 "user|getactivewindow|0": [], "user|gettickcount|0": [],
 "user|getfocus|0": [], "mmsystem|waveoutgetnumdevs|0": [],
 "kernel|getdosenvironment|0": [], "kernel|getnumtasks|0": [],
 "user|getdoubleclicktime|0": [], "user|getdesktopwindow|0": [],
 # --- v28 擴表：GDI ---
 "gdi|animatepalette|4": [I,I,I,U("PALETTEENTRY")],
 "gdi|arc|9": [I]*9, "gdi|chord|9": [I]*9, "gdi|pie|9": [I]*9,
 "gdi|closemetafile|1": [I], "gdi|copymetafile|2": [I,S],
 "gdi|createbitmap|5": [I,I,I,I,A],
 "gdi|createbitmapindirect|1": [U("BITMAP")],
 "gdi|createbrushindirect|1": [U("LOGBRUSH")],
 "gdi|createdc|4": [S,S,S,A],
 "gdi|createdibpatternbrush|2": [I,I],
 "gdi|createdibitmap|6": [I,U("BITMAPINFOHEADER"),L,A,U("BITMAPINFO"),I],
 "gdi|creatediscardablebitmap|3": [I,I,I],
 "gdi|createellipticrgn|4": [I]*4,
 "gdi|createellipticrgnindirect|1": [U("RECT")],
 "gdi|createhatchbrush|2": [I,L],
 "gdi|createic|4": [S,S,S,A],
 "gdi|createmetafile|1": [S],
 "gdi|createpalette|1": [U("LOGPALETTE")],
 "gdi|createpatternbrush|1": [I],
 "gdi|createpenindirect|1": [U("LOGPEN")],
 "gdi|createpolypolygonrgn|4": [U("POINTAPI"),r(I),I,I],
 "gdi|createrectrgnindirect|1": [U("RECT")],
 "gdi|createroundrectrgn|6": [I]*6,
 "gdi|dptolp|3": [I,U("POINTAPI"),I],
 "gdi|lptodp|3": [I,U("POINTAPI"),I],
 "gdi|deletemetafile|1": [I],
 "gdi|equalrgn|2": [I,I],
 "gdi|excludecliprect|5": [I]*5,
 "gdi|intersectcliprect|5": [I]*5,
 "gdi|exttextout|8": [I,I,I,I,U("RECT"),S,I,r(I)],
 "gdi|getaspectratiofilter|1": [I],
 "gdi|getbitmapdimension|1": [I],
 "gdi|getbkcolor|1": [I], "gdi|getbkmode|1": [I],
 "gdi|getbrushorg|1": [I],
 "gdi|getcharwidth|4": [I,I,I,r(I)],
 "gdi|getclipbox|2": [I,U("RECT")],
 "gdi|getcurrentposition|1": [I],
 "gdi|getdcorg|1": [I],
 "gdi|getdibits|7": [I,I,I,I,A,U("BITMAPINFO"),I],
 "gdi|setdibits|7": [I,I,I,I,A,U("BITMAPINFO"),I],
 "gdi|getenvironment|3": [S,S,I],
 "gdi|setenvironment|3": [S,S,I],
 "gdi|getmapmode|1": [I],
 "gdi|getmetafile|1": [S], "gdi|getmetafilebits|1": [I],
 "gdi|getnearestpaletteindex|2": [I,L],
 "gdi|getobject|3": [I,I,A],
 "gdi|getpaletteentries|4": [I,I,I,U("PALETTEENTRY")],
 "gdi|setpaletteentries|4": [I,I,I,U("PALETTEENTRY")],
 "gdi|getpixel|3": [I,I,I],
 "gdi|getpolyfillmode|1": [I], "gdi|getrop2|1": [I],
 "gdi|getrgnbox|2": [I,U("RECT")],
 "gdi|getstretchbltmode|1": [I],
 "gdi|getsystempaletteentries|4": [I,I,I,U("PALETTEENTRY")],
 "gdi|getsystempaletteuse|1": [I],
 "gdi|gettabbedtextextent|5": [I,S,I,I,r(I)],
 "gdi|gettextcharacterextra|1": [I],
 "gdi|gettextcolor|1": [I],
 "gdi|gettextface|3": [I,I,S],
 "gdi|getviewportext|1": [I], "gdi|getviewportorg|1": [I],
 "gdi|getwindowext|1": [I], "gdi|getwindoworg|1": [I],
 "gdi|invertrgn|2": [I,I],
 "gdi|muldiv|3": [I,I,I], "kernel|muldiv|3": [I,I,I],
 "gdi|offsetcliprgn|3": [I,I,I],
 "gdi|offsetviewportorg|3": [I,I,I],
 "gdi|offsetwindoworg|3": [I,I,I],
 "gdi|paintrgn|2": [I,I],
 "gdi|patblt|6": [I,I,I,I,I,L],
 "gdi|playmetafile|2": [I,I],
 "gdi|playmetafilerecord|4": [I,A,A,I],
 "gdi|polypolygon|4": [I,U("POINTAPI"),r(I),I],
 "gdi|polyline|3": [I,U("POINTAPI"),I],
 "gdi|ptvisible|3": [I,I,I],
 "gdi|resizepalette|2": [I,I],
 "gdi|roundrect|7": [I]*7,
 "gdi|scaleviewportext|5": [I]*5,
 "gdi|scalewindowext|5": [I]*5,
 "gdi|setbitmapdimension|3": [I,I,I],
 "gdi|setbrushorg|3": [I,I,I],
 "gdi|setdibitstodevice|12": [I]*9+[A,U("BITMAPINFO"),I],
 "gdi|setmapperflags|2": [I,L],
 "gdi|setmetafilebits|1": [I],
 "gdi|setpixel|4": [I,I,I,L],
 "gdi|setpolyfillmode|2": [I,I],
 "gdi|setstretchbltmode|2": [I,I],
 "gdi|setsystempaletteuse|2": [I,I],
 "gdi|settextcharacterextra|2": [I,I],
 "gdi|settextjustification|3": [I,I,I],
 "gdi|setviewportext|3": [I,I,I],
 "gdi|setviewportorg|3": [I,I,I],
 "gdi|setwindowext|3": [I,I,I],
 "gdi|setwindoworg|3": [I,I,I],
 "gdi|stretchdibits|13": [I]*9+[A,U("BITMAPINFO"),I,L],
 "gdi|unrealizeobject|1": [I],
 "gdi|updatecolors|1": [I],
 # --- v28 擴表：Kernel ---
 "kernel|accessresource|2": [I,I],
 "kernel|addatom|1": [S],
 "kernel|allocdstocsalias|1": [I],
 "kernel|allocresource|3": [I,I,L],
 "kernel|allocselector|1": [I],
 "kernel|catch|1": [A],
 "kernel|changeselector|2": [I,I],
 "kernel|debugbreak|0": [],
 "kernel|deleteatom|1": [I],
 "kernel|fatalexit|1": [I],
 "kernel|findatom|1": [S],
 "kernel|findresource|3": [I,S,S],
 "kernel|freemodule|1": [I],
 "kernel|freeresource|1": [I],
 "kernel|freeselector|1": [I],
 "kernel|getatomhandle|1": [I],
 "kernel|getatomname|3": [I,S,I],
 "kernel|getcurrentpdb|0": [],
 "kernel|getcurrenttask|0": [],
 "kernel|getheapspaces|1": [I],
 "kernel|getinstancedata|3": [I,A,I],
 "kernel|gettempfilename|4": [I,S,I,S],
 "kernel|globaladdatom|1": [S],
 "kernel|globaldeleteatom|1": [I],
 "kernel|globalfindatom|1": [S],
 "kernel|globalfix|1": [I],
 "kernel|globalflags|1": [I],
 "kernel|globalgetatomname|3": [I,S,I],
 "kernel|globalhandle|1": [I],
 "kernel|globallrunewest|1": [I],
 "kernel|globallruoldest|1": [I],
 "kernel|globalpagelock|1": [I],
 "kernel|globalpageunlock|1": [I],
 "kernel|globalrealloc|3": [I,L,I],
 "kernel|globalsize|1": [I],
 "kernel|globalunwire|1": [I],
 "kernel|globalunfix|1": [I],
 "kernel|globalwire|1": [I],
 "kernel|initatomtable|1": [I],
 "kernel|limitemspages|1": [L],
 "kernel|loadmodule|2": [S,A],
 "kernel|loadresource|2": [I,I],
 "kernel|localalloc|2": [I,I],
 "kernel|localcompact|1": [I],
 "kernel|localflags|1": [I],
 "kernel|localfree|1": [I],
 "kernel|localhandle|1": [I],
 "kernel|localinit|3": [I,I,I],
 "kernel|locallock|1": [I],
 "kernel|localrealloc|3": [I,I,I],
 "kernel|localshrink|2": [I,I],
 "kernel|localsize|1": [I],
 "kernel|localunlock|1": [I],
 "kernel|lockresource|1": [I],
 "kernel|locksegment|1": [I],
 "kernel|seterrormode|1": [I],
 "kernel|setswapareasize|1": [I],
 "kernel|sizeofresource|2": [I,I],
 "kernel|swaprecording|1": [I],
 "kernel|switchstackback|0": [],
 "kernel|switchstackto|3": [I,I,I],
 "kernel|throw|2": [A,I],
 "kernel|unlocksegment|1": [I],
 "kernel|validatecodesegments|0": [],
 "kernel|validatefreespaces|0": [],
 "kernel|yield|0": [],
 "kernel|_lcreat|2": [S,I],
 "kernel|_llseek|3": [I,L,I],
 "kernel|_lopen|2": [S,I],
 "kernel|_lread|3": [I,A,I],
 "kernel|_lwrite|3": [I,A,I],
 "kernel|lstrcat|2": [S,S],
 "kernel|lstrlen|1": [S],
 "kernel|lstrcmp|2": [S,S],
 # --- v28 擴表：Keyboard / Sound ---
 "keyboard|ansitooem|2": [S,S],
 "keyboard|ansitooembuff|3": [S,S,I],
 "keyboard|getkbcodepage|0": [],
 "keyboard|getkeynametext|3": [L,S,I],
 "keyboard|mapvirtualkey|2": [I,I],
 "keyboard|oemkeyscan|1": [I],
 "keyboard|oemtoansi|2": [S,S],
 "keyboard|oemtoansibuff|3": [S,S,I],
 "keyboard|toascii|5": [I,I,A,A,I],
 "keyboard|vkkeyscan|1": [I],
 "sound|countvoicenotes|1": [I],
 "sound|getthresholdevent|0": [],
 "sound|getthresholdstatus|0": [],
 "sound|setsoundnoise|2": [I,I],
 "sound|setvoiceaccent|5": [I]*5,
 "sound|setvoiceenvelope|3": [I,I,I],
 "sound|setvoicenote|4": [I]*4,
 "sound|setvoicequeuesize|2": [I,I],
 "sound|setvoicethreshold|2": [I,I],
 "sound|stopsound|0": [],
 "sound|syncallvoices|0": [],
 # --- v28 擴表：User ---
 "user|adjustwindowrectex|4": [U("RECT"),L,I,L],
 "user|ansilower|1": [S], "user|ansilowerbuff|2": [S,I],
 "user|ansiprev|2": [S,S],
 "user|ansiupper|1": [S], "user|ansiupperbuff|2": [S,I],
 "user|anypopup|0": [],
 "user|arrangeiconicwindows|1": [I],
 "user|begindeferwindowpos|1": [I],
 "user|beginpaint|2": [I,U("PAINTSTRUCT")],
 "user|callmsgfilter|2": [U("MSG"),I],
 "user|cascadechildwindows|2": [I,I],
 "user|tilechildwindows|2": [I,I],
 "user|changeclipboardchain|2": [I,I],
 "user|changemenu|5": [I,I,S,I,I],
 "user|checkdlgbutton|3": [I,I,I],
 "user|checkmenuitem|3": [I,I,I],
 "user|checkradiobutton|4": [I]*4,
 "user|clearcommbreak|1": [I],
 "user|clienttoscreen|2": [I,U("POINTAPI")],
 "user|screentoclient|2": [I,U("POINTAPI")],
 "user|clipcursor|1": [U("RECT")],
 "user|closeclipboard|0": [],
 "user|closewindow|1": [I],
 "user|countclipboardformats|0": [],
 "user|createcaret|4": [I]*4,
 "user|createcursor|7": [I,I,I,I,I,A,A],
 "user|createicon|7": [I,I,I,I,I,A,A],
 "user|createmenu|0": [], "user|createpopupmenu|0": [],
 "user|createwindow|11": [S,S,L,I,I,I,I,I,I,I,A],
 "user|createwindowex|12": [L,S,S,L,I,I,I,I,I,I,I,A],
 "user|defdlgproc|4": [I,I,I,L],
 "user|defframeproc|5": [I,I,I,I,L],
 "user|defmdichildproc|4": [I,I,I,L],
 "user|defwindowproc|4": [I,I,I,L],
 "user|deferwindowpos|8": [I]*8,
 "user|destroycaret|0": [],
 "user|destroyicon|1": [I],
 "user|destroymenu|1": [I],
 "user|destroywindow|1": [I],
 "user|dispatchmessage|1": [U("MSG")],
 "user|dlgdirlist|5": [I,S,I,I,I],
 "user|dlgdirlistcombobox|5": [I,S,I,I,I],
 "user|dlgdirselect|3": [I,S,I],
 "user|dlgdirselectcombobox|3": [I,S,I],
 "user|drawtext|5": [I,S,I,U("RECT"),I],
 "user|emptyclipboard|0": [],
 "user|enablehardwareinput|1": [I],
 "user|enablemenuitem|3": [I,I,I],
 "user|enablewindow|2": [I,I],
 "user|enddeferwindowpos|1": [I],
 "user|enddialog|2": [I,I],
 "user|endpaint|2": [I,U("PAINTSTRUCT")],
 "user|enumclipboardformats|1": [I],
 "user|escapecommfunction|2": [I,I],
 "user|excludeupdatergn|2": [I,I],
 "user|framerect|3": [I,U("RECT"),I],
 "user|getasynckeystate|1": [I],
 "user|getcapture|0": [],
 "user|getcaretblinktime|0": [],
 "user|getcaretpos|1": [U("POINTAPI")],
 "user|getclasslong|2": [I,I],
 "user|getclassname|3": [I,S,I],
 "user|getclipboarddata|1": [I],
 "user|getclipboardformatname|3": [I,S,I],
 "user|getclipboardowner|0": [],
 "user|getclipboardviewer|0": [],
 "user|getcurrenttime|0": [],
 "user|getdesktophwnd|0": [],
 "user|getdialogbaseunits|0": [],
 "user|getdlgctrlid|1": [I],
 "user|getdlgitem|2": [I,I],
 "user|getdlgitemint|4": [I,I,r(I),I],
 "user|getdlgitemtext|4": [I,I,S,I],
 "user|getinputstate|0": [],
 "user|getkeyboardstate|1": [A],
 "user|getlastactivepopup|1": [I],
 "user|getmenucheckmarkdimensions|0": [],
 "user|getmessagepos|0": [],
 "user|getmessagetime|0": [],
 "user|getnextdlggroupitem|3": [I,I,I],
 "user|getnextdlgtabitem|3": [I,I,I],
 "user|getpriorityclipboardformat|2": [r(I),I],
 "user|getprop|2": [I,S],
 "user|getscrollpos|2": [I,I],
 "user|getscrollrange|4": [I,I,r(I),r(I)],
 "user|getsysmodalwindow|0": [],
 "user|gettopwindow|1": [I],
 "user|getupdaterect|3": [I,U("RECT"),I],
 "user|getupdatergn|3": [I,I,I],
 "user|insendmessage|0": [],
 "user|invalidaterect|3": [I,U("RECT"),I],
 "user|invalidatergn|3": [I,I,I],
 "user|ischaralpha|1": [I],
 "user|ischaralphanumeric|1": [I],
 "user|ischarlower|1": [I],
 "user|ischarupper|1": [I],
 "user|ischild|2": [I,I],
 "user|isclipboardformatavailable|1": [I],
 "user|isdialogmessage|2": [I,U("MSG")],
 "user|isdlgbuttonchecked|2": [I,I],
 "user|isiconic|1": [I],
 "user|iswindowenabled|1": [I],
 "user|iswindowvisible|1": [I],
 "user|iszoomed|1": [I],
 "user|killtimer|2": [I,I],
 "user|loadaccelerators|2": [I,S],
 "user|loadcursor|2": [I,S],
 "user|loadicon|2": [I,S],
 "user|loadmenuindirect|1": [A],
 "user|loadstring|4": [I,I,S,I],
 "user|mapdialogrect|2": [I,U("RECT")],
 "user|movewindow|6": [I]*6,
 "user|openclipboard|1": [I],
 "user|openicon|1": [I],
 "user|peekmessage|5": [U("MSG"),I,I,I,I],
 "user|postappmessage|4": [I,I,I,L],
 "user|postmessage|4": [I,I,I,L],
 "user|profclear|0": [], "user|proffinish|0": [],
 "user|profflush|0": [], "user|profinschk|0": [],
 "user|profsamprate|2": [I,I], "user|profsetup|2": [I,I],
 "user|profstart|0": [], "user|profstop|0": [],
 "user|ptinrect|2": [U("RECT"),U("POINTAPI")],
 "user|realizepalette|1": [I],
 "user|rectinregion|2": [I,U("RECT")],
 "user|rectvisible|2": [I,U("RECT")],
 "user|registerclipboardformat|1": [S],
 "user|registerwindowmessage|1": [S],
 "user|removeprop|2": [I,S],
 "user|replymessage|1": [L],
 "user|scrolldc|7": [I,I,I,U("RECT"),U("RECT"),I,U("RECT")],
 "user|scrollwindow|5": [I,I,I,U("RECT"),U("RECT")],
 "user|selectpalette|3": [I,I,I],
 "user|senddlgitemmessage|5": [I,I,I,I,L],
 "user|setcaretblinktime|1": [I],
 "user|setcaretpos|2": [I,I],
 "user|setclasslong|3": [I,I,L],
 "user|setclassword|3": [I,I,I],
 "user|setclipboarddata|2": [I,I],
 "user|setclipboardviewer|1": [I],
 "user|setcursor|1": [I],
 "user|setdlgitemint|4": [I,I,I,I],
 "user|setdlgitemtext|3": [I,I,S],
 "user|setdoubleclicktime|1": [I],
 "user|setkeyboardstate|1": [A],
 "user|setmenuitembitmaps|5": [I]*5,
 "user|setmessagequeue|1": [I],
 "user|setprop|3": [I,S,I],
 "user|setrectempty|1": [U("RECT")],
 "user|setscrollpos|4": [I]*4,
 "user|setscrollrange|5": [I]*5,
 "user|setsysmodalwindow|1": [I],
 "user|showownedpopups|2": [I,I],
 "user|showscrollbar|3": [I,I,I],
 "user|swapmousebutton|1": [I],
 "user|tabbedtextout|8": [I,I,I,S,I,I,r(I),I],
 "user|translateaccelerator|3": [I,I,U("MSG")],
 "user|translatemdisysaccel|2": [I,U("MSG")],
 "user|translatemessage|1": [U("MSG")],
 "user|transmitcommchar|2": [I,I],
 "user|ungetcommchar|2": [I,I],
 "user|unregisterclass|2": [S,I],
 "user|updatewindow|1": [I],
 "user|validaterect|2": [I,U("RECT")],
 "user|validatergn|2": [I,I],
 "user|waitmessage|0": [],
 "user|childwindowfrompoint|2": [I,U("POINTAPI")],
 "user|getclientrect|2": [I,U("RECT")],
 "user|getwindowrect|2": [I,U("RECT")],
 "user|windowfrompoint|1": [U("POINTAPI")],
 "user|lstrcmp|2": [S,S],
 "user|lstrcmpi|2": [S,S],
 "user|wvsprintf|3": [S,S,A],
 "pscript|devicemode|4": [I,I,S,S],
}
def main():
    rows = json.load(open(sys.argv[1], encoding="utf-8"))
    vb1 = json.load(open(sys.argv[2], encoding="utf-8"))
    vb1decl = json.load(open(sys.argv[3], encoding="utf-8"))
    donors = collections.defaultdict(set); dsamp = collections.defaultdict(set)
    for r in rows:
        for d in r.get("declares") or []:
            if d.get("signature_typed_complete") and d.get("nargs") is not None:
                k = f"{normdll(d.get('dll'))}|{(d.get('name') or '').lower()}|{d['nargs']}"
                donors[k].add(tuple((a["type"], a["byval"]) for a in d["arg_types"]))
                dsamp[k].add(r["name"])
    table = {}; stats = collections.Counter()
    for k, sigs in sorted(donors.items()):
        if len(sigs) != 1:
            stats["conflict_excluded"] += 1; continue
        src = "A" if len(dsamp[k]) >= 2 else "B"
        table[k] = (encode(next(iter(sigs))), len(dsamp[k]), src)
        stats[src] += 1
    for k, v in sorted(vb1.items()):
        if k in table:
            stats["C_overlap_skip"] += 1; continue
        sig = [tuple(x) for x in v["sig"]]
        table[k] = (encode(sig), len(v["samples"]), "C")
        stats["C"] += 1
    fallback = {}
    for k, sig in sorted(WINAPI_D.items()):
        spec = encode(sig)
        if k in table:
            if table[k][0] != spec:
                fallback[k] = (spec, 0, "D")
                stats["D_fallback"] += 1
            else:
                stats["D_overlap_same"] += 1
            continue
        table[k] = (spec, 0, "D")
        stats["D"] += 1
    print("stats", dict(stats), "total", len(table), "fallback", len(fallback))
    print("fallback keys", sorted(fallback))
    def dump(tbl, fn):
        items = sorted(tbl.items()); lines = []
        for i in range(0, len(items), 3):
            lines.append("    " + " ".join(f"{k!r}: {v!r}," for k, v in items[i:i+3]))
        open(fn, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    dump(table, "transfer_table_v28.py.txt")
    dump(fallback, "transfer_fallback_v28.py.txt")
    json.dump(table, open("transfer_table_v28.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    json.dump(fallback, open("transfer_fallback_v28.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    # Alias 推定表: (dll,export) -> 唯一 VB 名 (VB1 donor, name!=alias)
    alias = collections.defaultdict(set); argnames = collections.defaultdict(set)
    for r in vb1decl:
        for d in r.get("declares") or []:
            dll = normdll(d.get("dll"))
            if d.get("alias") and d["alias"].lower() != (d.get("name") or "").lower():
                alias[f"{dll}|{d['alias'].lower()}"].add(d["name"])
            export = (d.get("alias") or d.get("name") or "").lower()
            names = tuple(a.get("name") for a in d.get("args") or [])
            if export and names and all(names) and d.get("nargs") == len(names):
                argnames[f"{dll}|{export}|{len(names)}"].add(names)
    alias_u = {k: next(iter(v)) for k, v in sorted(alias.items()) if len(v) == 1}
    arg_u = {k: list(next(iter(v))) for k, v in sorted(argnames.items()) if len(v) == 1}
    print("alias unique", len(alias_u), alias_u)
    print("argnames unique", len(arg_u), "conflict", sum(1 for v in argnames.values() if len(v) > 1))
    json.dump(alias_u, open("alias_table_v28.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(arg_u, open("argnames_table_v28.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for tbl, fn in ((alias_u, "alias_table_v28.py.txt"), (arg_u, "argnames_table_v28.py.txt")):
        items = sorted(tbl.items()); lines = []
        for i in range(0, len(items), 2):
            lines.append("    " + " ".join(f"{k!r}: {v!r}," for k, v in items[i:i+2]))
        open(fn, "w", encoding="utf-8").write("\n".join(lines) + "\n")
if __name__ == "__main__":
    main()
