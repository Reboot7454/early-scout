# RESULT R2640

- 时间：2026-12-08 20:33 CST（Asia/Shanghai）
- provider: shared-x
- xBlocked: false（共享 X 本轮 16 次调用全部成功，没有被审批/Auto-review 拦截）
- GetXAPI: 未使用（共享 remaining 未读到 0）
- xReads: 16（UF 2 + 必盯/薄栏 Watch 2 段 + 厚表分片 1 + 薄栏独立 KW 6 + 静号 mentions 1 + kwCore 打新 1 + 薄栏 mentions 3）；主扫 15，softCap 14，多出的 1 次是厚表分片，用来让厚表继续轮转；静号 1 不占 softCap
- remainingBefore: 约 211（首个 UF 调用后旁注 210/1000；R2639 结束 244）
- remaining: 约 193（最后一批调用后旁注约 193/1000）
- mode: pace
- softCap: 14
- minSpend: 14
- silentCap: 2（实际用 1；共享连接器无 search_users）
- eveningReserve: 0（20:00 CST 后脚本为 0，未改）
- ufCursor: 2105 @Zachary_Jo8526 → 2153 @ZerothFi（48 号，uf1+uf2）。R2639 记录的 next 是 @torc_ing；其后 commit af8c8a5 把 @Zachary_Jo8526 钉到 index 2105，所以本轮从 Zachary 起。游标没有冻结。
- fatCursors: agentPad 57→66 @bagverse（nf mobster_meme）；bnAgent 6→15 @DualForgeBSC（nf LuckyAgent_bsc, Agentrocksclub, HashOre_BNB）；elysium 271→278 @Mosaic_Elysium（nf aetherinu）；freeMint 499→511 @QQAI_BNB（与本轮 UF 重复而跳过 plasticonlyclub, fomofuzz_lol, appcityhood, BaocatBSC）
- dsFallback: true（deepseek-flash 仍 401 Authentication Fails，密钥无效；本地短兜底筛选）
- docsSynced: true
- pushSha: 5fbb480
- discordPeekDeferred: true（无浏览器；沿用此前）
- kwDeferred: false（六条薄栏独立 KW 都跑了；kwCore=1 花在打新）

## 新收录

- 无。

观察但未收录（本地兜底；DeepSeek 401）：
- @projpharos：第三方称 Whitelist secured，Earth 1088。非官帖，无钟点，静号 profile_unresolved，不收。
- @Hashheadss：第三方称 Quantum Inscriptions are live，申请白名单。非官帖，不收。
- @brokepilled：第三方 “New free mint alpha”，supply 由 Fear & Greed 决定。无钟点，不收。
- @Ordcraft_World：第三方 coming soon，supply 3333，价格和日期 TBA。不收。
- @vectorwaveX：个人作品 Crypto Oracle Launchpad，Ammora SDK，GIWA Sepolia，明确 Testnet only。不是早期可操作 mint，不收。
- @QWCoin：同一文案连发 “LIVE on Solana”，R2639 已判刷屏，不收。

## 旧卡

- Ape Den：UF 分片读到官号 @ApeDenRH 17:34 CST “mint page is now LIVE on OpenSea”，阶段 Team GTD / FCFS 均免费、2,222。官帖 Dec 7 仍写 December 8 Team 15:00 / GTD 15:30 / FCFS 17:00 UTC = 23:00 / 23:30 / 次日 01:00 CST。页面上线不等于阶段开始。距 Team 23:00 CST 约 2.5 小时，不在 ≤2h，不推。
- TID-73：UF 从钉住的 @Zachary_Jo8526 起读。17:44 CST 帖只有链接，无新挖矿开窗。已在库 watching，不推。
- Yorukai：官号 19:49 CST 帖讲交易分批。关窗约 19:36 CST，R2634 已通知，不重推。
- Mutant Octopus：第三方仍列 ~16:00 UTC = 12-09 00:00 CST。距约 3.5 小时，不在 ≤2h。
- The Eyes：第三方仍指 12-08 22:00 UTC = 12-09 06:00 CST。距约 9.5 小时，不在 ≤2h。
- QuantomGrid：官网 /api/config phase=gtd，live=[gtd,public]，minted=581（R2639 573）。Public 已开，R2628 已通知，不重推。
- Quantum Koala：WL 12-09 05:00 CST、Public 12-09 07:00 CST，不在 ≤2h。
- HERD：@0xforkd 20:11 CST 讲免费铸造申请，关闭 Dec 9 11:59 UTC = 12-09 19:59 CST。申请截止，不是新开铸，不推。
- District 49：游戏内容；preview-status 仍 stage=phase-one、mintEnabled=false。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## laneReads

- userFollowWatch: true（uf1+uf2，分片 2105–2152）
- mustLe2h: true（thin1 + thin2）
- 厚表：fat1 一条独立 from:；四表均前进
- kwThin LayerZero 25 / Tape/电路 25 / GIWA 25 / DogeEVM 15 / BTC 25 / Starknet 23：六栏都跑了
- kwCore 打新 25：alloc.kwCore=1 花在打新。挖矿、台子/Meme 核心 KW 本轮没有名额，不是薄栏延后
- mentionsThin：Tape 25 / DogeEVM 25 / LayerZero 25
- mentionsRest：alloc 0，未跑

## silentAccounts

- ran: true（仅 mentions）
- seen/sentToReview/admitted/skipped: 37 / 0 / 0 / 37
- skipReasons: too_many_posts 23 / already_in_library 7 / profile_unresolved 7
- deferredHandles: yoru0409, omowale900, Raider9900, MintFable, projpharos, Hashheadss, brokepilled
- 轮换：silent_accounts.py plan --round 2640 为打新（index 0）

## notify

false — 无真新收录，无 ≤2h 新窗口。
