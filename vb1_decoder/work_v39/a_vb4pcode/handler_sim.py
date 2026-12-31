"""VB40016 seg4 handler 符號模擬 prototype（靜態分析，不執行）。"""
import sys,struct
sys.path.insert(0,'.')
import vb1_decoder as D
data=open("../../work_v38/personal_src/runtime/VB40016.DLL",'rb').read(); _ne=D.NEFile(data)
CODE=_ne.segment_bytes(_ne.segments[3])

def _insn(code,pc):
    r=D.insn_len(code,pc)
    if r is not None: return r
    i=pc
    while i<len(code) and code[i] in (0x26,0x2e,0x36,0x3e,0xf0,0xf2,0xf3): i+=1
    if i>=len(code): return None
    op=code[i]
    if op in (0xc4,0xc5,0x82):
        n=D._modrm_len(code,i+1)
        return (i-pc+1+n+(1 if op==0x82 else 0),'modrm_op',(op,code[i+1]))
    if op==0x9a: return (i-pc+5,'call_far',None)
    if op==0xea: return (i-pc+5,'jmp_far',None)
    if op==0x0f and i+1<len(code) and 0x80<=code[i+1]<=0x8f:
        return (i-pc+4,'jcc16',struct.unpack_from('<h',code,i+2)[0])
    if op in (0x06,0x07,0x0e,0x16,0x17,0x1e,0x1f,0x27,0x2f,0x37,0x3f,0x60,0x61,
              0x98,0x99,0x9b,0x9c,0x9d,0x9e,0x9f,0xc9,0xcc,0xcf,0xf4,0xf5,0xf8,0xf9,0xfa,0xfb,0xfc,0xfd):
        return (i-pc+1,'one_byte',op)
    return None

# si symbolic: (const, coeff) meaning advance = const + coeff*op0 ; None = variable
# ax/cx symbolic: None unknown, ('imm',v), ('op0',shift) value=op0>>shift, ('op0',0)=op0
def simulate(token, code=CODE, max_states=600):
    if token<0 or token>=len(code): return {'terminals':[('oob',None)],'calls':[]}
    # state: pc, si, di_imm, ax, cx
    stack=[(token,(0,0),None,None,None,(),(),None)]; seen=set(); terminals=[]; calls=[]
    while stack and len(seen)<max_states:
        pc,si,di,ax,cx,stk,ret,saved=stack.pop()
        key=(pc,si,di,ax,cx,stk,ret,saved)
        if key in seen: continue
        seen.add(key)
        if pc<0 or pc>=len(code): terminals.append(('oob',si)); continue
        if code[pc:pc+3]==b'\xff\x64\xfe':
            terminals.append(('next',si)); continue
        r=_insn(code,pc)
        if r is None: terminals.append(('unknown_insn',si,pc)); continue
        ln,cls,det=r; nxt=pc+ln
        i=pc
        while code[i] in (0x26,0x2e,0x36,0x3e,0xf0,0xf2,0xf3): i+=1
        op=code[i]
        def push(pc2,si2=si,di2=di,ax2=ax,cx2=cx,stk2=stk,ret2=ret,saved2=saved): stack.append((pc2,si2,di2,ax2,cx2,stk2,ret2,saved2))
        if cls=='add_si':
            push(nxt,(si[0]+det,si[1]) if si else None); continue
        if cls=='sub_si':
            push(nxt,(si[0]-det,si[1]) if si else None); continue
        if cls=='inc_r' and det==6:
            push(nxt,(si[0]+1,si[1]) if si else None); continue
        if cls=='dec_r' and det==6:
            push(nxt,(si[0]-1,si[1]) if si else None); continue
        if cls=='mov_r16_imm':
            reg=op-0xb8
            push(nxt,di2=det if reg==7 else di,
                 ax2=('imm',det) if reg==0 else ax,
                 cx2=('imm',det) if reg==1 else cx); continue
        if op in (0xeb,0xe9):
            tgt=nxt+det
            if tgt==0x3dc5: terminals.append(('error',si))
            else: push(tgt)
            continue
        if 0x70<=op<=0x7f:
            disp=struct.unpack_from('<b',code,i+1)[0]
            push(nxt); push(nxt+disp); continue
        if cls=='jcc16':
            push(nxt); push(nxt+det); continue
        if op==0xe2:  # loop
            disp=struct.unpack_from('<b',code,i+1)[0]
            if cx and cx[0]=='imm':
                if cx[1]>1: push(nxt+disp,cx2=('imm',cx[1]-1))
                push(nxt,cx2=('imm',0))
            elif cx and cx[0]=='op0':
                # iterations = op0>>shift; body advance per iter unknown here:
                # si at loop head vs now: caller pattern body advance=2,shift=1
                # mark: fallthrough with coeff += 1 if shift==1 (2 bytes/iter)
                if si and cx[1]==1:
                    push(nxt,si2=(si[0]-2,si[1]+1),cx2=('imm',0))
                else:
                    push(nxt,si2=None,cx2=('imm',0))
            else:
                push(nxt,si2=None,cx2=('imm',0))
            continue
        if op in (0xe0,0xe1,0xe3):
            disp=struct.unpack_from('<b',code,i+1)[0]
            push(nxt,si2=None); continue
        if op==0xe8:
            tgt=nxt+det; calls.append(tgt)
            if 0xe40<=tgt<0x4b00 and len(ret)<2:
                push(tgt,ret2=ret+(nxt,))
            else:
                push(nxt)
            continue
        if op==0x9a:
            calls.append('far'); push(nxt); continue
        if op==0xea: terminals.append(('far_jmp',si)); continue
        if op in (0xc3,0xc2) and ret:
            push(ret[-1],ret2=ret[:-1]); continue
        if op in (0xc3,0xcb,0xc2,0xca): terminals.append(('ret',si)); continue
        if cls in ('jmp_rm','call_rm'):
            modrm=det; mod,reg,rm=modrm>>6,(modrm>>3)&7,modrm&7
            if cls=='jmp_rm' and mod==3 and rm==7 and di is not None:
                push(di); continue
            if cls=='call_rm':
                calls.append('rm'); push(nxt); continue
            if cls=='jmp_rm' and pc<i and code[pc]==0x2e and mod==2:
                disp=struct.unpack_from('<h',code,i+2)[0]
                tbl=(nxt+disp)&0xffff
                # table of continuation offsets; explore plausible entries
                pushed=0
                for k in range(18):
                    if tbl+k*2+2>len(code): break
                    ent=struct.unpack_from('<H',code,tbl+k*2)[0]
                    if 0xe40<=ent<0x4b00:
                        push(ent); pushed+=1
                if pushed: continue
            terminals.append(('jmp_rm',si,pc)); continue
        # symbolic register updates
        ax2,cx2,si2=ax,cx,si
        if i+1<len(code) and op in (0x89,0x8b,0x01,0x03,0x29,0x2b,0x31,0x33,0x87,0x8f,0xd1,0xd3,0xc1):
            m=code[i+1]; mod,reg,rm=m>>6,(m>>3)&7,m&7
            # mov ax,[si] / mov cx,[si] at si delta (0,0): reg dest, rm=4 ([si]), mod=0
            if op==0x8b and mod==0 and rm==4 and si==(0,0):
                if reg==0: ax2=('op0',0)
                elif reg==1: cx2=('op0',0)
            # add si,[si] 03 34 ; add si,ax 03 f0
            elif op==0x03 and mod==3 and reg==6 and rm==0 and ax==('op0',0) and si:
                si2=(si[0],si[1]+1)
            elif op==0x03 and mod==0 and reg==6 and rm==4 and si==(0,0):
                si2=(0,1)
            elif op in (0xd1,0xc1) and mod==3 and rm==1 and reg==5:  # shr cx,1/imm
                if cx and cx[0]=='op0': cx2=('op0',cx[1]+1)
                elif cx and cx[0]=='imm': cx2=('imm',cx[1]>>1)
            else:
                dest=None
                if op in (0x89,0x01,0x29,0x31,0x8f): dest=rm if mod==3 else None
                elif op in (0x8b,0x03,0x2b,0x33): dest=reg
                elif op==0x87: dest=rm if mod==3 else reg
                if dest==6: si2=None
                if dest==0: ax2=None
                if dest==1: cx2=None
        stk2=stk
        if op==0x51: stk2=stk+(cx,)
        if op==0x5e: si2=None
        if op==0x58: ax2=None
        if op==0x59:
            cx2=stk[-1] if stk else None; stk2=stk[:-1]
        if op in (0xa4,0xa5,0xac,0xad): si2=None  # movs/lods advance si; stos advances di only
        saved2=saved
        if code[i:i+2] in (b'\x8b\xde',b'\x8b\xd6'): saved2=si  # mov bx,si / mov dx,si
        if code[i:i+2] in (b'\x8b\xf3',b'\x8b\xf2'): si2=saved  # mov si,bx / mov si,dx
        push(nxt,si2=si2,ax2=ax2,cx2=cx2,stk2=stk2,saved2=saved2)
    return {'terminals':terminals,'calls':calls,'states':len(seen)}
if __name__=='__main__':
    for tok in [0x0f92,0x1069,0x32c8,0x1474,0x147c,0x226e,0x2265,0x3308,0x1830,0x2214,0x220b,0x1675,0x2925]:
        print(hex(tok),simulate(tok))
