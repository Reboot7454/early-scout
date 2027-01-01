# RESULT R3804

- 时间：2027-01-01 14:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 107.519 -> 107.485 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1111 -> 1161 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2997239)

## 新收录 (2 张)

- arkxmove｜Arkx｜@Arkxmove｜打新｜focus:false｜links.x=https://x.com/Arkxmove｜X Layer 官号是后量子迁移协议，2026-12-31 才创建、仅 35 条推文，$ARKX 已可使用，极早期仍可参与，符合两条收录门槛
- layermindai｜LayerMind｜@LayerMindAI｜打新｜focus:false｜links.x=https://x.com/LayerMindAI｜X Layer AI DeFi 官方账号，2026-12-31 才创建、仅 34 条推文，$LYMIND 与 Liquidity Layer 当日上线，属极早期仍可参与

## 观察 / 拒绝

- watch (3): @conesdotfun（官号零推文，无任何预告或项目信息，暂列观察）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自宣 $LCI 空投 Season 1 与 Pre-TGE 空投正在进行，TGE 定于 2027 Q1，极早期且仍可参与。）, @InkBoundsNft（新建极早期 NFT 官号（0 推文、无官网），官号尚未发布任何预告或参与入口，先列观察本轮不建卡。）
- reject (29): @corpdevv（个人KOL号，内容为推广他人代币，非项目官方号）, @sir_replicator（已发币上线（pumpfun代币），非极早期未开盘项目）, @GeneralWeigs（个人NFT收藏/推广号，非项目官方号）, @Digtownxyz（游戏类项目，按规则游戏不收）, @CryptoProwess（个人收藏/观点号，非项目官方号）, @coleJJ3（AI创作个人号，非加密项目官方号）, @alexandrafted（个人KOL号，无自有项目）, @dougen_btc（个人Ordinals收藏者/OrdinalsBot创始人，非新项目官号）, @nft_brewer（个人KOL号，内容为评论他人代币，非项目官方号）, @Treggs6（个人号，仅泛谈 Launch to Seed 与投资观点，无自身可参与的打新或 mint 入口。）, @amiasmg（QED 合伙人个人号，内容为 fintech/AI 行业讨论，与打新无关。）, @sonsofsatoshi0（比特币 Ordinals 老项目，已上线运行已久，本轮无任何新 mint 或预售预告。）, @BOCCHI_GDL（日本偶像团体官号，内容为演出与周边票务，与加密打新无关。）, @QEDInvestors（QED 投资机构官号，内容为 fintech 研报与人物观点，非打新项目。）, @Bakxys（LayerZero Labs CBO 个人高管号，宣传已上线的 ATLAS，非极早期打新项目。）, @TheAntAcademy（NFT 教育/社群老号（14.5 万推文），内容为 School of NFTs 社群口号，无具体 mint 或参与入口。）, @LayerZero_Labs（LayerZero 官方号但 ZRO 早已上线，2 条推文均为资产负债表回购公告，非打新机会。）, @blakecduncan（这是 Alchemy 工程师的个人账号，不是项目官方账号，也没有任何打新或发射动作）, @LoopScale（这是 Solana 上的订单簿借贷协议，已运行多年，粉丝超过 3.6 万，代币早已上线，不属于极早期项目）, @HalseyHuth（这是 MoonPay 与 PayBox 成员的个人账号，不是项目官方账号）, @PayBox（这是 AI Agent 钱包产品，已拥有 4.5 万粉丝，上线百天已有 57.5 万用户，属于成熟产品，不是极早期打新）, @kleffew94（这是 x402 作者、前 Coinbase 成员的个人账号，只发表观点，不是项目官方账号）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，不是新项目官方账号，也没有打新动作）, @arilitan（这是前 LayerZero COO 的个人账号，只转发和闲聊，没有项目官方或打新信息）, @omniriskio（这是加密风险情报分析类官方账号，只发布行情或风险科普内容，没有代币或发射动作，而且内容已停更约半年）, @EudemoniaCC（账号自述为 OKX Web3 增长负责人，内容主要是 OKX DEX、XLayer 推广和个人年度感悟，属于个人 KOL 号，并非项目方官号或极早期可参与窗口。）, @Astraluna66（东方占卜师、币安及欧易广场创作者个人号，内容为命理、投资心态与交易所活动，无项目方任何发行或参与信息。）, @liuxiaolin（2 关注、0 粉丝、仅 1 条推文「working」，无项目定位、无官网、无预告，无法构成极早期官号线索。）, @mboilyETH（比特币生成艺术家个人号，内容为 DMT-CENT 系列作品拍卖与转推，属于已开拍/已售的艺术家作品，并非新项目官号或仍可参与的极早期发行。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3805)：ufNext=1161, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
