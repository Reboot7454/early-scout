# RESULT R2639

- 时间：2026-12-08 20:00 CST（Asia/Shanghai）
- provider: shared-x
- xBlocked: false（共享 X 本轮 19 次调用全部成功，没有被审批/Auto-review 拦截）
- GetXAPI: 未使用（共享 remaining 未读到 0）
- xReads: 19（UF 2 + 必盯/薄栏 Watch 2 段 + 厚表分片 1 + 薄栏独立 KW 6 + 静号 mentions 1 + kwCore 3 + 薄栏 mentions 3 + 其余 mentions 1）；主扫 18 = softCap，静号 1 不占 softCap
- remainingBefore: 约 263（首个 UF 调用后旁注 262/1000；R2638 结束 292，两轮之间其他使用约 29）
- remaining: 244（最后一批调用后旁注 244/1000；263−244=19，与本轮 19 次一致）
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2（实际用 1；共享连接器无 search_users）
- eveningReserve: 80（未改）
- ufCursor: 2057 @TosheezNFT → 2105 @torc_ing（48 号，uf1+uf2，无 NF 跳过）
- fatCursors: agentPad 49→57 @koaidotfun；bnAgent 0→6 @GANGAGENT_；elysium 265→271 @Elypx402；freeMint 491→499 @bons_world（@BGYC_RH 与本轮 UF 分片重复，已跳过）
- dsFallback: true（deepseek-flash 仍 401 Authentication Fails，密钥无效；本地短兜底筛选）
- docsSynced: true
- pushSha: ebf051c
- discordPeekDeferred: true（无浏览器；沿用此前）
- kwDeferred: false（六条薄栏独立 KW 都跑了；kwCore=3 = 打新 + 挖矿 + 台子/Meme，含打新）

## 新收录

- 无。

观察但未收录（本地兜底；DeepSeek 401）：
- @landingpadfun（Landing Pad）：官号 bio 写 Public test on devnet；15:36 CST 帖称 launchpad 仍在测试网、未审计，并给出 pump 风格 CA。不是早期可操作 mint，观察。
- @RGBVOX：第三方 @shuvoo45 抽奖帖，supply 6666，WL/GTD freemint，public $5，mint date 11 Dec，launchpad TBA。非官帖，不是 ≤2h，不收。
- @qpadstarknet：多个第三方回复称 Starknet launchpad is live。静号过滤器 profile_unresolved，延后，不收录。
- @QWCoin：同一文案连发 7 次 “LIVE on Solana”，2013 年号、45 粉，像刷屏，不收。
- @layeredlightart：第三方 12-07 mint 回顾，昨天的 drop，不收。
- @tonfish_tg：第三方 KOL 喊 upcoming launchpad，无钟点，不收。

## 旧卡

- Yorukai：官号 19:49 CST 帖讲交易分批，不是新开铸窗。此前 19:14 CST “22 minutes left until mint closes”（约 19:36 CST 关窗）。R2634 已通知，不重推。
- Mutant Octopus：官号在 UF 分片中未返回新帖。第三方仍列 ~16:00 UTC = 12-09 00:00 CST。距约 4 小时，不在 ≤2h。
- Ape Den：第三方仍列 Team 15:00 · GTD 15:30 · FCFS 17:00 UTC = 23:00 CST 起。距约 3 小时，不在 ≤2h。
- The Eyes：第三方仍指 12-08 22:00 UTC = 12-09 06:00 CST。距约 10 小时，不在 ≤2h。
- QuantomGrid：官网 /api/config phase=gtd，live=[gtd,public]，minted=573（R2638 557）。Public 已开，R2628 已通知，不重推。
- Quantum Koala：WL 12-09 05:00 CST、Public 12-09 07:00 CST，无新官帖，不在 ≤2h。
- Quantum Clowns：仍为 17:46 CST WL 帖，无开铸钟点。
- Tosheez：官号 Save the date December 19th，已在库，非 ≤2h。
- District 49：游戏内容；preview-status 仍 stage=phase-one、mintEnabled=false。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## laneReads

- userFollowWatch: true（uf1+uf2，分片 2057–2104）
- mustLe2h: true（thin1 + thin2）
- 厚表：fat1 一条独立 from:，0 帖；四表均前进
- kwThin LayerZero 22 / Tape/电路 25 / GIWA 25 / DogeEVM 2 / BTC 25 / Starknet 1：六栏都跑了
- kwCore 打新 25 / 挖矿 1 / 台子/Meme 4：含打新
- mentionsThin：GIWA 25 / BTC 25 / Starknet 25（Starknet mentions 与静号 mentions 查询相同，各计 1 次）
- mentionsRest：台子/Meme 25

## silentAccounts

- ran: true（仅 mentions）
- seen/sentToReview/admitted/skipped: 32 / 0 / 0 / 32
- skipReasons: too_many_posts 8 / already_in_library 3 / profile_unresolved 10 / deferred_overflow 11
- 轮换：按 silent_accounts.py plan --round 2639 跑 Starknet（index 10）。

## notify

false — 无真新收录，无 ≤2h 新窗口。
