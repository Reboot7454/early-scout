# RESULT R2643

- 时间：2026-12-08 21:31 CST（Asia/Shanghai）
- provider: shared-x
- xBlocked: false（首次 UF 调用 21:23 CST 遇到共享 X 访问的 HTTP 429 限流，提示 21:27:22 CST 后恢复；这不是用户日额用尽，也不是审批拦截，未消耗读数；21:27 CST 后重试成功）
- GetXAPI: 未使用（共享 remaining 未读到 0）
- xReads: 12（主扫 10 = UF 1 条合并 from: + 薄栏 Watch 1 + 薄栏独立 KW 6 + kwCore 打新 1 + mentionsThin GIWA 1；UF 去掉 start_time 重读 1；静号 1 不占 softCap）
- remainingBefore: 约 129（首个 UF 调用后旁注 128/1000；R2642 结束约 146，中间有其他用量）
- remaining: 约 117（最后一次调用后旁注 117/1000）
- mode: tight（remaining<200）
- softCap: 10
- minSpend: 10
- silentCap: 1
- eveningReserve: 0
- ufCursor: 2233 @terenoxyz → 2273 @vintageregistry（40 号，1 条合并 from: 813 字符）。游标前进。首次带 start_time 12:30Z 返回 0，去掉时间限制重读得到 25 帖。
- fatCursors: 未读（tight）。保持 agentPad 66 @bagverse、bnAgent 15 @DualForgeBSC、elysium 278 @Mosaic_Elysium、freeMint 511 @QQAI_BNB。
- dsFallback: true（deepseek-flash 仍 401 Authentication Fails，密钥无效；本地短兜底筛选）
- docsSynced: true
- discordPeekDeferred: true（无浏览器；沿用此前）
- kwDeferred: false（六条薄栏独立 KW 都跑了；kwCore=1 花在打新；mentionsThin alloc=1 跑了 GIWA）

## 新收录

- 无。

观察但未收录（本地兜底；DeepSeek 401）：
- UF 分片：RainDrops__One GOAT 卡包、xanderterminal Spotlight 新项目（代币）、SnoozeHighRH 金库、cot__gg 每日赛果、souvenirfinance，均无新 mint 窗。
- @giwapunk（GIWAPUNK x GIWAUP 2,222 Tilekeepers，计划 GIWA 主网首日 mint，抽奖）：GIWAUP 已在库，主网日期未公布，不另建卡。
- 第三方反复提 @TheEyesBTC 12-08 22:00 UTC（=12-09 06:00 CST）免费 Ordinals，已在库，非官帖钟点。
- 静号 GO盘轮换的 mentions 基本是 Pidgin 英语 “go launch” 噪声。

## 旧卡

- The Ape Den：官帖阶段 Team 23:00 / GTD 23:30 / FCFS 次日 01:00 CST。仍在 ≤2h，但 R2642 已通知过，不重推。
- Mutant Octopus（@Octopusnfts1）：第三方列 12-09 00:00 CST，距约 2.5 小时，不在 ≤2h。
- The Eyes（@TheEyesBTC）：第三方 12-09 06:00 CST，不在 ≤2h。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## laneReads

- userFollowWatch: true（1 条合并 from:，分片 2233–2272）
- mustLe2h: true（薄栏 Watch 51 号合并为 1 条 from:，含 @ApeDenRH、@Octopusnfts1）
- 厚表: 未读（tight）
- kwThin LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet：六栏都跑了
- kwCore 打新：alloc.kwCore=1 花在打新
- mentionsThin: GIWA
- mentionsRest: alloc 0，未跑

## silentAccounts

- ran: true（仅 mentions；共享连接器无 search_users）
- seen/sentToReview/admitted/skipped: 64 / 0 / 0 / 64
- 轮换：silent_accounts.py plan --round 2643 为 GO盘（index 3）

## notify

false — 无真新收录；Ape Den ≤2h 已在 R2642 通知；无新 ≤2h 窗口；推送见下。
- pushSha: 60aadd5
