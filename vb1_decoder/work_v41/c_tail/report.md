# 第四十一輪 C 路（敘述長尾，接手補記）

原 C 代理中斷（restart drain），patch 由整合者自其副本救回
（patch_decoder.diff 624 行），量化由整合者全語料重跑。
修法（apply1–11）：描述子統一 id 空間（溢出描述子段）、
模組跨 code segment 描述子遮罩、unknown/family token 定案、
FIELD_ADDR 統一模型、ARRAY_DESC_MATERIALIZE consumer 區分、
EXIT_BRANCH 程序尾、pending_bare 多重佇列、VARIANT binop
雙標籤剝除、OBJECT_TEMP_RELEASE、dispatch 引數彈取、
LOAD_PICTURE_FN。證據在 dis*.log/census_*.json。
效果（整合量化）：WINGEN +1,632（call_indirect 1,133→
全語料剩 2）、FIGURPIC +42；誠實降級 WEBMANIA -13、
COOK4 -1、新盲測 Socbase -110（bare 332→178 但
expr_operand_lost 30→268，守衛更嚴）。全 509 支淨 +1,769。
