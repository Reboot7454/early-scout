# RESULT R3728

- 时间：2026-12-31 00:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.005 -> 108.994 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 428 -> 478 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=68 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3062577)

## 新收录 (2 张)

- boi-market｜BOI｜@boi_market｜打新｜focus:false｜links.x=https://x.com/boi_market｜Ink 链上 NFT 协议官号，极早期且官号明确发布 whitelist 资格预告（Level 5 Smols 持有者），仍可参与。
- btcpadtech｜BTCPAD｜@btcpadtech｜台子/Meme｜focus:false｜links.x=https://x.com/btcpadtech｜Solana发射台极早期，官号开放whitelist且明确仍可参与

## 观察 / 拒绝

- watch (5): @sir_replicator（疑似 AI 克隆叙事实验号，内容为文学化独白，无官网、无明确代币/mint 预告，仅列观察。）, @Treggs6（个人号，讨论Launch to Seed机制但无官号确认的mint或开盘时间）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer上极早期发射台，官号活跃发布功能与创作者激励，仍可参与）, @HumanBehindArt（官号无任何推文，仅有官网与bio，无法确认项目进展）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期抗量子 L1 官号，测试网已上线、水龙头开放可参与，符合极早期可参与标准。）
- reject (27): @vikdevs（West Kite 是物理世界数据 API 基础设施，非打新/发射台，且无任何 mint/预售预告。）, @sir（个人号，内容为政治/时事评论，无任何项目或代币发行信息。）, @Book_of_Ink（$BOOK 已发币上线并有 CA、已提交 CoinGecko 申请，属已上线项目，非极早期。）, @Chain0xs（个人交易者/KOL 号，内容为 Litecoin 行情与 launchpad 讨论，非项目官号。）, @asanso（以太坊基金会研究员个人号，内容为密码学论文讨论，非项目发行号。）, @HODLonAnubis（$HODL 已在 Anubis 链上线并持续 meme 运营，属已发币老项目。）, @bando100x（个人 degen 交易者号，内容为持仓与吐槽，非项目官号。）, @Onepeterrr（个人 KOL 号，内容为 OKX 链 trenching 收益分享，非项目官号。）, @like（个人号，非项目官号，无打新或发射台内容）, @alloco_fi（ETFT平台已正式上线，非极早期，且非CAS20/BEP-702发射台）, @OnChainGm（已上线多链工具平台，非极早期打新项目）, @luciaprotocol（已发币并启动空投活动，非极早期，且为营销基础设施非发射台）, @ocelot_fi（杠杆代币平台已上线多资产，非极早期打新项目）, @amiasmg（个人号，QED投资人，无项目官号预告）, @rCOMSDEP（加纳社区矿业发展项目，非加密打新项目，无代币或发行计划。）, @MoonCoinMemeBsc（已发币并在 bonding curve 阶段，属已上线 meme 币，非极早期未开盘项目。）, @deloraprotocol（已上线多链跨链 API 基础设施，非极早期打新项目。）, @QEDInvestors（传统 fintech 风投机构账号，非加密打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号。）, @OpportunityDeFi（已上线链上期权协议，Ambassador 招募属社区运营，非极早期打新。）, @LayerZero_Labs（LayerZero Labs 官方账号，已发币 ZRO，属老项目。）, @axxel_ai（已上线 AI 量化交易台，属已运营产品，非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，非项目官号。）, @LoopScale（经营多年的已上线借贷协议（Solana 信用市场，1.4k 推、3.6 万粉），非极早期，也没有官号预告的 mint、waitlist 等可参与机会。）, @HalseyHuth（个人号（MoonPay／PayBox 团队成员、投资人、Ranger），并非项目官方号，也没有任何发行或参与预告。）, @PayBox（已上线的 AI Agent 钱包或支付基础设施，覆盖 iOS、Android、桌面和网页，成熟产品；官号只有产品宣传和转发，没有 mint、预售或白名单等参与入口。）, @newgodev（个人 Web3 安全研究员账号，主要发布自研开源工具，如 turbo-3d-render、chrome-allow-fast；不是项目官方号，无发行或参与机会。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3729)：ufNext=478, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
