# RESULT R3638

- 时间：2026-12-29 01:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.105 -> 111.089 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2162 -> 2212 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3048433)

## 新收录 (4 张)

- valhist｜Valhist｜@valhist｜打新｜focus:false｜links.x=https://x.com/valhist｜官号自宣「coming soon」并称从评论选 15 个钱包，自有站 valhistgame.space，属极早期仍可参与。
- mineonchain｜mineonchain｜@mineonchain｜挖矿｜focus:false｜links.x=https://x.com/mineonchain｜12-28 新号，bio 明示「每钱包免费领蛋，在 Ink 上挖矿」并有官网，极早期仍可参与。
- usefablers｜Fablers｜@usefablers｜打新｜focus:false｜links.x=https://x.com/usefablers｜12-28 新号，官号发 ./wallets_drop.exe「startings soon」预告并标明 Ink 链，属官方预告的极早期项目。
- kilntrade｜Kiln｜@Kilntrade｜台子/Meme｜focus:false｜links.x=https://x.com/Kilntrade｜X Layer 上一键发币的极早期发射台，官号12-28刚上线，仍可参与，收录到台子/Meme类。

## 观察 / 拒绝

- watch (3): @albusxyz（个人号转型建 @Mavericks_DAO，无 mint/白名单等可参与动作，先列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，官号宣布testnet已开放，仍可参与）, @moonblastfun（EVM 发射台已上线运营多月（1774条推文），非极早期且无新开盘钟点，列入观察。）
- reject (27): @RamzRiyadh（KOL/交易员分析号，只解读 x402、AI 推理，无自有项目与可参与入口，不收。）, @jravise332（信息极少的个人小额账号，只有零散互动与 @inkpirates 提及，非项目官号。）, @uniqtrace（已上线的 Telegram CA 提醒/AutoBuy 工具，属基础设施工具，非打新项目。）, @BagWorkersHQ（创作者/抽奖号，内容为给 Primals 等做二创与赠品活动，非自有打新项目。）, @mimcoinbtc（$MIM 已发币上线（Solana 合约已公布），属已上线老项目，Ink 仅为其扩展预告，不收。）, @Jookiaus（个人数据中间人账号，组建数据买卖私群，与加密打新无关。）, @Oringold_（中文KOL/叙事解读号，非项目官号，无自身可参与打新）, @CyreneAI（已上线运行的Solana融资平台，非极早期，且属基础设施）, @amiasmg（QED投资人个人号，非项目官号）, @ethnimbus（以太坊客户端基础设施团队，非打新项目）, @Gocarlinhabtc（个人比特币挖矿内容号，非项目官号）, @QEDInvestors（传统VC机构号，非加密打新项目）, @hypeID_fun（$HYPEID已发币上线，非极早期）, @Bakxys（LayerZero高管个人号，非项目官号）, @LayerZero_Labs（LayerZero Labs官方号，项目已成熟发币，非极早期）, @blakecduncan（Alchemy 工程师个人号，只谈技术与观点，没有项目打新或预售信息。）, @lasercatgg（Solana 狙击、跟单工具，属于交易基础设施，不是打新或发新项目。）, @LoopScale（Solana 借贷与信贷市场协议，已成熟运营，不是打新标的。）, @HalseyHuth（Moonpay/Paybox 员工个人号，主要讨论 x402 与 AI 代理观点，无打新信息。）, @PayBox（AI Agent 钱包产品已多端上线、4.5万关注，非极早期且无打新动作。）, @kleffew94（Coinbase/Replit 背景个人号，谈 agent 接口与观点，无项目预告。）, @HODLonAnubis（$HODL 已在 Anubis Chain 上线并向 CoinGecko 收录，属于已发币项目。）, @AstraCoreGlobal（AstraCore 钱包/DEX 产品官号，已运营并仅为他人预售导流，非极早期打新主体。）, @Anubis_Labs（这是 AnubisChain 生态孵化器和资本机构官号，已运行多年，并有多条生态代币上线，属于老项目和基础设施，不是可参与的极早期打新机会。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，以闲聊和转推为主，并非项目官方推特，按规则个人号不收。）, @Rocket_Swap_（RocketSwap 是已在 AnubisChain 运行的 DEX，2023 年建号、416 条推文，属于已上线运营的老项目，不是极早期可参与机会。）, @arilitan（该账号是前 LayerZero COO 的个人号，仅有 2 条原创推文和转推，并非项目官方推特，按规则不收。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3639)：ufNext=2212, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
