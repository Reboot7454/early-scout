# RESULT R3828

- 时间：2027-01-02 02:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.076 -> 105.05 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2311 -> 2361 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=381, bytes=2995325)

## 新收录 (3 张)

- stockstreetink｜StockStreet｜@StockStreetInk｜台子/Meme｜focus:false｜links.x=https://x.com/StockStreetInk｜Ink 链极早期项目官号（12-28 建号、44 推、91 粉），$STREET 城市建造游戏仍有 144 lots 开放、周赛进行中，仍可参与。
- playprojectspcx｜Project SpaceX｜@PlayProjectSPCX｜打新｜focus:false｜links.x=https://x.com/PlayProjectSPCX｜官号仅 1 推、17 粉、有独立官网 projectspacex.fun，宣布以 $SpaceX 为游戏内经济的 Solana 项目，仍处极早期未发币。
- decay21okb｜Decay Protocol (D21)｜@decay21OKB｜台子/Meme｜focus:false｜links.x=https://x.com/decay21OKB｜X Layer上刚上线的抗量子衰减发射台官号，极早期且仍可参与。

## 观察 / 拒绝

- watch (1): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer上基于Uniswap v4的极早期代币发射台，上线仅2天仍可参与。）
- reject (30): @defi_monk（个人分析师/KOL 号（Syncracy Capital），只评论市场与其他项目，无自有项目或发行。）, @jicapal（个人号（4.1万推），内容为随想，无项目定位、无发行动作。）, @SavitardaGod（NFT 收藏/KOL 个人号，仅转发他人 NFT 项目（hey_its_doodoo 等），无自有发行。）, @Rushpickio（Solana 竞猜游戏，$PICK 已发币上线并已结算多轮奖池，属已上线游戏，无新发行窗口。）, @stockstreet（美股/粉单股新闻机器人号（2010 年建号），与加密打新及 Tape 均无关。）, @MrRayInk（$MRAY 已在 Manta 正式上线（已给 CA），属已发币 meme，无 mint/预售等参与窗口。）, @CallOfTheStarsX（@NakedArmyHQ 旗下既有 NFT 合集品牌（2026-03 建号），近期只做抽奖与艺术赛，无新开盘/一级参与。）, @ClawrenceOnInk（$CLAWRENCE 已发币上线并开始用手续费买销毁 $MNTA，属已上线 meme，无 mint/预售窗口。）, @Treggs6（个人KOL号，讨论Launch to Seed与代币观点，非项目官号）, @DogiDrc20（已发币上线多年的DRC20老项目，非极早期）, @inkrouters（Ink链上AI推理基础设施，已上线产品，非打新）, @luciaprotocol（已启动空投与TGE计划，非极早期且为营销基础设施）, @amiasmg（QED投资人个人号，非项目官号）, @kaleidoswap（已上线主网产品并开源，非极早期打新）, @Leanboysol（已发币上线主网并销售硬件，非极早期）, @QEDInvestors（风投机构官号，非打新项目）, @LiquidiumFi（已上线运营的借贷协议，非极早期）, @turretobelisk（TURRET代币已上线并产生交易量，非极早期）, @Bakxys（LayerZero高管个人号，讨论既有业务，并非极早期项目官方新盘官号。）, @sonsofsatoshi0（长期运营的Ordinals NFT项目，只有日常宣传，无新开盘或早期参与机会。）, @lasercatgg（已上线的Solana狙击与跟单工具，属基础设施，功能已开放，并非极早期打新。）, @LayerZero_Labs（LayerZero官号，但项目早已发币上线（ZRO），并不属于极早期新盘。）, @TheAntAcademy（运营多年的NFT教育社群，粉丝量大，并非极早期打新项目。）, @blakecduncan（Alchemy工程师个人号，无项目打新或预售信号。）, @LoopScale（已成熟运营的Solana借贷协议，并非极早期可参与新盘。）, @HalseyHuth（PayBox创始人个人号，产品已上线运营，并非极早期打新官号。）, @PayBox（成熟产品官号（已上线 iOS/Android/桌面端，接入 Claude/ChatGPT/Grok，获 PayTech 奖、57.5 万用户），非极早期打新机会。）, @kleffew94（个人号（x402 共同作者、前 Coinbase/Replit），仅发表观点与转发，无项目发行。）, @caleb_banister（LayerZero Labs 联合创始人个人号，历史推文稀疏且多为碎片表情，非可参与打新标的。）, @arilitan（个人号（前 LayerZero Labs COO、前 The Athletic CPO），推文极少，无发行相关线索。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3829)：ufNext=2361, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
