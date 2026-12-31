"""反組譯 VB40016 seg4 handler（靜態分析，不執行）。用法: python3 disasm_handler.py 158b 4110 ..."""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RUNTIME = os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL")
rt = D._Vb4RuntimeInfo(open(RUNTIME,'rb').read())
code = rt.code
print(f"seg4 len={len(code)} next_count={rt.next_count}")
tmp = os.path.join(tempfile.gettempdir(), "vb40016_seg4_v40.bin")
open(tmp,'wb').write(code)
for a in sys.argv[1:]:
    tok = int(a, 16)
    print(f"\n== handler 0x{tok:04x} oplen_info={rt.token_info(tok)}")
    out = subprocess.run(['objdump','-D','-b','binary','-m','i8086','-M','intel',
        f'--start-address={tok:#x}', f'--stop-address={tok+0x70:#x}', tmp],
        capture_output=True, text=True).stdout
    for l in out.splitlines():
        if ':' in l and '\t' in l:
            parts = l.split('\t')
            print("  ", parts[0].strip(), parts[-1].strip())
            if 'jmp    WORD PTR [si-0x2]' in l or 'jmp    WORD PTR [si-2]' in l:
                break
