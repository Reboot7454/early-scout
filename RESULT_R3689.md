# RESULT R3689

- 时间：2026-12-30 04:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.612 -> 109.609 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1595 -> 1645 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=451, bytes=3064333)

## 新收录 (3 张)

- qwestive｜Memesis (Mimbo)｜@qwestive｜打新｜focus:false｜links.x=https://x.com/qwestive｜开发者自营官号，Memesis/Mimbo AI 演化 meme 实验极早期且说明帖 8.8 万浏览，pumpfun 代币仍可直接买入参与。
- collectiveuser｜Collective｜@collectiveuser｜台子/Meme｜focus:false｜links.x=https://x.com/collectiveuser｜这是Solana上的极早期发射台，官方号明确介绍其名为「发币自带DAO金库」的机制，项目仍在建设期，仍可参与。
- blitzonink｜InkBlitz｜@BlitzOnInk｜台子/Meme｜focus:false｜links.x=https://x.com/BlitzOnInk｜Ink 链官方项目号，17 条推文极早期，官号明确官宣 NFT/Token/Launchpad 尚未发行且真实合约将在此首发。

## 观察 / 拒绝

- watch (4): @Primamarkets（官号 0 条推文、无任何预告，仅简介写 Solana 信息市场，无参与入口，先观察等官号发声。）, @UmbraPrivacy（该项目的官方号已上线多时，并非极早期项目；不过它提到Elysium存款现已开放，因此我先将她列入观察，等待后续是否有发行事件。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号仍处于预TGE阶段：预TGE空投Season 1正在进行，closed beta招募中，TGE在2027年第一季度。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是DogeOS上的极早期代币发射台：测试网已全面开放，用户可用$DOGE创建代币，且它已被MyDoge收录。）
- reject (27): @Jasonwuloveai（个人 AI、机器人开发分享号，非项目官号，也无代币或 mint 线索。）, @iLLAdvRoruko（个人 KOL 观点号，内容为 @normiesART Agent NFT 讨论，非项目官号。）, @77Saunas（实体桑拿定制商账号，内容为桑拿建造与健康科普，与加密打新无关。）, @BiaLos（NFT 艺术家个人号，自家系列 mint 已顺利完成上线，非极早期可参与项目。）, @AmbitiousTuu（个人撸毛抽奖号，多为转推，仅参与 Ginko Seed 等第三方活动，非项目官号。）, @Ox_pms（以 GTD 抽奖转发为主的 KOL 号，为他人项目做活动，自身无产品预告。）, @bsentrylauncher（代币已在 Ink 上开盘上线并完成空投（12-30 官号称 live），属已发币上线，不收。）, @Nishat20907456（空投与 NFT 撸毛 KOL，主要转发他人项目抽奖，非项目官号。）, @Treggs6（这是个人的KOL/建设者账号，主要发布对发币模式的评论，并非项目官方账号。）, @OnChainGm（这是已上线的多链水龙头和任务聚合工具（28k粉丝，2025年创建），属于基础设施，并非打新标的。）, @xwinfinance（这是2020年创建的老牌DeFi资管平台，已长期运营，不属于极早期项目。）, @ZeroScanNet（这是第三方社区的区块浏览器和数据看板，属于基础设施，并非打新或发射机会。）, @SlateAgent（$SLATE 已于12-30通过Montra在Elysium上线并开始交易；代币已发行，不符合极早期条件。）, @ApexRisingio（这是成熟的跨链DEX和永续交易平台，$APEX已发行并上线，生态覆盖36链，属于老项目。）, @flipwf（FLIP 是公平发射台，$FLP 已发币上线并登上行情站做推广，不是仍可参与的极早期项目。）, @dogdamassa（$DOG 与 DOG CITY 老 meme 社区号，代币早已发行，内容为持币喊单。）, @ianai_lab（个人 KOL 号，内容为 $DOG/BTC 行情科普，非项目官方账号。）, @TangoTango（个人号只转推，为 $DOG、$LOBO 做推广，并非新项目官网号。）, @Jova_Beta（$DOG 持有者社区的推广号，代币早已在 Bitcoin 与 Solana 上流通，属老项目。）, @BMCryptoSwe（比特币 Runes/Ordinals 数据媒体号，只跟踪 $DOG 链上数据，不是新项目官方账号。）, @etherfuse（RWA 稳定债平台已上线运营，推出 Virtual Accounts 与 Principal Tokens，属成熟老项目，非打新阶段。）, @Simon7394466717（个人号推广 @tapeupio 的 $BEM/UP 买盘并附邀请码，不是项目官方账号。）, @JustTellMurphy（非加密的桌面 AI 工具，仅 waitlist 早期试用，无代币或 mint，不属打新范围。）, @ALGO_BRO（Algorand 生态资讯/KOL 号，只转述 @TxnLab、BlackRock 等第三方消息，没有自有代币、官网或可参与的一级发行入口，属于已上线老项目 $ALGO 的社区内容号。）, @payward（Payward 是 Kraken 母公司（2013 年成立、万级粉丝），xPO 私募股权代币化由 Kraken 承销、面向合规与机构投资者，不属于极早期仍可参与的打新项目。）, @agora_（日文个人生活/动漫吐槽号，内容为恋爱纠纷与动画评论，无任何加密项目、官网或参与入口。）, @OxMullha（时间线 20 条全部为转推、无任何官号原创内容，既无官网也无自身代币或参与入口，无法确认是有项目主体的官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3690)：ufNext=1645, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
