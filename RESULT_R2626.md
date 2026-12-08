# RESULT R2626

- round: 2626
- at: 2026-12-08 09:49 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 同窗（截止 14:27 CST，距约 4.6 小时，R2615 已通知）。QLOCK 免费铸仍为 R2620 已通知的 04:26 CST 官帖。District 49 2026-12-08 17:00 CST FREE mint（已有卡 district-49）距约 7.2 小时，不是 ≤2h。
- alertMessage: ""
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。
- discordPeekDeferred: true（R2625 后的补 Peek 07:56 CST 撞 Discord 登录墙 loginWall=true，未读到频道）
- docsSynced: true
- provider: shared-x（08:00 CST 后按授权切换；本轮实际 0 次 X 读取）
- xBlocked: true
- blockedReason: 本轮唯一一次共享 Grok Bot X 连接器读取（search_posts_all，必盯 quantumgrid21/qlocks_nft/quantum_punks）在执行前被审批卡过期拦截，未执行、未计费；按规则本轮不再重试该调用。
- getxapi: 未使用。08:00 CST 后例行 scout 不烧 GetXAPI；仅共享 1000 用尽后才允许作后备，而本轮共享并未被证明用尽（调用被拦截，未拿到 remaining）。

## X quota
- shared remainingBefore: 未知（调用被拦截）
- shared remaining: 未知
- xReads: 0
- softCap: 28（python3 scripts/x_budget.py 1000，按重置后共享日额 1000 假设；meta 里 39552 是 GetXAPI 余额折算，不当共享 remaining）
- minSpend: 20
- silentCap: 2
- mode: ample
- evening_reserve: 维持 80
- kwDeferred: true（全部关键词 lane 未跑，原因同上：共享 X 被拦截）

## laneReads
- userFollowWatch 分片: false
- 必盯/≤2h: false
- LayerZero KW: false
- Tape/电路 KW: false
- GIWA KW: false
- DogeEVM KW: false
- BTC KW: false
- Starknet KW: false
- 静号补漏: false
- kwCore打新: false
- 薄栏 mentions: false
- 其余 mentions / Discord Peek: deferred

## cursors（冻结，不前进）
- ufCursor: 仍 1814 @radiance_meme（UF_LEN=3018）
- fatCursors: agentPad 3 @Seethebsc；bnAgent 316 @EncoreCards；elysium 225 @aethermeme；freeMint 423 @Gloopix_
- silentRotation: 保留 GIWA（index 7），未跑不前进

## admits / updates
- 新收录：无（本轮无 X 信号）。
- 独立 HTTP 站点复核：quantumpunks.fun 200、quantomgrid.com / /launchpad / /check 200、qlock.fun 200、qlocks.xyz 200、canton.network 200、belikejose.cc 200、playground.token.works 200、glazecorp.io 仍 429。QuantomGrid launchpad 仍显示 GTD live。
- Canton/Glaze/TokenWorks 软债已刷 lastChecked。

## push
- pushSha: 26ff823（R2626: shared-X blocked by expired approval, local refresh only, no new admits）
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
