# RESULT R2628

- round: 2628
- at: 2026-12-08 13:16 CST (Asia/Shanghai)
- notify: true
- notifyReason: 首次出现的开售 ≤2h：QuantomGrid（@quantumgrid21）官号 13:04:50 CST 新帖 “Whitelist closes 06:27 UTC. Public right after.”；官网 /api/mint 确认 wl 截止 / public 开始 06:27 UTC = 14:27 CST（距约 1.2 小时）。R2615 通知的是 01:39 CST 白名单/GTD 开铸，Public 阶段此前未通知。无本轮新收录。
- newThisRound: []
- firstTimeLe2h: [quantomgrid:public]
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。alert 文案为本地兜底。
- discordPeekDeferred: true（沿用 R2625 后 07:56 CST 补 Peek 撞 Discord 登录墙 loginWall=true 的结论；本轮未再开浏览器）
- docsSynced: true
- provider: shared-x（08:00 CST 后按授权；本轮实际 0 次共享 X 读取）
- xBlocked: true
- blockedReason: 共享 Grok Bot X 连接器读取（search_posts_all，必盯 quantumgrid21/qlocks_nft/quantum_punks）在执行前被审批卡过期拦截，未执行、未计费；连续第三轮（R2626、R2627、R2628）。
- getxapi: 未使用。08:00 CST 后例行 scout 不烧 GetXAPI；仅共享 1000 用尽后才允许作后备，本轮共享未被证明用尽（调用被拦截，未拿到 remaining）。
- 公开嵌入补漏：cdn.syndication.twimg.com/tweet-result 读到 QuantomGrid 官网 config 指向的官帖 2130166693511237874（13:04:50 CST）；syndication timeline-profile 429。

## alertMessage

【早期打新雷达 R2628】
QuantomGrid（@quantumgrid21）Public 公售 14:27 CST 开（06:27 UTC），距约 1.2 小时。官号 13:04:50 CST 新帖：Whitelist closes 06:27 UTC. Public right after. 官网接口：GTD 免费、WL 约 3,000 sats、Public 5,000 sats（含费约 5,930 sats）；5,000/10,000 已销毁。入口 https://quantomgrid.com/launchpad 官帖 https://x.com/quantumgrid21/status/2130166693511237874
本轮共享 X 读取被审批卡过期拦截（连续第三轮），关键词各栏未扫，无新收录。
面板：https://reboot7454.github.io/early-scout/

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
- 必盯/≤2h: false（共享 X）；QuantomGrid 官帖经公开嵌入读到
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
- QuantomGrid：记录官帖 13:04:50 CST 与 Public 14:27 CST 开售；schedule.publicStartsAtCST / latestOfficialPost；le2h=true；focus 不变 false。
- 独立 HTTP：quantomgrid.com / /launchpad / /check 200、qlock.fun 200、qlocks.xyz 200、quantumpunks.fun 200、qbitbtc.fun 200、canton.network 200、belikejose.cc 200、playground.token.works 200、ordvibehq.com 200（Wave 02 Dec 15）、district49.xyz 200（FREE mint, one per wallet；17:00 CST 距约 3.7 小时，不是 ≤2h）、glazecorp.io 429、runinai.com SSL EOF。
- Canton/Glaze/TokenWorks 软债已刷 lastChecked。

## push
- pushSha: (pending)
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
