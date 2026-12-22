# RESULT R3347

- 时间：2026-12-22 21:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 122（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 4、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 117.082 -> 116.944 | spendUsdEst≈0.1200
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 80 -> 130 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=34 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=358, bytes=2877801)

## 新收录 (2 张)

- zerolingsnft｜Zerolings｜@ZerolingsNFT｜打新｜focus:false｜links.x=https://x.com/ZerolingsNFT｜官号自宣 10,000 像素幽灵 NFT、首批 200 名明日免费 mint 并开放 WL，极早期仍可参与
- rougeaiwork｜Rouge｜@Rougeaiwork｜打新｜focus:false｜links.x=https://x.com/Rougeaiwork｜极早期官号（tw=2）预告多模型AI驱动的发射台与交易平台，仍可参与，符合收录。

## 观察 / 拒绝

- watch (3): @OpenAlmondHQ（仅 1 条转推、无简介无官网，官号从未发言，无法判断项目与可参与性，留观）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet上极早期无许可NFT发射台官号，已上线主网且仍可参与mint，符合收录。）, @Blockpaws88（今天新建、0 推文、无官网，官号自己尚未发声，仅 bio 写像素爪 IP，先列观察等官方预告。）
- reject (29): @VickyQi17（Kraken/Ink 华语区增长个人号，推文为生态招募与活动推广，非项目官号也无新发行）, @fabletrun（AI 模型 API/沙箱基础设施，全为产品功能演示，无代币或 mint 线索，按基础设施不收）, @maimascotbsc（$MAI 已发币流通并在做抽奖，且官号自述为 Giggle Academy 非官方粉丝号）, @tonyfcarter（个人影评/文学与生活号，与加密打新无关）, @hotdogbebrave（个人段子/故事号，无加密项目或发行线索）, @fouadmatin（OpenAI 安全团队负责人个人号，无项目发行或 mint 线索）, @officenoun（$OFFICENOUN 与 $FLOOR13 已在 pump.fun 发币上线，属已发币项目）, @CubaneSpace（企业级加密执行隐私链基础设施，推文为架构科普长文，无 mint 或代币预告）, @perptools（已上线运营的perp DEX，有代币$TOOLS并已提交CMC上币，非极早期项目。）, @naviali386（空投/测试网任务搬运KOL号，非项目官方号。）, @shengzong3（无任何推文、无项目信息，个人号。）, @Nodaltracesi（已上线产品的基础设施/工具类项目，非打新发射或mint类。）, @YikunChen1983（个人KOL号，内容为TapePost工具推广与生活随笔，非项目官号。）, @Testnetly（测试网聚合导航媒体号，非项目官方，不属打新。）, @RollAMate（EVVM为2023年起建设的EVM基础设施项目，非极早期打新。）, @TycoonsGo（Web3社交游戏平台，游戏类项目按规则不收。）, @freedom_browser（去中心化浏览器基础设施，已融资并上线 TestFlight，非打新/发射台，且无代币或 mint 预告。）, @thomasmc（个人号，内容为 AI/密码学研究与生活分享，无项目打新或 mint 预告。）, @hackhackai（Solana AI 审计工具，已获黑客松奖项并售卖审计服务，非打新/发射台，无 mint 预告。）, @usebido（采购软件项目，已获 Colosseum 投资并明确无代币，非打新。）, @r0computer（AI 隐私推理基础设施，已发 SDK 与论文，无 mint/预售或代币预告。）, @FabricBloc（Agent 支付基础设施，内容为功能申请与科普，无 mint/预售预告。）, @chronosealtech（AI 交易信号验证工具，仅 3 条推文介绍机制，无 mint/预售或可参与入口。）, @Anonrouterai（AI 模型路由 API 服务，已上线 CLI 与基准，非打新/发射台，无代币或 mint 预告。）, @meridianinfer（Solana 程序形式化验证工具，开源开发日志，无 mint/预售或代币预告。）, @seanxeai（已发币 $SEANXE 上线 Robinhood Chain，属已上线项目，非极早期打新。）, @Kvothe_Web3（个人开发者账号，仅发布 Solana sBPF 编译器基础设施研究，无代币或 mint 预告，基础设施及个人号不收。）, @BitGoldKnight（中文 KOL 内容号，主要写 TapeOut/$BEM 生态长文与观点，既非新项目官号，所涉项目也已上线发币。）, @0xManner（社区内容/解读号，持续转述 TapeOut、$BEM、TapeRelay 等动态，不是新项目官号，所涉项目已发币上线。）
- 404/失效 (1): @solcmine
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3348)：ufNext=130, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
