#!/usr/bin/env python3
"""VB4 缺表單 probe: ffcc2d blob 逐一檢查 _vb4_parse_form_blob 拒絕原因(只靜態分析,不改主程式)。"""
import json,os,struct,sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import backup_v38_decoder as D
sel=[s for s in json.load(open(os.path.join(HERE,"sources.json")))["selected"] if s["vb_version"]==4]
out=[]
for s in sel:
    p=os.path.join(ROOT,s["exe_path"]); data=open(p,"rb").read(); ne=D.NEFile(data,os.path.basename(p))
    blobs=[]
    for seg in ne.segments:
        blob_seg=ne.segment_bytes(seg); i=0
        while True:
            i=blob_seg.find(b"\xff\xcc\x2d",i)
            if i<0: break
            blob=blob_seg[i:]
            form=D._vb4_parse_form_blob(blob,seg["index"],i)
            rec=dict(segment=seg["index"],off=i,parsed=form["name"] if form else None)
            if not form:
                # 重演拒絕條件
                try:
                    recs,anoms,start,actual,end=D._fp_parse_vb23_record_list(blob)
                    rec.update(n_recs=len(recs),anomalies=anoms[:5],actual=actual,end=end,actual_minus_end=actual-end)
                except Exception as e: rec["record_list_error"]=repr(e)
                rec["byte13"]=blob[13] if len(blob)>13 else None
                if len(blob)>=16:
                    nl=struct.unpack_from("<H",blob,14)[0]; rec["name_len"]=nl
                    rec["name_raw"]=blob[16:16+min(nl,64)].decode("latin1","replace")
                    pos=16+nl; rec["after_name"]=blob[pos:pos+8].hex()
                rec["head_hex"]=blob[:32].hex()
            blobs.append(rec); i+=4
    row=dict(name=s["name"],archive_id=s["archive_id"],blobs=blobs)
    out.append(row); print(s["name"],[(b["parsed"],b.get("name_raw"),b.get("anomalies"),b.get("actual_minus_end"),b.get("byte13"),b.get("after_name")) for b in blobs],flush=True)
json.dump(out,open(os.path.join(HERE,"probe_vb4_forms.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
