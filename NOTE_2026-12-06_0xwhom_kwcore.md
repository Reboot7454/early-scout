# 2026-12-06 watch + kwCore fix（非雷达轮 RESULT）

用户 t564u 接受两项改动（@0xwhom / Qubit Cats 漏扫后）：

1. 必盯 `@0xwhom` → `meta.freeMintWatch.accounts`（插在 fat cursor `lichward_` / nextStart=302 之后 index 303，不重置游标）+ `meta.userFollowWatch.accounts`（名单末尾追加，cursor=395 不重置）。不建新卡、不进 newThisRound / focusIds。
2. `scripts/x_budget.py`：tight overflow 后 `kwCore`≥1；near-exhausted softCap≥6 留 1×打新；zero-x 仍全 0。ROUTINE_PROMPT.txt / HANDOFF.md 写明：`alloc.kwCore>=1` 时本轮必须实跑打新。

docsSynced=true（`bash scripts/sync_docs_panel.sh`）。未改 RESULT_R2562.md。
