# RESULT R3086

- 时间：2026-12-17 10:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 159（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 143.985 -> 143.807 | spendUsdEst≈0.1570
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2615 -> 2665 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=94 nonNft=89 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=2885320)

## 新收录 (1 张)

- primordiaink｜Primordia｜@PrimordiaInk｜打新｜focus:false｜links.x=https://x.com/PrimordiaInk｜这是极早期的项目官方号，仅有 5 条推文，关注者数 fwing 为 9；它有独立官网和明确项目定位，即全链上「活体」模拟 NFT，Token 与 NFT 首发于 Ink；开盘时间虽为 TBA，但按新规仍照常收录。

## 观察 / 拒绝

- watch (2): @kalaminus（该官号 0 条推文，简介中仅写有「mir nicht」，也没有官网和项目定位；虽出现在 #alpha-1 中，仍无法确认它是项目方账号，因此暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期DogeOS发射台官号，多视频预告且仍可参与）
- reject (31): @mecalor0x（这是土耳其语 KOL 的个人号，推文主要是点评 halfface、civviesart 等他人项目的 mint，并非项目自己的官方推特。）, @RayLiuApeHK（这是个人收藏与 KOL 账号，推文内容主要是 ETHGas 邀请返利、空投晒单和更换头像，并非项目自己的官方推特。）, @Ape1926（这是个人 NFT 收藏账号，也是 Bored Vodka 品牌大使；推文内容为个人日常和持仓情绪，没有打新标的。）, @stefan_contiero（这是生成艺术家的个人账号，作品 Effimero 已在 Art Blocks 开盘，属于已上线项目，并非极早期仍可参与的发行。）, @JanRobertLeegte（这是荷兰 net art 艺术家的个人账号，推文内容为 1998-2013 年的历史作品和旧课程回忆，没有极早期打新事项。）, @johnzettler（这是 Kraken 产品负责人的个人账号，推文宣传的是 Kraken 已上线的 Onchain Borrow、EURC 金库等成熟产品，并非独立极早期项目。）, @ret2jazzy（这是安全研究员（zellic、cognition）的个人账号，推文内容为 CTF 和求职感慨，没有代币或打新事项。）, @KathalynDo（这是个人营销顾问账号，推文内容为初创圈吐槽和求职内容，与加密打新无关。）, @perptools（已上线运行的perp DEX，非极早期项目）, @crypto_ninjas（新闻资讯媒体号，非项目官号）, @AbsurdbunnyABSB（已发币上线且内容为行情搬运，非极早期）, @extendedapp（已发币XTEN并运营中，非极早期）, @glaze_corp（已上线运行并有多只基金代币，非极早期）, @bacty123（个人KOL号，非项目官方账号）, @pacifica_fi（已上线Arbitrum并运营，非极早期）, @OndoPerps（已上线运营且有交易量，非极早期）, @dYdX（老牌成熟协议，非极早期）, @edgeX_exchange（已上线的成熟 Perp DEX，$EDGE 空投已发放，无早期可参与机会。）, @tradeparagon（已在 Hyperliquid 上线多市场 perp 产品，属存量交易台而非极早期打新。）, @popdex_（已运行三个月、$120M 未平仓的成熟 Perp DEX，无早期参与空间。）, @risextrade（RISE 生态 Perp 平台已上线 21 周以上，积分与活动成熟，非早期项目。）, @PhoenixTrade（Solana 上已成熟运营的 perp 交易所，仅上新股票类市场，非打新标的。）, @bulktrade（已运营的交易平台，仅做行情与上币公告，无早期打新属性。）, @DecibelTrade（Aptos 上成交量已达 $10B 的成熟交易所，非极早期项目。）, @Poly_Perps（Polymarket 旗下已上线的 perp 产品，仅推送行情，不具备极早期属性。）, @QFEX（已上线的 24/7 永续交易所，仅做活动与上新，非极早期项目。）, @Canborsa_DEX（Canton 生态已成交 $100M 的成熟 DEX，属存量台子非极早期。）, @MonacoTrading（已被自报累计 1 亿美元成交、Telegram 限额 999 人的 frontier markets 永续交易平台，非极早期、无任何代币 mint/预售预告，按既有门槛不收录。）, @ekidenfi（Canton 上的机构级永续 DEX，V2 已可实盘交易，仅手机端写 coming soon，属产品功能迭代而非代币首发/打新。）, @Hertzflow_xyz（已跑完三季积分与流动性数据、正在推 Genesis Vault 和股票代币交易，属成熟台子且官号未发任何新币打新公告。）, @repponet（$REPPO 已在 Base 发币并有回购销毁与 $381K ARR 营收披露，属已发币上线项目，按门槛不收。）
- 404/失效 (2): @OnzoreAI, @reply
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3087)：ufNext=2665, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
