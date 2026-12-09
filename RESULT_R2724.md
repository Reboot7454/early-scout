# RESULT R2724

- 时间：2026-12-10 01:10 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=831a5e0 = R2723 RESULT），meta.round=2723，无 _r2724_x、无 R2724 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b；片内 2 个薄栏必盯重叠号 @Tapemonkeworld/@PunkOnGiwa 只在 UF 读一次，must 230 = 232-2）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）；静号 1（GIWA user-search "GIWA launch"））。另：UF user/tweets 逐号补读 50 号（42 成功 + 8 个 404）、must4b user/tweets 补读 13 号（12 成功 + 1 个 404 @tapefinancerwa）、关注图谱 70 次、getxapi me 2 次。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 35.414 → 收盘 35.243；spendUsdEst≈0.171（含关注图谱 70 次）。
- ufCursor: 100 @Banditdotbot → 149 @moribundusbnb（50 号，100-149），next=150 @beepboopmeme
- laneReads: UF 4（+ user/tweets 补读）；必盯 18（+ must4b user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 GIWA user-search 1
- kwDeferred: []

## 新收录

- 无（DeepSeek admit []；followGraphAdmit []；silentAdmit []）。
- 不收/watch：@Lean4pad（LeanPad 发射台，$LEANPAD 生态代币，无 mint/开盘窗口，疑似已发币 → watch）、@zephrfun（Zephr launch API/trade widget，偏基础设施，无新窗口 → watch）、@Noirquantumfun（quantumnoir.xyz 发射台自述，仅 1 推，无窗口 → watch）、@TwinTownRH / @brokepilled / @superslimes（仅第三方列表 @ah4alt / @Crav3hu66 提及，无官号自述窗口 → watch）；@1024hash / @Viking_Outlaws（库内）；Elysium 侧 @trade_nyx（NYX CA 已上线）、@onetap_trade（$1TAP 已上线带 CA）→ 已发币不收。

## ≤2h 窗口

- 本轮窗口约 01:09–03:09 CST。
- 无新的官号确认 ≤2h 窗口（DeepSeek le2h []）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST（R2722）。
- Wasteland Skulls Public 03:00 CST：已进入本轮 ≤2h，但 R2722 通知原文已写明「Public 03:00 CST，0.0049 ETH，up to 5 per wallet」（同一官号 @Bombadiluss 原帖）→ 视为已通知，不重复通知。
- The Manings 03:00 CST（已进入 ≤2h）、Weens on Robinhood ≈03:45 CST（窗口外）：仅第三方日历、本轮未见官号确认 → 不通知。

## silentAccounts

- ran: true（GIWA，scripts/silent_accounts.py plan --round 2724 → userQuery "GIWA launch"）
- GetXAPI user/search 仅返回 1 个用户（@VordaLaunch，has_more=true，按规则不翻页）；已做 userName→username、tweets→public_metrics.tweet_count 字段映射
- seen 1 / sentToReview 0 / admitted 0 / skipped 1（already_in_library 1）

## followGraph

- ran: true（本轮 01:01 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 _r2724_x/fg_backup/）
- 与底稿（R2723 00:40 CST）比对：smart 新增 0；big 新增 82（去重 73；solana 31 / binance 27 / ethereum 10 / robinhoodapp 5 / opensea 5 / robinhoodcrypto 3 / ponsdotfamily 1）
- newSmartFollows: 0；newBigFollowers: 82（去重 73）；admitted: 0（DS followGraphAdmit []；项目样号 @kiraagentsxyz（bio 带 CA，已发币）、@Firefly_gamefun（像素游戏 Closed Beta，游戏）、@cardripsio（卡片拆包资讯）→ 不收）

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（01:05 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 01:09 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2724，added=[]）
- meta.round 2724；meta.previousRound 2723；meta.newThisRound=[]；meta.round2724Added=[]；上一轮 newThisRound 本就为空；meta.ufCursorR2724 写入（next 150 @beepboopmeme）；meta.silentNext=DogeEVM；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["打新"]

## notify

- notify: false（无新收录；无新的官号确认 ≤2h 窗口；推送见 pushSha）

## 下一轮轮换

- ufNext: 150 @beepboopmeme
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["打新"]
- silentNext: DogeEVM（"DogeEVM"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0 字符，推理 6000 tokens 用尽）→ 思考关闭+json_object 得完整 JSON：admit []，watch 8，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 查询仍被少数作者刷屏（uf0a 16/20 @Banditdotbot、uf1a 13/20 @AGSCryptoGaming、uf1b 11/20 @BlobOnElysium）→ user/tweets 逐号补读 UF 50 号：42 成功，8 个 404（@RBHHeroes @pearsdotfamily @battle_pad @cabaldotfun @project_hoodmon @squeekchain @elysiumpepecoin @squeektoshi；只记录，未删名单）。② must4b（Tape 必盯 13 号）返回 0 条 → user/tweets 逐号补读 13 号：12 成功，1 个 404（@tapefinancerwa）；补读内容无新信号。③ uf1b、kwthin_BTC 各遇 1 次 429，退避 5s 后成功。④ 复制脚本后已把 build_plan*.py 的 plan 源改为 plan_r2723_orig.json、UF 起点改为 ufCursorR2723.next，mentions/silent 改为本轮轮换（DogeEVM/LayerZero/BTC + Elysium；静号 GIWA）。
- pushSha: 7336182（数据 commit；RESULT 内 pushSha 于随后小提交补写）
