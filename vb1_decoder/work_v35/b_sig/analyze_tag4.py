import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
for r in rows:
    for p in r.get("procs",[]):
        if (p["sample"],p["name"]) in [("Spades27","seg5_Proc13"),("ICICLE.EXE","Icicle_Proc3"),("GradeBook302","seg4_Proc42"),("FS.EXE","seg4_Proc15"),("Spades27","seg5_Proc30")]:
            print("\n",p["sample"],p["name"],"mn counter",collections.Counter(p["mn"]).most_common(15))
            print("seq",list(zip(p["mn"],p["operands"]))[:40])
