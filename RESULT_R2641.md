# RESULT R2641

- 时间：2026-12-08 20:53 CST（Asia/Shanghai）
- provider: shared-x
- xBlocked: false（共享 X 本轮 11 次调用全部成功，没有被审批/Auto-review 拦截）
- GetXAPI: 未使用（共享 remaining 未读到 0）
- xReads: 11（主扫 10 = UF 2 + 薄栏 Watch 1 条合并 from: + 薄栏独立 KW 6 + kwCore 打新 1；静号 1 不占 softCap）
- remainingBefore: 约 177（首个 UF 调用后旁注 176/1000；R2640 结束约 193，其他消费者用了一点）
- remaining: 约 166（静号调用后旁注 166/1000）
- mode: tight（remaining<200）
- softCap: 10
- minSpend: 10
- silentCap: 1
- eveningReserve: 0（20:00 CST 后脚本为 0，未改）
- ufCursor: 2153 @ZerothFi → 2193 @theossuary_（40 号，ufA+ufB）。tight 的 alloc.uf=1，但 40 号的 from: 约 798 字符，拆成两条各约 410 字符。游标前进，没有冻结。
- fatCursors: 未读（tight，softCap 10 被 UF 2 + 薄栏 Watch 1 + 六薄栏 KW 6 + 打新 1 占满）。保持 agentPad 66 @bagverse、bnAgent 15 @DualForgeBSC、elysium 278 @Mosaic_Elysium、freeMint 511 @QQAI_BNB。
- dsFallback: true（deepseek-flash 仍 401 Authentication Fails，密钥无效；本地短兜底筛选）
- docsSynced: true
- discordPeekDeferred: true（无浏览器；沿用此前）
- kwDeferred: false（六条薄栏独立 KW 都跑了；kwCore=1 花在打新）。mentionsThin alloc=1 未跑：第二条 UF 查询占了这个名额。

## 新收录

- 无。

观察但未收录（本地兜底；DeepSeek 401）：
- @usekrisis：Krisis，TapeOut 上的链上骗局检测器，OKX TapeOut Accelerate 黑客松作品，Live on X Layer。是工具，不是可操作的早期 mint，不收。
- @r_a_b_z：回复 @jambujambu99p2，讲链上合约公平 reveal 和自建 mint 页。回复帖，无项目钟点，不收。
- @vectorwaveX：GIWA Sepolia 测试网个人作品，R2640 已判不收。
- @QWCoin：同一文案 “LIVE on Solana”，此前已判刷屏，不收。
- @Ordcraft_World：第三方 coming soon，价格和日期 TBA，R2640 已判不收。
- @BigMoja_：第三方 12 月 8 日 NFT mint 清单，只列已在库的 Yorukai / Ape Den / Hushkin。

## 旧卡

- Quantum Punks：薄栏 Watch 读到官号 20:33 CST “Quantum Punks mint has ended!”，供应锁定。这是结束，不是新开铸，不推。
- Ape Den：阶段仍为 Team 23:00 / GTD 23:30 / FCFS 次日 01:00 CST。距 Team 23:00 CST 约 2 小时，不在 ≤2h，不推。
- HERD：@0xforkd 20:11 CST 免费铸造申请说明，申请关闭 12-09 19:59 CST。申请截止，不是新开铸，不推。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## laneReads

- userFollowWatch: true（ufA+ufB，分片 2153–2192）
- mustLe2h: true（薄栏 Watch 49 号合并为 1 条 from:，969 字符，接口接受）
- 厚表: 未读（tight）
- kwThin LayerZero 25 / Tape/电路 25 / GIWA 25 / DogeEVM 14 / BTC 25 / Starknet 23：六栏都跑了
- kwCore 打新 25：alloc.kwCore=1 花在打新
- mentionsThin: 未跑（tight，名额被第二条 UF 占用）
- mentionsRest: alloc 0，未跑

## silentAccounts

- ran: true（仅 mentions；共享连接器无 search_users）
- seen/sentToReview/admitted/skipped: 5 / 0 / 0 / 5
- skipReasons: too_many_posts 2 / profile_unresolved 3
- deferredHandles: OFFICIALDDURZ, SlipniqNot, justnowaa
- 轮换：silent_accounts.py plan --round 2641 为挖矿（index 1）

## notify

false — 无真新收录，无 ≤2h 新窗口。

- pushSha: fb32f8a
