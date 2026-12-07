# RESULT R2620

- round: 2620
- at: 2026-12-08 04:57 CST (Asia/Shanghai)
- notify: true
- notifyReason: 本轮新收录 1 张：QLOCK（@qlocks_nft，Ethereum 3,333 像素挂锁 NFT），官号 2026-12-08 04:26 CST 宣布 mint 改为免费（不再需要玩游戏），每个 X 账号一个免费。无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（01:39:31–14:27 CST），不重推。
- newThisRound: ["qlock"]
- firstTimeLe2h: []
- le2hCurrent: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。QLOCK 收录判断、评分与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- tenLanes: true（薄栏独立 KW 本轮 deferred；官号/薄栏 user/tweets 覆盖 LZ/Tape/GIWA/Doge/BTC/Starknet；厚表已抽样）
- provider: getxapi
- note: 本轮为 GetXAPI 例行扫 R2620。未调用共享 Grok Bot X 工具。未改 evening_reserve=250（维持 80）。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 39.794
- getxapi.balance_total_after: 39.743（含补读 @qlocks_nft 1 次）
- getxapi.spendUsdEst: 0.051（按账户 balance_total 差额）
- getxapi.calls: 计划 50 次 user/tweets（成功 45，404 ×4：agent_raise / Orbyt3d / squeekchain / nibblewage；499 ×1：PlunderPort）+ 补读 @qlocks_nft 1 次成功 + advanced_search 打新 5 次 429；account/me 不计费
- tweetAttempts: 51
- searchAttempts: 5
- remainingBefore: 39794
- remaining: 39743
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 未改为 250（用户未批准；维持脚本默认 80）
- primaryPath: user/tweets + official HTTP
- kwDeferred: true（advanced_search 打新连续 5 次 429，硬退避 5s/15s/30s/60s 后仍失败，其余关键词 lane 立即 deferred）

## laneReads
- LayerZero KW: false（search 429 deferred；官号 LayerZero_Core 已读；PlunderPort 本轮 499 未取到）
- Tape/电路 KW: false（deferred；TapeAIAgent / Blonskr / coinop_tape / bitcointapes / TapeOutWorld 已读）
- GIWA KW: false（deferred；GIWA_by_Upbit / YeonPad / Jumak_app 已读）
- DogeEVM KW: false（deferred；DogeOS / LaikaSuperApp 已读）
- BTC KW: false（deferred；ShieldedNaka / quantum_punks / alkanesagentic / 量子系列官号 / crckit_xyz / Ord_Dropz 已读）
- Starknet KW: false（deferred；Starknet / Bramble_fi / HOKORI_QUANTUM 已读）
- kwCore打新: false（deferred，已按指令先试打新再停）

## cursors
- ufCursor: start=1662 @homma_agent → next=1712 @Ambrosiadotcom（UF_LEN=3018；计划 50，实际 user/tweets 子集 7：homma_agent、nofomopaper、agent_raise、perpsiumxyz、ClankBots、diglodeHQ、Orbyt3d；404：agent_raise / Orbyt3d 已写入 NF_skip）
- fatCursors: 按实际抽样前进：agentPad 911 @PandaBuck_ → 913 @FomLaunch（已读 PandaBuck_/Lockpad_pf）；bnAgent 310 @AugentFun → 311 @Duckslife9；elysium 219 @memesurvivor_ → 220 @kairo_market；freeMint 409 @mizukaironft → 410 @pxviks。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: advanced_search 429 已 deferred，未再打 user/search
- plannedLane: 台子/Meme（scripts/silent_accounts.py plan --round 2620，index=2，userQuery「launchpad」；全栏轮换）

## admits / updates
- **新收 qlock（QLOCK，打新栏，Ethereum）**：@qlocks_nft 官帖 2026-12-08 04:26 CST「Huge update on QLOCK - Mint is now free, no game needed to mint」；mint 页 https://qlocks.fun/mint HTTPS 200，标题「QLOCK, free mint」，描述 3,333 pixel padlocks fully on ethereum, one free pixel padlock per x account。来源：@pqsbcats 04:32 CST 转发。R2615–R2618 曾抓到 12-07 06:33 CST 的 Play-to-mint 转发但未收录；本轮因转为免费铸而新收。focus=false。官帖未给免费窗截止钟点，不按 ≤2h 计。
- **quantomgrid**：同窗续盯。白名单/GTD 仍 LIVE，截止 14:27 CST；R2615 已按首次 ≤2h 通知。本轮不重推。
- 刷新：quantum-punks 公开铸仍 live（>2h）；qbit-btc mint live（>2h）；pi-mint 窗已于 12-07 21:00 CST 结束且仍 0 份；coffee-agents 免费窗已过；schrodinger-cats 仍售罄后赠品状态；quantumguys 仍收钱包；QSI/Qubit Dogs/EQC20 官网 200 状态不变。
- 观察但未收录：@Ord_Dropz 艺术家小供给「Ghost in the Chaos」（16/51）沿用 R2619 判断不新收；@Enter_Elysium 04:23 CST 转发 LiquidV $LIQDV 预留（HyperCore），非 Elysium 部署；@Blonskr 04:19 CST DeWEB 视频；@HOKORI_QUANTUM 04:28 CST Starknet 上 Pump 评论。
- Canton/Glaze/TokenWorks 软债已刷（playground.token.works 200、canton.network 200、belikejose.cc 200、glazecorp.io 仍 429）。
- NF_skip 新增：agent_raise、Orbyt3d（UF 子集 404）。squeekchain 与 nibblewage 404 属焦点官号，未写入 NF_skip。

## push
- pushSha: 947a8e8（R2620 GetXAPI scout, new admit QLOCK）
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
