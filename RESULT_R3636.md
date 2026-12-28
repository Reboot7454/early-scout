# RESULT R3636

- 时间：2026-12-29 00:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.158 -> 111.149 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2062 -> 2112 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3045828)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号确认 testnet 已开放、可创建并交易代币，仍可参与。）, @AstraCoreGlobal（自身为已上线钱包基础设施，仅官方协助第三方 $CALLDOG 在 ThumbLaunchpad 白名单销售，非自有打新，列观察。）
- reject (32): @heyrobinsi（项目官号已公布 CA 并上线代币与质押（12-28「HeyRobin is live」），属已发币上线，不符合未开盘打新门槛。）, @JackyGekko（个人 NFT/链上研究 KOL 号，内容为行情评论与第三方 mint 提及（如 BlockBond 免费 mint），非项目官号打新。）, @valhist（个人 KOL 主导的 Coming soon 预告（选 15 个钱包）指向 valhistgame 游戏项目，属游戏+个人号，非打新/发射台。）, @albusxyz（社区运营个人号，仅宣布自建 @Mavericks_DAO 与个人经历，无 mint/预售或代币预告。）, @Jookiaus（个人号在组建数据行业买家/卖家私密人脉群，与加密打新、发射台无关。）, @BerkeleyRL（伯克利 RL 研究项目官号，仅发研究观点与课程/环境进展，无任何加密代币或铸造预告。）, @ganjathang（个人号推广 perpupfun 永续市场协议，属 perp 类且为个人账号发声，非项目官号打新预告。）, @Lotion_joe（个人行情/叙事 KOL 号，内容为币价吐槽与赛道点评，无自有项目预告。）, @Bandit_IRL（低粉个人喊单号，反复推广已发币的 @dphnAI（带 Base 合约），非官号、非未开盘项目。）, @0xLamps（个人账号（前 Stargate 成员）日常观点与产品吐槽，无自有项目 mint/预售预告。）, @satrush（已上线运行、有代币与赛季排行榜的成熟挖矿游戏，非极早期可参与项目。）, @Oringold_（个人 KOL 号，仅做 CAS20 叙事解读与喊单，非项目官号。）, @CyreneAI（已上线运营的资本基础设施平台，持续上线第三方项目，非极早期。）, @amiasmg（QED 投资人个人号，内容为 fintech 观点，非项目官号。）, @ethnimbus（以太坊客户端基础设施团队，非打新项目。）, @QEDInvestors（传统 fintech 风投机构官号，非加密打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，内容为 ATLAS 上线宣传，非极早期项目官号。）, @miju_xmr（个人 KOL 号，转发 TapeOut 生态内容，非项目官号。）, @LayerZero_Labs（LayerZero 官方机构号，已成熟项目，非极早期打新。）, @Aurix_FLR（Flare 上 DEX+NFT 市场，产品与 Songbird 市场均已上线，属老项目/基础设施且无新代币或铸造预告。）, @blakecduncan（Alchemy 区块链基础设施工程师个人号，仅技术讨论，无项目或铸造信息。）, @LoopScale（Solana 订单簿借贷协议已是成熟上线项目，多金库运行中，非极早期打新。）, @HalseyHuth（MoonPay/PayBox 团队成员个人号，内容为 x402 与 AI 工具评论，无项目预告。）, @PayBox（面向 AI Agent 的钱包产品已多端上线，属基础设施，无自有代币或铸造预告。）, @kleffew94（x402 共同作者、前 Coinbase 员工个人号，仅 AI 与产品观点，无项目预告。）, @HODLonAnubis（$HODL 已在 Anubis Chain 的 OFTFUN 发行并上 CoinGecko，属已发币上线 meme，不再收录。）, @Anubis_Labs（AnubisChain 生态孵化/资本机构，内容为生态项目点评与声明，无自有铸造或代币首发。）, @caleb_banister（LayerZero 联合创始人个人号，仅零星互动，无项目打新或铸造预告。）, @Rocket_Swap_（已上线运营的 DEX（V2/V3 池、My Positions、Range Limit 均已上线），2023 年建号、416 条推文，无任何新 mint/预售或早期参与动作，属已发币上线老项目。）, @arilitan（个人号（前 LayerZero COO），仅 2 条原创且多为转推与投资感想，无项目官号预告，无可参与动作。）, @omniriskio（AI 加密风险分析工具号，推文为鲸鱼/流动性科普短句，无代币、mint、预售或候补预告，属分析类基础设施，不满足新收录两条。）, @solquicks（个人 KOL 号（SatRush 的 Fox、@domaprotocol 创作者，2012 年注册、3.6 万条推文），非项目官号，无任何早期可参与动作。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3637)：ufNext=2112, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
