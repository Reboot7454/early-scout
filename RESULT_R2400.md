# 早期打新雷达 R2400 RESULT

- 时间：2026-12-03 15:53:55 CST（Asia/Shanghai）
- 仓库：Reboot7454/early-scout
- 面板：https://reboot7454.github.io/early-scout/
- pushSha：fa301a5e572c2c215a3097d88036c81543e820b9（short fa301a5）
- remoteVerified：true（origin/main 174a977..fa301a5）
- notify：true（1 张新卡 + 1 项已收录卡的首次开盘，均在 ≤2h）
- docsSynced：true
- discordPeekDeferred：true（本 runner 无浏览器，沿用延期，不催登录）
- lastFullAfterReset：2387（本轮非重置后全量补扫）
- dsFallback：true（DeepSeek HTTP 401 invalid api key tail e5bb，request_id 84b94f22-177a-4d16-b584-e1eb67adb159，与 R2394–R2399 同一把钥匙；本地收录/文案，未改用更高成本模型）

## X 配额
- remainingBefore：303
- remaining：271
- mode：pace
- softCap：18
- minSpend：18
- silentCap：2（未计入 softCap 加总）
- ufAccountShard：48
- eveningReserve：80
- xReads：24
- xReadsMain：22
- xReadsSilent：2
- xReadsProbe：1（计入 must）
- 拆分：UF 2 + must 2（探针 + must_rest）+ 薄栏 Watch 5 + 薄栏独立 KW 6 + 静号 2 + 核心 KW 3 + mentions thin 3 + mentions rest 1
- 末次 footer 271/1000；相对算术 303-24=279，中途共享占用约 8。主路径 22 次略超 softCap 18，是为保住薄栏 Watch 全读、六条独立 KW，并补跑 R2399 未跑的打新与挖矿核心 KW（另加台子/Meme）。实际 xReads 不低于 minSpend。

## 分栏 / 游标
- ufCursor：459（本轮分片 start=411 @BIBIAI_MEME，kept=48，last=tradeontiny，next=459 @Fruits_by_Amy，wrap=false，NF skip=0；from: 无法证明 NF）
- laneReads：LayerZero=true，Tape/电路=true，GIWA=true，DogeEVM=true，BTC=true，Starknet=true，打新=true，挖矿=true，台子/Meme=true，GO盘=false，Elysium=false
- mentionsThis：["Tape","GIWA","BTC"]
- mentionsRest：打新
- mentionsNext：["DogeEVM","Starknet","LayerZero"]
- 核心 KW 本轮：打新、挖矿、台子/Meme（补 R2399 跳过的前两项，第三槽轮转台子/Meme）；GO盘与 Elysium 核心 KW 未跑
- 厚表游标未动：agentPad 387，bnAgent 169，elysium 283，freeMint 66

## silentAccounts
- ran：true
- lane：台子/Meme（round 2400 % 11 = 2，全栏轮换，未只搜 Elysium/BNB/Robinhood）
- userQuery：launchpad
- seen：24
- sentToReview：0
- admitted：0
- skipped：24
- deferredHandles：[]
- skipReasons：too_many_posts 24
- 因无 search_users，第一枪用 searchPostsAll 作者作替代，未翻页。队列空，第二枪搜别人帖子里的 @（mentionQuery），未打 getUsersByUsernames。提及结果 JSON 含控制字符，未能完整送入 filter；已从原文恢复提及句，未见额外可送审静号。payload 在 /tmp，未提交。无 0 帖且粉丝≥500 的送审项，未标 shell_deferred。MAX_POSTS=3，故 @hashpadfun（4 帖）与 @halvingcurvexyz（12 帖）未走静号送审；Hashpad 经官网互证后由主路径收录。本路径不改轮次号、不改写历史卡。

## 新收录（1，focus=false，有 links.x 与官网）
1. Hashpad（@hashpadfun，id=hashpad）— 建号 2026-12-03 15:11:25 CST，4 粉 / 4 帖。官帖 15:32:15 CST 称 Live now。官网 https://hashpadlaunch.com/ HTTPS 200 并回链官推，标题写 post-quantum signed coin launches on pump.fun。本轮未从静态页解析到可独立核验的平台代币 CA。开用宣布仍在 ≤2h 窗内（至约 17:32 CST）。

## 已收录卡的首次开盘 / 应用开放（≤2h，需通知，不是新卡）
1. SixFamily（@SixFamilyFun，id=six-family，R2389 收录时官网写 $SIX Coming soon、无 CA）— 官帖 14:01:49 CST 给出 Robinhood CA 0xd28c75bf8c0cec12b3524ec21fb26890fd4f391d，并称 SIX is the first token launched on #PONSv3。三路 Robinhood RPC（publicnode / official / daybreak，块高约 128816962–128816969）核验为 sixfamily/SIX、18 位、总量 10 亿、代码 3248 字节。官网 https://sixfamily.fun/ 仍 HTTPS 200，但 $SIX 页仍写 Coming soon（多链产品口径），不是六链产品上线。LayerZero 同址路径仍未独立核验，栏位仍为台子/Meme。至约 16:01 CST。

未收录：@halvingcurvexyz 发帖宣传 HALVE 发射台且站点 https://halvingcurve.xyz/ HTTPS 200，但官网回链的是 @halvingcurve 而非发帖号，未再打探索性 X 核官号，故不收录。第三方提及的 Qubit（@launchonqubit / launchonqubit.app，自称 Elysium/Montra 后量子发射台）静态页未见官推回链，且本轮未读到完整官号档案，不收录。In-app 社区上线的 SuperWalk、已在库的 Namu 测试网帖、Notties/Moolies 第三方报名帖，均不作新卡或新的 ≤2h 官方开窗。

## 既有卡复核（不重推）
- Luminary / FARE / Aquilon：开用或开盘窗此前已在 R2399 通知，不重推（落盘时窗尚未全部结束）。
- Sourcebound：至约 15:09 CST 的窗已过，已在 R2396 通知。
- Stoq：至约 15:41 CST 的窗已过，已在 R2397 通知。
- Keystroke：totalSupply 1144/1555（R2399 为 1140，+4），块高约 128815568–128815696。12:05 CST 的 Trading is open 已过 ≤2h 且此前已记录。Terminal 免费铸 2026-12-04 22:00 CST，快照 16:00 CST，均非本轮新的 ≤2h。
- Antopia：三路 BSC RPC totalMinted 仍 6461/8888，saleOpen=0，freeClaimed=4000/4000。
- Zero Chain：public.evm.zero.layerzero.network 仍可达，块高 44846 / 15:45:00 CST。其他 probed public.evm.*.layerzero.network 仍 SSL EOF。R2387 已通知，不重推。
- AlephTape：Darwin 页仍 200，X Layer totalSupply 仍 21。官帖 13:49 CST 称已开售现已过 ≤2h，站点仍未显示公开铸造已开，以站点为准。
- Neverflipped：官网 200，仍是 DEMO DATA，铸造未开。
- Mopao：官网 200，仍按 23:00 CST，>2h。
- Elytypes / SecretWiz（已售罄）/ Zerovo（GPU 云租赁推广，不是首次开盘）等为既有卡日常，不重推。
- Canton/Glaze/TokenWorks：playground.token.works 与 canton.network 200，glazecorp.io 429，只刷 lastChecked。

未买、未签、未桥、未提交交易。
