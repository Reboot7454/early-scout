# RESULT R3618

- 时间：2026-12-28 15:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.78 -> 111.778 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1162 -> 1212 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3018369)

## 新收录 (1 张)

- meowzillamemex｜Meowzilla｜@MeowzillaMemeX｜台子/Meme｜focus:false｜links.x=https://x.com/MeowzillaMemeX｜极早期Solana meme官号，已发$MEOWZILLA合约并持续预热，仍可参与。

## 观察 / 拒绝

- watch (3): @perpimons（Solana上PhoenixTrade宠物游戏，功能已上线但属游戏类，且无代币/预售动作。）, @PlokETH（自称ERC-417实验代币，但0推文、无官网、无任何可参与信息，仅简介描述。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的模块化代币发射基础设施官号，极早期（fol63/fwing20/tw89），测试网已全开放仍可参与。）
- reject (30): @nicholasjgannon（个人AI研究/评论号，无项目、无代币、无打新动作。）, @0xRajeev（以太坊安全研究员个人号，无项目发射或打新信息。）, @1206Devisjim（个人生活/足球内容号，与加密打新无关。）, @ace（科技产品评测YouTuber个人号，与加密打新无关。）, @acegiwa（空账号，0推文、无简介、无项目信息。）, @unredacted_org（501(c)(3)互联网隐私非营利组织，明确声明不发代币，非打新项目。）, @SolanaVikingsIO（Solana链上游戏，RAID代币已上线开盘，属已发币游戏项目，按规则不收。）, @Tokenized99（Pi 挖矿/空投推广 KOL 号，靠邀请码拉人头，非项目官方推特，也不是新盘。）, @amiasmg（QED Investors 合伙人个人号，非项目官方推特。）, @satflow（2023 年起已运营的 Ordinals 借贷/交易市场，非极早期新盘，已上线成熟。）, @ethnimbus（以太坊客户端基础设施团队官号，2019 年成立，属基建/老项目。）, @QEDInvestors（风险投资机构官号，非可参与打新项目。）, @ord_net（已运营的 Ordinals 全链上市场（2026 年上线，荷兰拍等成熟功能），非极早期新盘。）, @miju_xmr（空投爱好者 KOL 号，转发推广 TapeOut 生态内容，非项目官方推特。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官方推特。）, @Ordinal_io（2023 年起运营的 Ordinals 市场/收藏平台，非极早期新盘。）, @LayerZero_Labs（LayerZero 官方号，ZRO 已发币上线，属成熟基础设施，非极早期打新机会。）, @trygamma（Gamma.io 为 2021 年成立的成熟 Bitcoin NFT 发射台/市场，非极早期项目。）, @612ceros（加密新闻/KOL 账号，非项目官方号，无打新或发射机会。）, @blakecduncan（个人开发者账号，非项目官方号，无代币或打新发射信息。）, @LoopScale（Loopscale 为成熟 DeFi 借贷协议，已有多个金库产品，非极早期打新。）, @HalseyHuth（个人账号，非项目官方号，主要讨论 AI/支付动态，无打新发射信息。）, @PayBox（PayBox 为已上线多端的 AI Agent 钱包产品，属基础设施，无代币 mint/预售，非极早期打新。）, @kleffew94（个人账号，x402 联合作者，非项目官方号，无打新发射信息。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官方号，无新打新发射信息。）, @arilitan（个人账号，前 LayerZero COO，非项目官方号，无打新发射信息。）, @extendedapp（已发币 XTEN，并进入领取签署与回购销毁阶段，属成熟在运项目，非极早期可参与打新。）, @omniriskio（仅有链上风控与巨鲸行为科普长文，官号未发布 mint、预售或 early access 预告，属数据工具类。）, @lifofifo（ord.net 团队个人号，推文为已上线功能宣传，无新开盘、mint 或极早期参与入口。）, @CreatorBitcoin（Ordinal.io 创始人个人号，仅推广 DM 邀请制 app，无公开 mint/预售，且项目自 2023 年已存在。）
- 404/失效 (3): @https, @marygooneratne, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3619)：ufNext=1212, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
