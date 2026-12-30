# RESULT R3715

- 时间：2026-12-30 17:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.237 -> 109.231 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2895 -> 2945 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=454, bytes=3071949)

## 新收录 (1 张)

- pandexdotmeme｜Pandex｜@pandexdotmeme｜台子/Meme｜focus:false｜links.x=https://x.com/pandexdotmeme｜TRON 上的极早期 meme 发射台，官网/文档/合约 ABI 已开放，仍可参与发射与交易。

## 观察 / 拒绝

- watch (5): @bloodclientapp（极早期Solana RPC客户端基础设施项目，宣布1/2–1/9黑客松可参与，但属基础设施且无代币/mint，暂列watch。）, @HumanBehindArt（NFT艺术项目官号但零推文、无任何预告或参与入口，暂列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号活跃且testnet已开放可参与）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM上极早期发射台，官号预告主网临近且公开beta可参与）, @DannyHongBlog（个人号，为HumanBehindArt创始人，非项目官号，暂列观察）
- reject (28): @vickkypure（个人crypto KOL，仅1条原创吐槽手机广告，无项目预告或mint，纯转推号。）, @justsaksss（NFT KOL，主要是给他人项目做白名单抽奖/联动推广，无自有mint或官网预告。）, @Qromerolauro（个人founder更新AI agent浏览器产品，无代币/mint/官网开盘预告，属个人号。）, @Jeetius（pump.fun行情callout KOL，个人喊单号，无自有项目或mint预告。）, @JJChai（商业/投资类个人号，推文谈BYD、特斯拉、亚马逊，无任何加密项目或打新信息。）, @gillbatess（机器人硬件公司Lamport Robotics，$LAMPORT/$INSTAR已发币在交易，非极早期打新且非打新赛道。）, @ainn_tv（12-30已在pump.fun公布CA并上线，属已发币上线，按规则不收。）, @Quinnie_AI（bio尾部含pump后缀CA，已在pump.fun发币，属已发币上线项目，不收。）, @irene_cc06（Flap团队成员个人号，推文多为转推与节日/BNB八卦，无自有项目mint预告，属个人号。）, @Treggs6（个人KOL/风险从业者，非项目官号，无自身代币或打新事件）, @OnChainGm（已上线多链的日常签到/水龙头工具平台，非极早期打新）, @luciaprotocol（已发币($LCI)并进入TGE前空投季，属已上线老项目）, @ZeroScanNet（LayerZero Zero链的第三方区块浏览器，属基础设施非打新）, @FX100Perp（永续合约交易平台，已公开测试网运营多周，属交易台非打新）, @0xOBSlDlAN（个人行情/宏观资讯号，非项目官号）, @etherfuse（成熟 RWA/稳定债基础设施，产品已在墨西哥等地落地运营，非极早期可参与打新。）, @CruxNumber2（个人喊单 KOL 账号，非项目官方推特，谈论 $XENO/$EIM1 等他人代币。）, @0xBiZzy（个人交易 KOL（pump.fun 交易员），非项目官方推特，无官方铸造信息。）, @AstraCoreGlobal（多链钱包+DEX 已上线运营，属基础设施；仅代为推广第三方 whitelist，非自身极早期打新。）, @RWAFoundation_（RWA 科普与数据聚合号，官号未发布自身发行或可参与的极早期入口。）, @VyxCrypto629（Interlink 大使个人号做挖矿推广，非项目官号，内容为节点排名讲解。）, @ZeroCool_AI（智能合约审计安全服务商，已服务多家协议，无任何代币发行或打新入口。）, @AnubisLayer1（主网已上线的 EVM L1 基础设施，非极早期，且无新铸造/白名单可参与。）, @LayerZWallet（比特币自托管钱包，iOS/Android 多版本已上线，属基础设施；Utexo USDT 仅集成无发行。）, @EMPEROR158519（该账号是个人KOL，自称 TapeOut 社区成员；它推广 TapeTape 和宣传视频，并非项目自己的官方推特，因此不属于可参与的极早期打新项目。）, @mushmoonz（该账号是体育博彩和喊单型个人KOL，带有博彩赞助，没有项目官方推特或极早期可参与信息。）, @Chinedux8ia（该账号是尼日利亚本地政治与文化生活类个人号，没有加密项目官方信息或可参与的打新线索。）, @xing8047（该账号是中文个人号，自称“仅个人观点”，主要推广 TapeOut 咖啡馆社区奖励，既非项目自己的官方推特，也没有 mint/预售线索。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3716)：ufNext=2945, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
