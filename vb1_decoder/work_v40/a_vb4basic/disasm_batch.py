"""批次反組譯 handler 寫入檔案（靜態）。用法: disasm_batch.py out.txt tok..."""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RUNTIME = os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL")
rt = D._Vb4RuntimeInfo(open(RUNTIME,'rb').read())
tmp = os.path.join(tempfile.gettempdir(), "vb40016_seg4_v40.bin")
open(tmp,'wb').write(rt.code)
out_path, toks = sys.argv[1], sys.argv[2:]
with open(out_path,'w') as f:
    for a in toks:
        tok = int(a,16)
        sem = D._vb4_semantic(tok)
        f.write(f"\n== {tok:04x} sem={sem} oplen={rt.token_info(tok)['oplens']}\n")
        out = subprocess.run(['objdump','-D','-b','binary','-m','i8086','-M','intel',
            f'--start-address={tok:#x}', f'--stop-address={tok+0x60:#x}', tmp],
            capture_output=True, text=True).stdout
        n=0
        for l in out.splitlines():
            if ':' in l and '\t' in l:
                parts=l.split('\t')
                f.write(f"  {parts[0].strip()} {parts[-1].strip()}\n"); n+=1
                if 'jmp    WORD PTR [si-0x2]' in l or n>=28: break
print("wrote", out_path)
