# RESULT R2630

- round: 2630
- at: 2026-12-08 14:23 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid Public 14:27 CST（距约 0.1 小时，≤2h）已在 R2628 首次通知，同窗不重推；官网 /api/config 指向官帖仍为 2130166693511237874（13:04:50 CST），公开嵌入复核内容未变。District 49 17:00 CST FREE mint 距约 2.6 小时，不是 ≤2h。
- newThisRound: []
- firstTimeLe2h: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。
- discordPeekDeferred: true（沿用 R2625 后 07:56 CST 补 Peek 撞 Discord 登录墙 loginWall=true 的结论；本轮未再开浏览器）
- docsSynced: true
- provider: shared-x（08:00 CST 后按授权；本轮实际 0 次共享 X 读取）
- xBlocked: true
- blockedReason: 共享 Grok Bot X 连接器读取（search_posts_all，必盯 quantumgrid21/qlocks_nft/District49xyz）在执行前被审批卡过期拦截，未执行、未计费；工具要求本轮不再重试该调用。连续第五轮（R2626–R2630）。
- getxapi: 未使用。08:00 CST 后例行 scout 不烧 GetXAPI；仅共享 1000 用尽后才允许作后备，本轮共享未被证明用尽（调用被拦截，未拿到 remaining）。
- 公开嵌入补漏：cdn.syndication.twimg.com/tweet-result 复核 QuantomGrid 官帖 2130166693511237874（13:04:50 CST）、District 49 官帖 2130058109053784121（05:53:22 CST）、QLOCK 官帖 2130036285725090252（04:26:39 CST），正文均未变（仅互动数小幅增加）；QuantomGrid 官网 config 的 post 字段仍指向同一官帖。syndication timeline-profile 429、nitter RSS 410、xcancel 451。
- 待复核线索：公开 fxtwitter 资料显示 @qlocks_nft 帖数 13（R2629 时 /tmp/r2629/fx.json 为 12），可能有 1 条新帖，但无法读取内容；不当作新信号，待共享 X 恢复后复核。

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
- QuantomGrid：官网 /api/config phase=gtd，live=[gtd,wl]，public 开始 06:27 UTC=14:27 CST；minted=115（R2629 为 103），minting=16–18。R2628 已首次通知 Public ≤2h，不重推。focus 不变 false。
- District 49：district49.xyz 与 /mint HTTPS 200，但 /api/mint 仍 503 PREVIEW_BACKEND_NOT_CONNECTED（mint 服务未接入），不算已开；仍按 17:00 CST 官帖，距约 2.6 小时。
- QLOCK：qlocks.fun 与 /mint HTTPS 200（标题 QLOCK, free mint）；R2620 已通知，不重推。
- 独立 HTTP：quantomgrid.com / /launchpad / /check 200、district49.xyz 200、qlock.fun 200、qlocks.fun 200、qlocks.xyz 200、quantumpunks.fun 200、qbitbtc.fun 200、canton.network 200、belikejose.cc 200、playground.token.works 200、ordvibehq.com 200、glazecorp.io 429、runinai.com HTTPS TLS EOF（一次重试曾 200，HTTP 版 500，不稳定）。
- Canton/Glaze/TokenWorks 软债已刷 lastChecked。

## push
- pushSha: 2e29736
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
