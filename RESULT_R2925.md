# RESULT R2925

- 时间：2026-12-14 01:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 34.008 -> 33.781 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 799 -> 849 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=32 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=394, bytes=2852110)

## 新收录 (2 张)

- boxnblock｜Box N Block｜@boxnblock_｜打新｜focus:false｜links.x=https://x.com/boxnblock_｜BNB Chain极早期游戏NFT官号(tw=4/粉丝41)，发视频预告Minting soon on OpenSea、WL开放，符合极早期官号预告收录。
- oreparty｜ORE Party｜@oreparty｜挖矿｜focus:false｜links.x=https://x.com/oreparty｜ORE 挖矿 DAO，V2 已在 Solana 主网上线，铸造 Hard Hat NFT 即可参与，极早期且仍可参与

## 观察 / 拒绝

- watch (1): @outrun_market（官号零原创仅转推，无任何自身预告，暂列观察）
- reject (31): @HoodRichies（属个人收藏类KOL账号，主要转发并推广他人项目@perpsonx，并非自身打新预告，没有可供参与的mint。）, @TelcoinTAO（是Telcoin协会的既定运营实体，属成熟组织，发布年会与行业会议信息，并非极早期打新。）, @lanceyyan（AI对齐研究者的个人账号，讨论AI观点，并非项目官号，也没有打新预告。）, @Temi_eo（是摄影师/收藏类个人KOL，转发推广@perpsonx等他人合集并搞抽奖，无自有项目与mint。）, @edeyow（属个人建造者/收藏KOL，围绕已运行的Zyper等工具与已成合集mint，非极早期新发预告。）, @lockstep_eth（属已上线的DeFi收益产品(vaults已直播)，是既有基础设施，非极早期打新mint。）, @quotemarkets（是以太坊上的已上线交易/做市平台(2025年即推出)，属既有基础设施，非极早期打新。）, @nazarius_amb（是期权/RWA领域的个人KOL与大使号，做播客与观点，非项目官号，也无打新预告。）, @meconemarkets（自称构建金融基础设施(交易平台，a16z背书)，属基础设施范畴，无代币/mint打新预告，按规则不收。）, @hamieverse（TCG游戏IP项目，非极早期打新，无参与窗口）, @crypto_ninjas（新闻资讯媒体号，非项目官号）, @selfxyz（身份基础设施项目，已服务2000万用户，非极早期打新）, @ajey_eth（个人KOL号，推广Nyraa交易应用，非项目官号打新）, @newonpolsia（平台新用户公告聚合号，非打新项目）, @drjingle（个人KOL/讲师号，讨论Ordinals与BTC，非项目官号）, @runmothai（AI隐私项目已发币$MOTH并运营，非极早期打新）, @attesta_（GPU算力验证基础设施，非打新项目）, @zolva（日文个人生活号，非加密项目）, @StaxFinance（已发币上线（$STAX 流通并上线 Bitget 钱包），基础设施而非极早期新盘）, @NoosProtocol（NOOS 代币已上线主网并有排放与燃烧，非极早期新盘）, @elyt（个人艺术家账号，非项目官号）, @safetrade（2019 年老牌交易所，非极早期打新项目）, @fantasyfunded（自营交易 prop firm，非加密打新项目）, @CapitalMintMkt（迪拜 prop firm，非加密打新项目）, @PerpsElite（加密永续 prop firm，非打新项目）, @STARKPerps（Starknet 永续 prop firm，$STARKPERPS 代币已上线）, @Frogtoshi_（个人创作者号，Bitcoin Frogs 为老项目，非极早期新盘）, @EkuboProtocol（Starknet老牌AMM DEX，已上线运营多年，属基础设施非极早期打新。）, @FiLnice8（ORE挖矿个人KOL/建设者号，非项目官方，且$ORE已发币上线。）, @perptools（DEXTools旗下perp DEX，2024年已上线多链运营，属老项目非极早期。）, @rgXser（个人艺术家账号，讨论Ordinals安全与艺术，非项目官方极早期发射。）
- 404/失效 (1): @YessahBlessahC
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2926)：ufNext=849, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
