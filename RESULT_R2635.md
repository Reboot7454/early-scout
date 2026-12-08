# RESULT R2635

- 时间：2026-12-08 17:40 CST（Asia/Shanghai）
- provider: shared-x
- xBlocked: false（共享 X 本轮 18 次调用全部成功，没有被审批/Auto-review 拦截）
- GetXAPI: 未使用（共享 remaining 未读到 0）
- xReads: 18（UF 2 + 必盯/薄栏 Watch 1 + 厚表分片 1 + 薄栏独立 KW 6 + 静号 mentions 1 + kwCore 3 + 薄栏 mentions 3 + 其余 mentions 1）
- remainingBefore: 约 470（首个 UF 调用后旁注 469/1000）
- remaining: 450（最后一次 mentionsRest 挖矿后旁注 450/1000）
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2（实际用 1；共享连接器无 search_users）
- eveningReserve: 80（未改）
- ufCursor: 1863 @ciphersyndi → 1911 @LaunchOnPangea（48 号，uf1+uf2）
- fatCursors: agentPad 19→27 @yap2mint；bnAgent 331→337 @Agx_bsc；elysium 240→246 @useedgedotfun；freeMint 438→458 @8bitshood（438–450 与本轮 UF 分片重复、451 aone_agent NF）
- dsFallback: true（开跑再试 scripts/deepseek_chat.py 仍 401 Authentication Fails，密钥无效；本地短兜底筛选）
- docsSynced: true
- pushSha: （见下方补记）
- discordPeekDeferred: true（无浏览器；沿用此前）
- kwDeferred: false（六条薄栏独立 KW 都跑了；kwCore=3 = 打新 + Elysium + GO盘，补上 R2634 延后的 Elysium / GO盘）

## 新收录

无。

观察但未收录（本地兜底判断）：
- @Sigillofun（Sigillo，$SIGL）：建号 2026-12-08 16:29 CST，5 粉；官帖 17:28 CST “$SIGL is live on Elysium”，官网 sigillo.fun 与官号互指，BIP-360 扫描 + 一次性密钥封印发币工具，代币在 Montra 上直接发射。已发币的工具/代币，无 mint/开售窗，暂不收录，下轮观察。
- @DepthGrid（0 粉、2 帖、无官网，仅 “being built for Elysium”）：证据不足，不收。
- @exyronhq（建号 12-07，74 粉，帖子仅链接）：证据不足，不收。
- @playetch（ETCH，TapeOut 芯片 3D 游戏，X Layer）：游戏，无 mint/发射，不收。
- @leptonpad / @qpadstarknet（Starknet launchpad，仅第三方提及，公开资料 404）：未核到官号内容，不收。

## 旧卡

- Yorukai：官帖 18:00 CST（10:00 UTC）开铸，距约 20 分钟，≤2h；薄栏查询含 from:Yorukai_art 但 25 帖上限被 @Blonskr 占满，未返回其官帖；官网仍写 “Mint Date revealed on X soon”。R2634 已首次通知 ≤2h，同窗不重推。
- hushkin：已开（17:00 CST OpenSea mint page LIVE，付费）。
- quantum-koala：WL 12-09 05:00 CST，Public 12-09 07:00 CST。
- District 49：官号 17:01 CST “District 49 (D49) 2.0 is LIVE”，附 pump 风格 CA，讲 WARFRONT 49 游戏/2.0；preview-status 17:39 CST 仍 mintEnabled=false。R2632 已通知，不重推。
- QuantomGrid：config minted=468（R2634 388），live 含 public。R2628 已通知，不重推。
- The Eyes：第三方 @Impatiya 报 12-08 22:00 UTC = 12-09 06:00 CST，非官帖，不在 ≤2h。
- Ape Den：第三方日历 3:30pm UTC = 23:30 CST，不在 ≤2h。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## laneReads

- userFollowWatch: true（uf1+uf2，分片 1863–1910）
- mustLe2h: true（thin1：≤2h 旧卡 Yorukai/hushkin/quantum-koala/District49 + qlocks + 各薄栏头部）
- thinWatch: partial（查询长度约 512、预算 mustLe2h=2，薄栏名单只读到第 1 段 25 号）
- 厚表：fat1 一条独立 from:（四表轮转取样 25 号，未与薄栏合并）；四表均前进
- kwThin LayerZero 23 / Tape/电路 25 / GIWA 25 / DogeEVM 2 / BTC 25 / Starknet 1：六栏都跑了
- kwCore 打新 24 / Elysium 25 / GO盘 25（噪音多）：含打新
- mentionsThin：LayerZero 25 / BTC 25 / Starknet 25
- mentionsRest：挖矿 2（噪音）

## silentAccounts

- ran: true（仅 mentions）
- seen/sentToReview/admitted/skipped: 17 / 0 / 0 / 17
- 轮换：按 meta.silentRotation 跑 DogeEVM（index 8）；下一轮 BTC（index 9）

## notify

false — 无新收录；Yorukai ≤2h 已在 R2634 通知，同窗不重推。
