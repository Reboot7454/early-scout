# RESULT R2650

- 时间：2026-12-08 23:23 CST（Asia/Shanghai）
- provider: getxapi（共享 X 未调用；开跑共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）
- GetXAPI：25 次成功（UF 4 + 必盯/薄栏 Watch 5 + 六薄栏独立 KW 6 + 静号 mentions 1 + 核心栏 5 + 薄栏 mentions 3 + 其余 mentions 1）；UF / 必盯 from: 直接按约 12–13 号拆半，全部一次成功；静号 user/search “Starknet mint” 连续 429（含 2 轮重试）→ 该读延后。spendUsdEst ≈ $0.025，balance_total 39.487（开跑 39.512）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2
- ufCursor: 2531 @stxbasket → 2581 @sourceboundHQ（50 号）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions GIWA / DogeEVM / BTC，其余 mentions 台子/Meme；下一轮 mentionsNext=["Starknet","LayerZero","Tape/电路"]，mentionsNextRest=["GO盘"]

## 新收录

- **kryvon · Kryvon（@kryvon324）**：用户点名官网 https://kryvon.org/ 补录（父代理手动提交 40460ab，23:24 CST，与本轮雷达同轮号 R2650）。后量子 PoW L1（SQIsign 签名、Eaglesong 挖矿）；官号 12-06 开号、约 12 粉；已挂 miningWatch + userFollowWatch。

- **pleton · Pleton（$PLETON，@PletonLiquidity）**：Elysium 上的 LP 区间工具（官网自称 “The liquidity desk for Elysium”），并排对比当前价附近流动性、池子 hook 设置与最新 swap 付给 LP 的费用，可把区间做成 Slip 分享；3% 创作者费 100% 经合约分给 $PLETON 持有者。官号 12-08 22:57 CST “$PLETON is live on Elysium”，CA 0xD1CBfc90A0F6DC85Ec7B1a2C333a828DCffee5B3。官网 pletonliquidity.app 200，meta twitter:site=@pletonliquidity，前端含 x.com/pletonliquidity。归 Elysium 生态。focus:false。风险：官号 26 粉、12-05 开号。

观察但未收录：
- @LaunchOnPod（Pod，Solana basket 原生发射台）：官号 23:03 CST 称新程序约 2 小时内（约 12-09 01:03 CST）上线主网；DS 建议 admit，本地复核：账号 2026-08-26 开号、已上线平台的程序升级，不是新项目也不是新铸造窗 → 不收录、不推。
- @qpadstarknet、@leptonpad、@PaprElysium、@Ordcraft_World、@QWCoin、@looplabsmeme：前轮已判不收，维持。
- @Kestrellfi、@rooqtrade、@auralaunchorg、@teneo_protocol、@unseendotmoney：仅第三方提及，观察。

## 旧卡

- The Ape Den：阶段 Team 23:00 / GTD 23:30 / FCFS 次日 01:00 CST，仍在 ≤2h，R2642 已通知，不重推。
- Mutant Octopus：官网 200；无新官帖；第三方 12-09 00:00 CST，不推。
- The Eyes：23:07 CST 作品细节帖，仍无官方钟点；第三方 12-09 06:00 CST，不在 ≤2h。
- Yorukai：官号 23:02 CST 称交易开放稍延后，非新铸造窗。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## silentAccounts

- ran: true（GetXAPI Starknet 轮换 mentions 20 帖；user/search “Starknet mint” 连续 429 延后）
- seen/sentToReview/admitted/skipped: 18 / 0 / 0 / 18

## notify

true — 真新收录 Pleton。

- pushSha: 雷达推送 a43ebb6；并行补录 40460ab；合并修正见后续提交
- docsSynced: true
- discordPeekDeferred: true（无浏览器）

## 并行提交说明

- 本轮雷达推送 a43ebb6（23:24:18 CST）后 5 秒，另一提交 40460ab（23:24:23 CST）以同一轮号 R2650 补录用户点名的 Kryvon，覆盖了本文件与 ROUND2650_RESULT.json，把 meta.newThisRound 改为仅 ["kryvon"]，覆盖 meta.whatsNew，并把 data.json 压成单行。
- 合并修正：meta.newThisRound / meta.round2650Added / 顶层 newThisRound / docs 统一为 ["pleton","kryvon"]；meta.whatsNew 恢复旧内容并前置两条 R2650 记录；Kryvon 卡片及其 watch 追加保留；data.json 维持 40460ab 的单行格式。
