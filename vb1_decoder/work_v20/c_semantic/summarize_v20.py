#!/usr/bin/env python3
"""合併 verdicts_v20.json（主抽查 seed 20270109，v19 輸出）與 verdicts_v20_paired.json
（配對 seed 20270102）算未加權/分層加權率，與第十三輪抽查
（第十二輪輸出，95.1%）對照。加權分母=已抽層母體，殘差層另列。
另算分層比例近似標準誤（忽略 fpc，n_h=1 層以 p(1-p) 近似）供 95% CI，
小樣本點估計誠實標示用。"""
import json, collections, os, math
HERE=os.path.dirname(os.path.abspath(__file__))
BASE={"vb2":0.9387,"vb3":0.9544,"vb23":0.9506,"vb1":0.8008}  # 第十三輪主抽查 seed20270102（第十二輪輸出）加權可接受率；VB1 新母體反事實基線 0.9374

def summarize(suffix):
    manual=json.load(open(os.path.join(HERE,f"manual_samples_v20{suffix}.json"),encoding="utf-8"))
    verdicts=json.load(open(os.path.join(HERE,f"verdicts_v20{suffix}.json"),encoding="utf-8"))
    pools=json.load(open(os.path.join(HERE,f"pools_v20{suffix}.json"),encoding="utf-8"))["pools"]
    assert {s["id"] for s in manual}==set(verdicts), suffix
    out={}
    for ver,prefix in ((1,"VB1"),(2,"VB2"),(3,"VB3")):
        rows=[s for s in manual if s["version"]==ver]
        cnt=collections.Counter(verdicts[s["id"]][0] for s in rows)
        by=collections.defaultdict(list)
        for s in rows: by[s["category"]].append(s)
        wcnt=collections.Counter(); wtot=0; var=0.0
        for cat,lst in by.items():
            pool=pools[f"{prefix}:{cat}"]; wtot+=pool
            c=collections.Counter(verdicts[s["id"]][0] for s in lst)
            for k,v in c.items(): wcnt[k]+=pool*v/len(lst)
        for cat,lst in by.items():
            pool=pools[f"{prefix}:{cat}"]; W=pool/wtot
            # 變異數用 Jeffreys 平滑 p，避免全對/全錯層 SE=0 假象（點估計不平滑）
            p=(sum(1 for s in lst if verdicts[s["id"]][0]!="error")+0.5)/(len(lst)+1)
            var+=W*W*p*(1-p)/max(len(lst)-1,1)
        se=math.sqrt(var); rate=(wcnt["correct"]+wcnt["identity"])/wtot
        out[f"vb{ver}"]={"n":len(rows),"counts":dict(cnt),
            "acceptable_rate":round((cnt["correct"]+cnt["identity"])/len(rows),4),
            "error_rate":round(cnt["error"]/len(rows),4),
            "weighted_pool":wtot,"restored_total":pools[f"{prefix}:restored_total"],
            "residual_pool":pools[f"{prefix}:restored_total"]-wtot,
            "weighted_counts":{k:round(v,1) for k,v in wcnt.items()},
            "weighted_acceptable_rate":round(rate,4),
            "weighted_se_approx":round(se,4),
            "weighted_ci95_approx":[round(max(0,rate-1.96*se),4),round(min(1,rate+1.96*se),4)],
            "baseline_weighted_acceptable":BASE[f"vb{ver}"],
            "by_category":{cat:{"n":len(lst),"pool":pools[f"{prefix}:{cat}"],
                **dict(collections.Counter(verdicts[s["id"]][0] for s in lst))}
                for cat,lst in sorted(by.items())}}
    rows=[s for s in manual if s["version"] in (2,3)]
    cnt=collections.Counter(verdicts[s["id"]][0] for s in rows)
    wtot=out["vb2"]["weighted_pool"]+out["vb3"]["weighted_pool"]
    wacc=sum(out[f"vb{v}"]["weighted_acceptable_rate"]*out[f"vb{v}"]["weighted_pool"] for v in (2,3))/wtot
    # VB2+VB3 合併 SE：兩母體獨立，依加權池比例合成
    var=sum((out[f"vb{v}"]["weighted_pool"]/wtot)**2*out[f"vb{v}"]["weighted_se_approx"]**2 for v in (2,3))
    se=math.sqrt(var)
    out["vb23"]={"n":len(rows),"counts":dict(cnt),
        "acceptable_rate":round((cnt["correct"]+cnt["identity"])/len(rows),4),
        "weighted_pool":wtot,"weighted_acceptable_rate":round(wacc,4),
        "weighted_se_approx":round(se,4),
        "weighted_ci95_approx":[round(max(0,wacc-1.96*se),4),round(min(1,wacc+1.96*se),4)],
        "baseline_weighted_acceptable":BASE["vb23"]}
    # 雙軌：VB1 新母體（註解不計 restored，v13 起）comment_only 層移出母體重算；
    # 與舊母體 80.1% 不可直接比，新母體基線為 v13 反事實 93.74%
    vb1=out["vb1"]; cc=vb1["by_category"].get("comment_only")
    if cc:
        wtot2=vb1["weighted_pool"]-cc["pool"]
        werr2=vb1["weighted_counts"].get("error",0)-cc["pool"]*cc.get("error",0)/cc["n"]
        out["vb1_counterfactual_no_comment"]={
            "weighted_pool":wtot2,
            "weighted_acceptable_rate":round(1-werr2/wtot2,4) if wtot2 else None,
            "note":"VB1 新母體（註解不計 restored）雙軌值；基線 v13 反事實 0.9374"}
    out["error_codes"]=dict(collections.Counter(
        verdicts[s["id"]][1] for s in manual if verdicts[s["id"]][0]=="error").most_common())
    out["error_detail"]=[{"id":s["id"],"sample":s["sample"],"proc":s["proc"],"off":s["off"],
        "category":s["category"],"text":s["text"],"code":verdicts[s["id"]][1],
        "reason":verdicts[s["id"]][2]} for s in manual if verdicts[s["id"]][0]=="error"]
    return out

result={"primary_seed_20270109":summarize(""),
        "paired_seed_20270102":summarize("_paired")}
json.dump(result,open(os.path.join(HERE,"verdict_stats_v20.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(json.dumps(result,ensure_ascii=False,indent=1))
