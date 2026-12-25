# RESULT R3482

- 时间：2026-12-25 19:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.615 -> 114.614 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 596 -> 646 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=404, bytes=2967976)

## 新收录 (1 张)

- ordinalos｜Ordinal OS / noshilabs (BAWK)｜@ordinalOS｜打新｜focus:false｜links.x=https://x.com/ordinalOS｜@noshilabs 官号刚发布「BAWK mint live」，是一个极早期铭文项目，目前仍可参与铸造，符合两条收录门槛。

## 观察 / 拒绝

- watch (1): @Inkwell_trade（这是 Ink 链上的交易终端，账号于 2026-12-24 才创建、产品已上线，但暂时没有铸造、积分或空投等可参与的打新环节。）
- reject (32): @jonasciplickas（这是个人 VC（风险投资）投资人（ScaleVP）的日常评论账号，不是项目官方账号，也没有任何发行或预告。）, @jcspinell（这是 CollabFund 的 GP（普通合伙人）个人账号，只转发和点评投资观点，并不是项目官方账号。）, @RyanMWexler（这是 Signalfire 的 VC（风险投资）个人账号，内容是对被投项目和行业做点评，不是项目官方账号。）, @arpanpunyani（这是 Garuda VC 联合创始人的个人账号，推文都在庆祝被投项目融资，不是项目官方账号。）, @christine_tsai（这是 500 Global 的 CEO 个人账号，内容为生活与节日推文，不属于项目官方账号。）, @AtomusVentures（这个账号看起来是新设立的风投机构账号，注册于 2026-05，至今没有任何推文，也没有出现任何发行或预告信号。）, @asbryx（这是个人 KOL 账号，自称 @emperorjournal_ 的「fraction」，推文只是点评 @conso_xyz 等项目，不是项目官方账号。）, @0xiodotxyz（这是 Octra 生态中的非托管钱包，只发布插件和 iOS 版本的迭代更新，属于基础设施或工具，且没有打新动作。）, @amiasmg（QED Investors 是合伙人个人号，不是项目官方账号；推文只有行业评论和转发，没有打新或预售线索）, @QEDInvestors（这是老牌金融科技 VC 机构的官方账号，不是加密打新或预售项目，也没有可参与的 mint）, @Bakxys（LayerZero Labs CBO 的个人号，ATLAS 已 officially live，这是成熟项目动态，不是极早期可参与机会）, @LayerZero_Labs（LayerZero 是已发币（ZRO）的成熟项目官方账号，两条推文只谈二级市场增持，不是极早期项目）, @clanker_world（Base 上成熟的 token 发射台，已部署 150 万+ 代币，运营已久，不属于极早期、仍可参与的项目）, @Hannah_juzi（中文行情和新闻解读 KOL 个人号，不是项目官方账号，按规则不收）, @blakecduncan（Alchemy 开发者个人号，讨论以太坊和账户抽象话题，不是项目官方账号，也没有打新线索）, @world_of_stark（Starknet 链上卡牌游戏官方账号，虽然极早期、已在 testnet 开放 playtest，但规则明确游戏类不收）, @LoopScale（Solana 借贷协议，已上线多个 vault 并积累了较大 TVL，是成熟 DeFi 项目，不属于极早期）, @HalseyHuth（Moonpay/Paybox 生态个人账号，内容为 AI 和支付讨论，不是项目官方打新账号）, @PayBox（AI Agent 钱包已是 iOS/Android/Desktop 全端上线的成熟产品，非极早期打新或预售项目。）, @kleffew94（个人号（x402 共同作者、前 Coinbase/Replit），非项目官号，不收。）, @caleb_banister（LayerZero Labs 联合创始人个人号，非项目官号且 LayerZero 早已发币上线。）, @arilitan（个人号（前 LayerZero COO），非官号，无任何可参与的早期发行信息。）, @AnubisLayer1（Anubis Chain 主网已上线数月、280M 交易 2M 账户，属老项目 L1 基础设施，非极早期。）, @omniriskio（AI 加密风险情报工具，已持续运营的资讯/分析产品，非极早期可参与发行项目。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新无关。）, @ryanzarick（LayerZero CTO 个人号，ATLAS/Zero 已 live，属老项目技术号，不收。）, @SteakhouseFi（机构级 DeFi 金库与咨询业务已成熟运营，属老项目，非极早期可参与发行。）, @reservoir_xyz（Agua Global Carry 金库已上线数月、TVL 20M+，属已上线收益产品，非极早期打新。）, @Rocket_Swap_（该账号是已上线的 DEX 产品，在推广 V2/V3 流动性、活动看板等成熟功能，没有 mint 或预售预告，因此不属于极早期可参与的机会。）, @altagers（这是个人或工具向的 builder 账号，只发布 Base builder code 数据页、节日礼物树等活动，没有代币发行或预售预告，不属于打新标的。）, @Avimanyutwt（虽然 bio 自称 stealth 创始人，但推文全是 Devin 免费额度、Karpathy 传闻等 AI 内容搬运和推荐链接，没有具体项目官号或可参与的发行。）, @web3lgx（该账号是 TapeOut 生态的中文日报或 KOL 号，只转录社区动态和语录档案，不是项目官号，也没有新的发行或预售。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3483)：ufNext=646, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
