# 呼叫端 push 型別追蹤（v25 B 路研究腳本；樣本只靜態分析）
import re
WIDTH={'int':2,'long':4,'string':4,'addr':4,'single':4,'double':8,
       'currency':8,'variant':4,'far':4,'unknown':None,'bool':2}
def kind_of_load(m):
    if 'ADDR' in m: return 'addr'
    if 'STRING' in m or m in ('STR_FN','SPACE_FN','LEFT_FN','RIGHT_FN',
        'MID_FN','LTRIM_FN','RTRIM_FN','CHR_FN','FORMAT_FN','STRING_FN_CODE',
        'STRING_FN_STR','UCASE_FN','LCASE_FN'): return 'string'
    if 'FARREF' in m: return 'string'  # 字串變數 far ref（待驗證）
    if 'DOUBLE' in m: return 'double'
    if 'SINGLE' in m: return 'single'
    if 'CURRENCY' in m: return 'currency'
    if 'VARIANT' in m: return 'variant'
    if 'DWORD' in m or 'LONG' in m: return 'long'
    if 'INT' in m or 'WORD' in m or 'BYTE' in m: return 'int'
    if 'FAR' in m or 'DESC' in m or 'OBJECT' in m: return 'far'
    return 'unknown'
BINOP_SUFFIX=[('_LONG','long'),('_SINGLE','single'),('_DOUBLE','double'),
              ('STR_','int'),('_INT','int'),('VARIANT_','variant')]
def track_proc(insns, declare_targets, direct_tokens, indirect_token, imap, seg_idx):
    """回傳 declare 呼叫清單 dict(desc,nargs,frame,fixups,args[kind],ok)"""
    stack=[]  # kind str
    calls=[]; frame=None; fixups=[]
    def push(k): stack.append(k)
    def pop():
        return stack.pop() if stack else 'unknown'
    for ins in insns:
        m=ins['mnemonic'] or ''; ops=ins['operands']; tok=ins['token']
        # declare / any call
        if tok in direct_tokens or tok==indirect_token:
            nargs=ops[0] if ops else 0
            tgt=ops[1] if len(ops)>1 else None
            desc=tgt if tok in direct_tokens else imap.get((seg_idx,tgt))
            args=[pop() for _ in range(nargs)][::-1] if nargs<=32 else []
            if desc in declare_targets:
                calls.append(dict(desc=desc,nargs=nargs,frame=frame,
                                  fixups=list(fixups),args=args,
                                  below=stack[-1] if stack else None))
            frame=None; fixups=[]
            push('unknown')  # 回傳值（型別後續 coerce/store 決定）
            continue
        if m=='CALL_FRAME_PUSH':
            frame=ops[0] if ops else None; fixups=[]; continue
        if m=='ARRAY/FRAME_OP':
            if frame is not None: fixups.append(ops[0] if ops else None)
            continue
        if m in ('RUNTIME_CALL_FRAME',):
            if stack: stack[-1]='string'
            continue
        if m.startswith('STRING_OP') and m!='STRING_OP_B':
            if stack: stack[-1]='string'
            continue
        if m=='STRING_OP_B':
            continue
        # coerce / convert top
        if 'INT_TO_LONG' in m or m=='COERCE_VARIANT_LONG' or 'TO_LONG' in m:
            if stack: stack[-1]='long'
            continue
        if 'TO_INT' in m or m=='COERCE_VARIANT_INT' or 'SINGLE_TO_INT' in m:
            if stack: stack[-1]='int'
            continue
        if 'TO_SINGLE' in m or 'INT_TO_SINGLE' in m:
            if stack: stack[-1]='single'
            continue
        if 'TO_DOUBLE' in m:
            if stack: stack[-1]='double'
            continue
        if 'TO_STRING' in m or 'TO_STR' in m:
            if stack: stack[-1]='string'
            continue
        if m.startswith(('COERCE_','TAG_','TYPE_DESC','PUSH_TYPE','EXPR_MARK',
                         'MARK_','NOP','BOS','BREAK_','STMT_','PROC_',
                         'END_','LOCAL_CLEANUP','ARG_FRAME','SINGLE_ARG_FRAME',
                         'DOUBLE_ARG_FRAME','DECLARE_','VARIANT_DISPATCH',
                         'PRECISION_','DO_MARK','ERR_','ON_ERROR','RESUME')):
            continue
        if m.startswith('PUSH_STRING') or m=='STRING_LITERAL':
            push('string'); continue
        if m.startswith('PUSH_LONG') or m=='PUSH_DWORD':
            push('long'); continue
        if m.startswith('PUSH_SINGLE'):
            push('single'); continue
        if m.startswith('PUSH_DOUBLE'):
            push('double'); continue
        if m.startswith('PUSH_') or m in ('PUSH_IMM16','PUSH_IMM'):
            push('int'); continue
        if m.startswith(('LOAD_','GET_PROP','LOAD')):
            if 'GET_PROP' in m:
                pop(); push('variant'); continue
            push(kind_of_load(m)); continue
        if m.startswith('STORE_') or m.startswith('SET_PROP'):
            if 'SET_PROP' in m: pop(); pop()
            else: pop()
            continue
        # binary ops
        if re.search(r'(ADD|SUB|MUL|DIV|MOD|AND|OR|XOR|EQV|IMP|CMP|_EQ|_NE|_LT|_GT|_LE|_GE|CONCAT)',m) and \
           not m.startswith(('IF_','BRANCH','SELECT')):
            b=pop(); a=pop()
            k='unknown'
            for suf,kk in BINOP_SUFFIX:
                if suf in m: k=kk; break
            if 'CONCAT' in m: k='string'
            if 'CMP' in m or '_EQ' in m or '_NE' in m: k='int'
            if k=='unknown': k=a if a==b else 'unknown'
            push(k); continue
        if m.startswith(('IF_','BRANCH','SELECT','GOTO','JUMP')):
            if m.startswith('IF_'): pop()
            continue
        if m in ('LEN_FN','LEN'):
            pop(); push('long'); continue
        if m.endswith('_FN') or m.endswith('_FN_B'):
            # 未知函式：保守不動堆疊（多數 dispatch fn pop1 push1）
            continue
        if 'NEG_' in m or 'NOT_' in m or 'ABS' in m:
            continue
        # 其餘未知：不動（census 觀察）
    return calls
