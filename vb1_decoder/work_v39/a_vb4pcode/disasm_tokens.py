import json,subprocess,sys
freq=json.load(open('token_freq.json'))
toks=[int(k,16) for k in freq]
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for tok in toks[lo:hi]:
 out=subprocess.run(['objdump','-D','-b','binary','-m','i8086','-M','intel',
   f'--start-address={tok:#x}',f'--stop-address={tok+0x40:#x}','/tmp/vb40016_seg4.bin'],
   capture_output=True,text=True).stdout
 lines=[l.strip() for l in out.splitlines() if ':' in l and '\t' in l]
 print(f"== {tok:04x} freq={freq[hex(tok)]}")
 for l in lines[:14]:
  parts=l.split('\t')
  print("  ",parts[0],parts[-1] if len(parts)>2 else l)
