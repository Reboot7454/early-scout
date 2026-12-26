# RESULT R3554

- 时间：2026-12-27 07:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.259 -> 113.257 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1079 -> 1129 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2986261)

## 新收录 (1 张)

- buildonfork｜Fork｜@BuildonFork｜台子/Meme｜focus:false｜links.x=https://x.com/BuildonFork｜极早期台子/Meme 项目，官号预告 Launchpad V1 即将上线，仍可参与

## 观察 / 拒绝

- watch (2): @RaccooonForge（Tape/电路生态个人开发者号，TapeCircle 早期但非独立项目官号）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeEVM 发射台，极早期且 testnet 已开放可参与，官号自发布预告）
- reject (31): @himanshustwts（AI/科技资讯KOL个人号，无项目、无打新预告，非极早期项目官号）, @SkeleBuddies（已上线NFT合集（4,444枚），属老项目，非极早期可参与打新）, @FrizCollects（NFT创始人个人号，内容为抽奖与日常，非项目官号打新）, @N3M3S1S_555（艺术家/联合创始人个人号，内容为日常互动，非项目官号）, @Demosthenes555（MallardOrder联合创始人个人号，内容为抽奖与观点，非项目官号）, @salekper（Sterlinglabs创始人个人号，仅2条转推无原创，无打新线索）, @mas_0xx（社区成员个人号，内容为交易与日常，非项目官号）, @gloamlabs（隐私基础设施/技术公司（Pleat、Raspel），属基础设施类，按规则不收）, @AnonChangecom（已运营的即时兑换服务（无KYC），非极早期打新项目）, @wsisaac（DeepMind科学家个人号，内容为AI研究观点，非加密项目）, @2013（空账号，无推文无官网无 bio，无法确认项目真实性）, @amiasmg（QED 合伙人个人 VC 号，非打新项目官方号）, @AgenticSportsHQ（已发币 $asports 且运营成熟，perps 台子非极早期）, @QEDInvestors（VC 投资机构官号，非打新项目）, @xiaozhanyangx（个人开发者号，TapePing 等工具类非打新机会）, @Bakxys（LayerZero Labs CBO 个人号，大项目已发币非极早期）, @CrawlScan_（已上线已发币的代币扫描工具，非打新机会）, @LayerZero_Labs（LayerZero 官方号，但项目已上线 $ZRO 且属于成熟老项目，非极早期可参与，两条门槛均不符。）, @blakecduncan（个人号（Alchemy 工程师），内容为以太坊与 agent 观点评论，无项目官号属性。）, @LoopScale（借贷协议官方号，产品与多链金库已上线运营，属成熟 DeFi，与极早期打新无关。）, @HalseyHuth（个人号（PayBox 与 Moonpay 成员），内容是 x402 与 agent 观点，不是项目官号。）, @PayBox（AI agent 钱包产品号，iOS、Android、Web 均已上线运营，属已发布产品而非极早期可参与的发行。）, @kleffew94（个人号（x402 联合作者，前 Coinbase、Replit），只谈技术观点，不涉及早期发行。）, @caleb_banister（LayerZero 联创个人号，内容为零散玩梗和回复，不是项目官号，项目本身早已发币上线。）, @arilitan（个人号（前 LayerZero COO），仅有零星转发和被投项目推荐，不是项目官号。）, @omniriskio（AI 链上风险数据工具号，推文为行情观点文案，属基础设施或数据服务，没有早期发行，且近期已停更无预告。）, @ryanzarick（LayerZero 联创兼 CTO 个人号，讨论的是 Zero/ATLAS 已上线项目与 post-quantum 路线图，不是新项目官号。）, @SteakhouseFi（机构级稳定币收益金库与顾问，产品已在 Morpho、Base 上线长期运营，非极早期打新项目。）, @reservoir_xyz（Agua 等收益金库已上线数月、TVL 超 2000 万，属已发行上线的成熟产品，非极早期。）, @MeteoraEco（Solana 成熟发射台生态官号（已发币上线），Shipmas 为营销活动，非极早期新项目。）, @spockwoz（创始人个人号（项目官号为 @corpus_protocol），且属 AI agent 基础设施，非打新官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3555)：ufNext=1129, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
