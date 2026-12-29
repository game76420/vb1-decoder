# 呼叫端引數型別追蹤 v2（v25 B 路）
import re, itertools
def kind_of_load(m):
    if 'ADDR' in m: return 'addr'
    if 'STRING' in m: return 'string'
    if 'FARREF' in m: return 'string'
    if 'DOUBLE' in m: return 'double'
    if 'SINGLE' in m: return 'single'
    if 'CURRENCY' in m: return 'currency'
    if 'VARIANT' in m: return 'variant'
    if 'DWORD' in m or 'LONG' in m: return 'long'
    if 'INT' in m or 'WORD' in m or 'BYTE' in m: return 'int'
    if 'FAR' in m or 'DESC' in m or 'OBJECT' in m: return 'far'
    return 'unknown'
def track_proc(insns, declare_targets, direct_tokens, indirect_token, imap, seg_idx):
    stack=[]; calls=[]; frame=None; fixups=[]; after_bos=False; pending_temp=None
    def push(k): stack.append(k)
    def pop(): return stack.pop() if stack else 'unknown'
    for ins in insns:
        m=ins['mnemonic'] or ''; ops=ins['operands']; tok=ins['token']
        if m.startswith('BOS'):
            after_bos=True; frame=None; fixups=[]; continue
        if tok in direct_tokens or tok==indirect_token:
            nargs=ops[0] if ops else 0
            tgt=ops[1] if len(ops)>1 else None
            desc=tgt if tok in direct_tokens else imap.get((seg_idx,tgt))
            popped=[pop() for _ in range(nargs)][::-1] if nargs<=32 else []
            if desc in declare_targets:
                calls.append(dict(desc=desc,nargs=nargs,frame=frame,
                                  fixups=list(fixups),popped=popped,
                                  below=stack[-1] if stack else None))
            frame=None; fixups=[]; pending_temp=None
            push('callresult'); after_bos=False; continue
        if m=='CALL_FRAME_PUSH' or m=='CALL_DESC':
            frame=ops[0] if ops else None; fixups=[]; continue
        if m in ('ARRAY/FRAME_OP','ARRAY_BOUNDS'):
            if frame is not None: fixups.append(ops[0] if ops else None)
            continue
        if m=='LOAD_LOCAL_VARIANT_ADDR':
            continue
        if m=='DECLARE_FARCALL':
            if stack and stack[-1]!='return': stack[-1]='string'
            continue
        if m=='DECLARE_ARG_FRAME':
            if stack and stack[-1]!='return': stack[-1]='string'
            continue
        if m=='RUNTIME_CALL_FRAME':
            if pending_temp is not None:
                push('temp:'+pending_temp); pending_temp=None
            elif stack and stack[-1] not in ('return',):
                # 字串引數原地轉換標記（僅當頂為 string/far/variant/unknown）
                if stack[-1] in ('string','far','variant','unknown','callresult'):
                    stack[-1]='string'
            continue
        if m.startswith('STRING_OP') and m!='STRING_OP_B':
            if stack: stack[-1]='string'
            continue
        if m=='STRING_OP_B': continue
        if 'STORE' in m and 'VARIANT' in m:
            pending_temp=pop(); continue
        if after_bos and m in ('PUSH_0','PUSH_0B','PUSH_0C'):
            push('return'); after_bos=False; continue
        after_bos=False
        if 'INT_TO_LONG' in m or m=='COERCE_VARIANT_LONG' or 'TO_LONG' in m:
            if stack: stack[-1]='long'
            continue
        if 'TO_INT' in m or m=='COERCE_VARIANT_INT' or 'SINGLE_TO_INT' in m:
            if stack: stack[-1]='int'
            continue
        if 'TO_SINGLE' in m:
            if stack: stack[-1]='single'
            continue
        if 'TO_DOUBLE' in m:
            if stack: stack[-1]='double'
            continue
        if 'COERCE_VARIANT_STRING' in m or 'TO_STRING' in m:
            if stack: stack[-1]='string'
            continue
        if m.startswith(('COERCE_','TAG_','TYPE_DESC','PUSH_TYPE','EXPR_MARK',
                         'MARK_','NOP','BREAK_','STMT_','PROC_','END_',
                         'LOCAL_CLEANUP','ARG_FRAME','SINGLE_ARG_FRAME',
                         'DOUBLE_ARG_FRAME','DECLARE_','VARIANT_DISPATCH',
                         'PRECISION_','DO_MARK','ERR_','ON_ERROR','RESUME',
                         'CONTROL_REF','TYPE_')):
            continue
        if m.startswith('PUSH_STRING'):
            push('string'); continue
        if m.startswith('PUSH_LONG'):
            push('long'); continue
        if m.startswith('PUSH_SINGLE'):
            push('single'); continue
        if m.startswith('PUSH_DOUBLE'):
            push('double'); continue
        if m.startswith('PUSH_'):
            push('int'); continue
        if 'GET_PROP' in m:
            pop(); push('variant'); continue
        if m.startswith('LOAD'):
            push(kind_of_load(m)); continue
        if m.startswith('STORE_'):
            pop(); continue
        if 'SET_PROP' in m:
            pop(); pop(); continue
        if re.search(r'(ADD|SUB|MUL|DIV|MOD|AND|OR|XOR|CMP|_EQ|_NE|_LT|_GT|_LE|_GE|CONCAT)',m) \
           and not m.startswith(('IF_','BRANCH','SELECT')):
            b=pop(); a=pop(); k='unknown'
            if 'CONCAT' in m: k='string'
            elif 'CMP' in m or '_EQ' in m or '_NE' in m or '_LT' in m or '_GT' in m: k='int'
            elif '_LONG' in m: k='long'
            elif '_SINGLE' in m: k='single'
            elif '_DOUBLE' in m: k='double'
            elif '_INT' in m: k='int'
            elif 'VARIANT_' in m: k='variant'
            elif a==b: k=a
            push(k); continue
        if m.startswith('IF_'):
            pop(); continue
        if m in ('LEN_FN',):
            pop(); push('long'); continue
        if m in ('VAL_FN',):
            pop(); push('double'); continue
        # 其餘不動
    return calls

KIND_WIDTHS={'int':{2},'bool':{2},'long':{4},'string':{4},'addr':{4},
 'single':{4},'double':{8},'currency':{8},'variant':{2,4,8},
 'far':{2,4},'unknown':{2,4,8},'callresult':{2,4,8},'return':set()}
def solve_widths(nargs,frame,fixups,kinds):
    """kinds 長度 nargs（缺項以 None 補）。回傳所有可行 widths tuple。"""
    if frame is None or nargs==0:
        return [()] if nargs==0 and frame in (0,None) else []
    sols=[]
    kind_opts=[]
    for k in kinds:
        base=(k or 'unknown')
        is_temp=base.startswith('temp:')
        while base.startswith('temp:'): base=base[5:]
        opts=set(KIND_WIDTHS.get(base,{2,4,8}))
        if is_temp and base in ('int','long','variant','unknown','callresult'):
            opts={2,4}
        kind_opts.append(sorted(opts))
    for widths in itertools.product(*kind_opts):
        if sum(widths)!=frame: continue
        # reverse layout starts
        starts=[]; acc=0
        for i in range(nargs-1,-1,-1):
            starts.append((i,acc)); acc+=widths[i]
        start_of=dict(starts)
        # fixup 必須恰為 string-actual 引數起點集合的子集/等集?
        # string kind 引數必須有 fixup；fixup 引數寬度必須4
        ok=True
        for i,k in enumerate(kinds):
            base=(k or '');
            while base.startswith('temp:'): base=base[5:]
            if base=='string' and start_of[i] not in fixups: ok=False
        for f in fixups:
            if f not in start_of.values(): ok=False
            else:
                i=[j for j,s in start_of.items() if s==f][0]
                if widths[i]!=4: ok=False
        if ok: sols.append(widths)
    return sols
