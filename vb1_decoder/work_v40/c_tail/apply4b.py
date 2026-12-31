import io
p='vb1_decoder.py'; s=io.open(p,encoding='utf-8').read()
old='''        elif m == "ENVIRON_FN":
            push(f"Environ$({pop('environ')})", 2)
            stats["environ_fn"] += 1'''
assert s.count(old)==1
new=old+'''
        elif m == "ENVIRON_FN_IDX":
            # v40C dispatch id7：Environ$(索引) 回第 n 條環境字串
            push(f"Environ$({pop('environ_idx')})", 2)
            stats["environ_fn_idx"] += 1
        elif m == "FILEATTR_FN":
            # v40C dispatch id82：FileAttr(檔案號, 型別) 回 Long
            _t = pop("fileattr_type")
            _f = pop("fileattr_file")
            push(f"FileAttr({_f}, {_t})", 2)
            stats["fileattr_fn"] += 1'''
s=s.replace(old,new)
io.open(p,'w',encoding='utf-8').write(s)
print('ok')
