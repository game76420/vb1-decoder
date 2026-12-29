#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十二輪 D 語意抽查判定固化（seed 20270112）。
口徑同 v21：VB2/VB3 身分名判 identity、可接受=correct+identity；
VB1 真名判 correct（推測明標者同 v21 判 correct）；錯誤逐句理由。
逐句人工對照 token/operand 與前後敘述（manual_samples_v22.txt）。"""
import json, collections
samples = json.load(open("manual_samples_v22.json", encoding="utf-8"))
errors = {
 "VB2-102": ["error", "E_BARE_FRAGMENT_END_STMT",
   "Icicle Icicle_Proc0 @0x460 END_STMT（End）渲染為堆疊殘留裸片段 "
   "var_seg5_009a(0, 4)（源自 @0x324 GET_PROP_FIELD_GUESS partial 句殘留）；"
   "同形句 @0x324 已降 partial，殘留副本 @0x460 逃過 R2 裸 ident 守衛"
   "（含括號）與 pending_bare（深度未增）計 restored"],
 "VB1-024": ["error", "return_exit_confusion", "VB1 Return/Exit 種類未定（歷輪已知）"],
 "VB1-025": ["error", "return_exit_confusion", "VB1 Return/Exit 種類未定（歷輪已知）"],
 "VB1-026": ["error", "return_exit_confusion", "VB1 Return/Exit 種類未定（歷輪已知）"],
 "VB1-027": ["error", "return_exit_confusion", "VB1 Return/Exit 種類未定（歷輪已知）"],
 "VB1-035": ["error", "comment_counted_restored", "舊母體註解層（新口徑不計 restored）"],
 "VB1-036": ["error", "comment_counted_restored", "舊母體註解層（新口徑不計 restored）"],
}
verdicts = {}
for s in samples:
    if s["id"] in errors:
        verdicts[s["id"]] = errors[s["id"]]
    elif s["version"] == 1:
        verdicts[s["id"]] = ["correct", None, "真名/推測明標，token 對照一致"]
    else:
        verdicts[s["id"]] = ["identity", None, "身分名可接受，token/operand 對照一致"]
json.dump(verdicts, open("verdicts_v22.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(collections.Counter(v[0] for v in verdicts.values()), len(verdicts))
