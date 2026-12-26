# RESULT R3522

- 时间：2026-12-26 15:47 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.024 -> 114.022 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2596 -> 2646 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2998206)

## 新收录 (4 张)

- oopsquest｜Oops｜@oopsquest｜台子/Meme｜focus:false｜links.x=https://x.com/oopsquest｜极早期 Solana 游戏发射台，官号明确每局游戏配 Solana 币、持币者投票、交易费资助 AI 开发，仍可参与。
- frogypixel｜Frogy｜@frogypixel｜打新｜focus:false｜links.x=https://x.com/frogypixel｜极早期 NFT 项目，官号明确 whitelist is open、每包免费 rip，仍可参与。
- blumplaunchpad｜BLUMPAD｜@BlumpLaunchpad｜台子/Meme｜focus:false｜links.x=https://x.com/BlumpLaunchpad｜12-26 新建官号、极早期发射台且在 Ink 上线 $BLUMP，仍可参与，按发射台规则收录。
- mysterylaunchpa｜Mystery Launch｜@mysterylaunchpa｜台子/Meme｜focus:false｜links.x=https://x.com/mysterylaunchpa｜Solana 盲盒 meme 发射台官号，建号 11-18、仅 10 推 50 粉，今日完成代币重启并上线首个盲盒 meme，产品仍极早期可参与。

## 观察 / 拒绝

- watch (4): @FukuchanETH（$FUKU 为 Kabosumama 救助犬叙事 meme，官号已发币但未见明确 mint/预售参与入口，先观察。）, @arbarbhype（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 上极早期套利基础设施官号，明确 soon 预告，仍可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，testnet 已开放、可创建并交易代币，仍可参与。）, @Deoksangi（GIWA 链吉祥物号，内容为 GM/活动图，未见具体 mint 或参与入口，先观察。）
- reject (26): @safishamsii（Graphify 为成熟 AI 代码工具，已有 200k 用户与 ARR，非加密打新项目。）, @IamVeeraa_（AI 工具/求职链接搬运类 KOL 号，无项目方打新内容。）, @karnsaroya（Re 创始人个人号，内容为再保险/宏观观点，非极早期打新项目。）, @didi_xbt（AI 工具/漏洞赏金链接搬运 KOL，非项目方打新号。）, @Tokenized99（个人挖矿返佣/邀请码聚合号，非任何项目官号，纯 KOL 推广。）, @amiasmg（QED Investors 合伙人的个人号，属 VC 个人观点，无打新线索。）, @QEDInvestors（老牌 fintech 风投机构官号，仅发行业研报，无任何打新/发射。）, @Bakxys（LayerZero Labs 高管个人号，非新项目官号，供职项目已成熟发币。）, @LayerZero_Labs（LayerZero 官方机构号，ZRO 早已发币上线并增持回购，属成熟老项目。）, @blakecduncan（Alchemy 工程师个人号，发基建/AI 观点，无项目发射。）, @LoopScale（Solana 上已运营的借贷协议官号，多个金库已上线，非极早期打新。）, @HalseyHuth（个人号（Moonpay/Paybox 员工），内容为 AI 与 x402 讨论，非项目官号。）, @PayBox（AI Agent 钱包基础设施已上线多端产品，无代币发行或早期发射线索。）, @kleffew94（个人号（x402 作者/前 Coinbase、Replit），推文均为观点分享，无项目预告或可参与打新动作。）, @caleb_banister（LayerZero 联创个人号，推文为日常互动，无任何可参与的早期打新线索。）, @arilitan（个人号（前 LayerZero COO、前 The Athletic CPO），仅 2 条原创，无项目预告。）, @omniriskio（AI 链上风险情报/分析产品，已持续运营三个月以上，只有内容输出，无 mint、预售或早期参与入口。）, @J72MeDia（足球集锦剪辑媒体号，与加密融资/打新完全无关。）, @ryanzarick（LayerZero CTO 个人号，推文讨论 Zero 抗量子路线图与 ATLAS，非可参与的新盘，属老项目团队个人身份。）, @SteakhouseFi（成熟 DeFi 金库/顾问机构（Morpho、Base 合作，成立多年），已上线无早期参与机会。）, @reservoir_xyz（Agua Global Carry 等收益金库已运营 4 个月、TVL 上千万，项目成熟，不是极早期可参与打新。）, @deanhollis99（11 粉个人号，内容为赏金平台/Escrow 推广刷量（带固定串），非项目官方账号。）, @Keya_9x（个人内容创作者/TapeOut 生态大使，自写推广长文，非项目官号，无 mint/预售或参与窗口。）, @Jiajia_OKX（OKX 官方社区大使/品牌经理的直播抽奖内容号，交易所侧活动，非极早期项目官号。）, @xiaozhanyangx（个人开发者号，发布 TapePing 网页客服工具，属成熟生态应用而非新代币/发射台，无参与窗口。）, @3d_punk（个人 NFT 艺术家号，2021 年老号，最新白名单帖为 10-11 旧活动，非极早期项目官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3523)：ufNext=2646, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
