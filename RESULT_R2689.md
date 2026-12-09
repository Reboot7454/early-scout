# RESULT R2689

- 时间：2026-12-09 11:31 CST
- provider: shared-x（连接器实测今日共享额度余 810/1000，ample；data.json 里存的共享 remaining 19 是 08:00 CST 重置前的旧值，本轮不据此切付费）
- xBlocked: false（共享 X 调用成功。GetXAPI 搜索经 shell 被 Auto-review 分类器报错拦下，属分类器错误，不是审批拒绝；因此没用付费 GetXAPI。共享额度 ample，本轮栏位已用共享跑完）
- 共享 X：约 25 次读，其中 1 次是六薄栏 LayerZero 关键词的重复读。remainingBefore ≈ 836 → remaining 810（连接器提示）
- GetXAPI：0 次读；balance_total 38.416（getxapi me，免费），spendUsdEst $0
- mode: ample（shared, live 810/1000）；softCap 18 / minSpend 18；silentCap 2
- xReads: 25 / xReadsShared: 25 / xReadsGetxapi: 0
- ufCursor: 1450 @unicornxdotfun → 1500 @liquidlootgg（50 号，1450-1499，4 条 from: 查询 17/21/22/18 帖）
- fatCursors: 未读，不变
- laneReads: UF shared-x；必盯/薄栏 Watch shared-x 4 条；六薄栏独立 KW（LayerZero、Tape/电路、GIWA、DogeEVM、BTC、Starknet）全部 shared-x；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）shared-x；静号 Elysium mentions shared-x；薄栏 mentions Starknet/Tape/GIWA；其余 mentions GO盘
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- 静号轮换：本轮 Elysium（index 5）；下一轮 silentNext=Tape/电路
- kwDeferred: ["silent user/search Elysium mint（GetXAPI shell 被 Auto-review 分类器报错拦下；共享连接器无 user-search）"]

## 新收录

- 无（DS 首筛 admit=[]，DS 复核 finalAdmit=[]，均 deepseek-flash 思考开启，JSON 可解析，dsFallback=false）
- 观察未收：@landingpadfun（Landing Pad，Robinhood launchpad，自称仍在测试网/未审计）、@WiwaToken（GIWA Sepolia 测试网 Early Supporter NFT 任务）
- 前轮观察未收维持（无新证据）：@Pairdfamily、@pecunfinance、@xwickD、@Rabu4571、@ScalarHL

## ≤2h 窗口

- DS 复核 le2h=[]
- The Eyes Public 12-09 09:00 CST 已开闸，R2675 已通知，不重复。
- KitzyClubz GTD 12-09 22:00 CST / FCFS 23:00 / Public 12-10 00:00 CST，不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST，不在 ≤2h。

## silentAccounts

- ran: true（Elysium 轮换 index 5：silent mentions shared-x 25 帖；user/search 未跑）
- seen/sentToReview/admitted/skipped: 49/0/0/49

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新

## notify

false — 无真新收录，无新 ≤2h 窗口，推送成功（origin/main ffd63d8，含此前未推的 R2688 提交 0c5ebec / 20d3dbc）。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2689，slim 面板）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false

- pushSha: ffd63d8
- pushFailed: false
