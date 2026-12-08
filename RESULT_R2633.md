# RESULT R2633

- round: 2633
- at: 2026-12-08 16:28 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录；District 49 17:00 CST FREE mint（1 per wallet）距约 0.5 小时仍在 ≤2h，但 R2632 已首次通知，同窗不重推；QuantomGrid Public 自 14:27 CST 已开，R2628 已通知；Quantum Punks 13:43 CST 官帖称今晚 12:00 UTC（20:00 CST）关窗，关窗不是开铸，不推。
- newThisRound: []
- firstTimeLe2h: []
- dsFallback: true
- dsNote: DeepSeek deepseek-flash（思考开启）本轮试一次即 401 Authentication Fails；dsFallback，未改用高成本模型
- discordPeekDeferred: true（沿用 R2625 后 07:56 CST 补 Peek 撞 Discord 登录墙的结论；本轮未再开浏览器）
- docsSynced: true
- provider: shared-x（08:00 CST 后按授权）
- xBlocked: true — 本轮唯一一次共享 X 调用在执行前被审批卡过期拦截（R2626–R2632 亦连续被拦），按提示本轮不再重试；改用公开嵌入（cdn.syndication.twimg.com/tweet-result）、公开 fxtwitter 时间线（api.fxtwitter.com/2/profile/<h>/statuses）与官网接口复核。
- getxapi: 未使用（08:00 CST 后例行 scout 不烧 GetXAPI；共享未证明用尽）。

## X quota
- shared remainingBefore / remaining: 未知（调用被拦截，未执行）
- xReads: 0
- softCap: 28 / minSpend: 20 / silentCap: 2（python3 scripts/x_budget.py；mode=ample）
- evening_reserve: 维持 80
- kwDeferred: true（全部关键词 lane 未跑，含打新 kwCore）

## laneReads（共享 X）
- userFollowWatch 分片 / 必盯共享 X / 六条薄栏 KW / 静号补漏 / kwCore打新 / mentions: false
- 公开 fxtwitter 时间线补读（不占共享 X 额度）：UF 分片 1814–1863 成功 35/50；薄栏 LayerZero 21、Tape/电路 36、GIWA 64、DogeEVM 12、BTC 隐私 14、BTC CRC20 7、Starknet 9 个号成功；合计 198/272。
- silentAccounts.ran=false，seen/sentToReview/admitted/skipped=0

## cursors（冻结）
- ufCursor: 1814 @radiance_meme
- silentRotation: 保留 GIWA（index 7）

## admits / updates
- 新收录：无。公开时间线里提到但未在库的 @ 多为个人号/基础设施（如 GIWA 展示项目 Arco_Fi、Aegis 作者 GeiserJoe2），没有可核验的极早期新项目官号。
- District 49：公开嵌入复核 05:53 CST 官帖未变（17:00 CST launch，FREE mint 1 per wallet）。公开资料帖数 142→143，可能多 1 条帖/回复，但公开时间线 500 读不到内容。/api/mint 仍 503 PREVIEW_BACKEND_NOT_CONNECTED；/api/preview-status mintEnabled=false。距 17:00 CST 约 0.5 小时，R2632 已通知，不重推。
- QuantomGrid：官网 /api/config post 仍为 14:57:38 CST 官帖 2130195078258045179；minted 266→332。Public 已开，R2628 已通知，不重推。
- Quantum Punks：公开时间线读到 13:43 CST 官帖（https://x.com/quantum_punks/status/2130176351097458886 ）“Mint closes tonight at 12:00 UTC”（=20:00 CST），截止时供应缩减为已铸数量；并称在做抗量子 Launchpad。关窗非开铸，距约 3.5 小时，不推。
- QLOCK：@qlocks_nft 最新一条为 15:20 CST 转发 @pqsbcats “PQSB QUANTUM VAULT TRADING IS LIVE”（Schrödinger Cats 二级市场交易开放），不是新 mint。
- Canton/Glaze/TokenWorks 软债已刷 lastChecked。

## push
- pushSha: (见下一提交)
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
