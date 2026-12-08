# RESULT R2632

- round: 2632
- at: 2026-12-08 15:18 CST (Asia/Shanghai)
- notify: true
- notifyReason: District 49 17:00 CST FREE mint（1 per wallet）距约 1.7 小时，首次进入 ≤2h（此前各轮均记为不是 ≤2h）；本轮无新收录。QuantomGrid 14:57:38 CST 新官帖称 public mint is LIVE，但 Public 自 14:27 CST 已开且 ≤2h 已在 R2628 通知，同窗不重推。
- newThisRound: []
- firstTimeLe2h: ["district-49"]
- dsFallback: true
- dsNote: DeepSeek deepseek-flash（思考开启）本轮试一次即 401 Authentication Fails；dsFallback，未改用高成本模型
- discordPeekDeferred: true（沿用 R2625 后 07:56 CST 补 Peek 撞 Discord 登录墙的结论；本轮未再开浏览器）
- docsSynced: true
- provider: shared-x（08:00 CST 后按授权）
- xBlocked: true — 本轮未调用共享 X：R2626–R2631 连续六轮共享 X 读取均在执行前被审批卡过期拦截；为避免再次卡审批耽误 District 49 ≤2h 通知，本轮改用公开嵌入（cdn.syndication.twimg.com/tweet-result）与公开时间线（api.fxtwitter.com/2/profile/<h>/statuses）。
- getxapi: 未使用（08:00 CST 后例行 scout 不烧 GetXAPI；共享未证明用尽）。

## X quota
- shared remainingBefore / remaining: 未知（未调用）
- xReads: 0
- softCap: 28 / minSpend: 20 / silentCap: 2（python3 scripts/x_budget.py 1000；mode=ample）
- evening_reserve: 维持 80
- kwDeferred: true（全部关键词 lane 未跑）

## laneReads
- userFollowWatch 分片 / 必盯共享 X / 六条薄栏 KW / 静号补漏 / kwCore打新 / mentions: false
- 必盯公开复核: QuantomGrid、District 49 公开时间线；QLOCK 公开嵌入 + fxtwitter 资料
- silentAccounts.ran=false，seen/sentToReview/admitted/skipped=0

## cursors（冻结）
- ufCursor: 1814 @radiance_meme
- silentRotation: 保留 GIWA（index 7）

## admits / updates
- 新收录：无。
- District 49：公开时间线最新帖仍为 05:53 CST 官帖（12-08 09:00 UTC=17:00 CST launch，FREE mint 1 per wallet）。district49.xyz 200，/api/mint 503 PREVIEW_BACKEND_NOT_CONNECTED。距 17:00 CST 约 1.7 小时，**首次进入 ≤2h → 通知**。schedule.le2h=true。
- QuantomGrid：官网 /api/config post 由 2130166693511237874 换成 2130195078258045179（14:57:38 CST）：“QuantomGrid public mint is LIVE. Anyone. No whitelist. Up to 20 in one payment. 5,000 burned. Under 4,600 left.” minted 227→266，minting 34。Public 14:27 CST 已开，R2628 已通知，不重推。
- QLOCK：公开嵌入 04:26:39 CST 官帖未变；fxtwitter 资料恢复 200，帖数 13、粉丝 699，与 R2630 一致。
- Canton/Glaze/TokenWorks 软债已刷 lastChecked。

## push
- pushSha: PENDING
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
