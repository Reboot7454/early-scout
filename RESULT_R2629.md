# RESULT R2629

- round: 2629
- at: 2026-12-08 13:48 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid Public 14:27 CST（距约 0.6 小时，≤2h）已在 R2628 首次通知，同窗不重推；官网 /api/config 指向官帖仍为 2130166693511237874（13:04:50 CST），公开嵌入复核内容未变。District 49 17:00 CST FREE mint 距约 3.2 小时，不是 ≤2h。
- newThisRound: []
- firstTimeLe2h: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。
- discordPeekDeferred: true（沿用 R2625 后 07:56 CST 补 Peek 撞 Discord 登录墙 loginWall=true 的结论；本轮未再开浏览器）
- docsSynced: true
- provider: shared-x（08:00 CST 后按授权；本轮实际 0 次共享 X 读取）
- xBlocked: true
- blockedReason: 共享 Grok Bot X 连接器读取（search_posts_all，必盯 quantumgrid21/qlocks_nft/quantum_punks）在执行前被审批卡过期拦截，未执行、未计费；工具要求本轮不再重试该调用。连续第四轮（R2626、R2627、R2628、R2629）。
- getxapi: 未使用。08:00 CST 后例行 scout 不烧 GetXAPI；仅共享 1000 用尽后才允许作后备，本轮共享未被证明用尽（调用被拦截，未拿到 remaining）。
- 公开嵌入补漏：cdn.syndication.twimg.com/tweet-result 复核 QuantomGrid 官帖 2130166693511237874（13:04:50 CST）、District 49 官帖 2130058109053784121（05:53:22 CST）、QLOCK 官帖 2130036285725090252（04:26:39 CST），内容均未变；QuantomGrid 官网 config 的 post 字段仍指向同一官帖（无更新帖）。syndication timeline-profile 429、nitter RSS 410。

## X quota
- shared remainingBefore: 未知（调用被拦截）
- shared remaining: 未知
- xReads: 0
- softCap: 28（python3 scripts/x_budget.py 1000；mode=ample）
- minSpend: 20
- silentCap: 2
- mode: ample
- evening_reserve: 维持 80
- kwDeferred: true（全部关键词 lane 未跑：共享 X 被拦截）

## laneReads
- userFollowWatch 分片: false
- 必盯/≤2h: false（共享 X）；QuantomGrid / District 49 / QLOCK 官帖经公开嵌入复核
- LayerZero KW / Tape/电路 KW / GIWA KW / DogeEVM KW / BTC KW / Starknet KW: false
- 静号补漏: false（silentAccounts.ran=false，seen/sentToReview/admitted/skipped=0）
- kwCore打新: false
- 薄栏 mentions: false
- 其余 mentions / Discord Peek: deferred

## cursors（冻结，不前进）
- ufCursor: 仍 1814 @radiance_meme
- fatCursors: agentPad 3 @Seethebsc；bnAgent 316 @EncoreCards；elysium 225 @aethermeme；freeMint 423 @Gloopix_
- silentRotation: 保留 GIWA（index 7）

## admits / updates
- 新收录：无。
- QuantomGrid：官网 /api/config phase=gtd，live=[gtd,wl]，public 开始 06:27 UTC=14:27 CST；minted=103（R2628 为 96），minting=15。R2628 已首次通知 Public ≤2h，不重推。focus 不变 false。
- District 49：district49.xyz 与 /mint HTTPS 200，页面有 MINT NOW 按钮，但 /api/mint 返回 PREVIEW_BACKEND_NOT_CONNECTED（mint 服务未接入），不算已开；仍按 17:00 CST 官帖，距约 3.2 小时。
- 独立 HTTP：quantomgrid.com / /launchpad / /check 200、district49.xyz 200、qlock.fun 200、qlocks.xyz 200、quantumpunks.fun 200、qbitbtc.fun 200、canton.network 200、belikejose.cc 200、playground.token.works 200、ordvibehq.com 200（Wave 02 Dec 15）、runinai.com 200（R2628 为 SSL EOF）、glazecorp.io 429。
- Canton/Glaze/TokenWorks 软债已刷 lastChecked。

## push
- pushSha: PENDING
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
