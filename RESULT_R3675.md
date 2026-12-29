# RESULT R3675

- 时间：2026-12-29 21:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.872 -> 109.865 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 895 -> 945 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=459, bytes=3069564)

## 新收录 (1 张)

- kvorax404｜KVORAX｜@kvorax404｜打新｜focus:false｜links.x=https://x.com/kvorax404｜Robinhood Chain极早期NFT收藏，官号自发布Early Receiver Batch 02预告并手动验证，仍处早期

## 观察 / 拒绝

- watch (4): @OnzoreAI（AI R&D官号但0推文，无预告或参与入口，仅可观察）, @rdotfun（Pumpfun生态launchpad极早期但官号0推文，无官号预告，暂列观察）, @iamselfagent（Kosmo Protocol 的 AI agent 号，非项目主官号，无自身 mint 预告）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发射台，官号自述 testnet 已开放、可创建交易代币，仍可参与）
- reject (29): @DistributedMarz（个人技术/生活分享号，无项目官方预告或可参与打新线索）, @Kihicate（仅转推无原创，简介为个人向，无项目定位与打新预告）, @0xKruzz（个人UGC创作者/KOL，内容为AI工具分享，非项目官方打新号）, @Index_inds（RWA房地产指数基础设施，首款产品USHP已上线，非极早期打新）, @0zerocall（个人艺术家/创意总监，非独立项目官号，无打新预告）, @OmegaXReview（个人KOL闲聊号，无项目官方定位与打新预告）, @MOSS_Create（AI视频创作工具官号，coming soon为新模型功能，非加密打新项目）, @0xDaaa（KOL 打新博主，非项目官号，无自身项目或发射台）, @agamafinance（RWA 收益基础设施，已上线产品，非极早期打新）, @HODLonAnubis（已发币 $HODL 的 meme 项目，非极早期）, @OnChainGm（多链水龙头/桥接工具台，非打新发射台）, @Mojito_cx（链上交易员 KOL，非项目官号）, @nexushield（Monad 上支付/凭证基础设施，已上线产品，非打新）, @AstraCoreGlobal（多链钱包/DEX 产品，非极早期打新发射台）, @Treggs6（个人 KOL/研究员，非项目官号）, @0xbai（打新撸毛 KOL，非项目官号）, @Anubis_Labs（AnubisChain 生态孵化器/资本引擎，属基础设施且已运营，非极早期打新）, @bittensor（Bittensor 为已上线成熟 AI 网络，非极早期打新）, @GemtoolsX（$Gemtools 代币已在 Xeris launchpad 上线并公布 CA，已发币非极早期）, @Reboottttttt（个人 KOL 号，非项目官号）, @Rocket_Swap_（RocketSwap 为已上线 DEX 基础设施，非极早期打新）, @ForesealFi（$FSEAL 已于 12-28 上线并公布 CA，已发币非极早期）, @luciaprotocol（Lucia 已运营营销基础设施并有 TGE 计划与空投，非极早期打新）, @Livermore_vault（$BAST 拍卖挖矿已上线并开拍，已发币非极早期）, @dogdamassa（$DOG 为已上线成熟 meme 代币，非极早期打新）, @ianai_lab（$DOG 已于比特币 Runes 上线且 mint 早已关闭，该账号只是中文数据解读与安全科普类 KOL，并非可参与的极早期项目。）, @TangoTango（个人号，43 万推文、近期全为转推，$DOG/$LOBO 喊单，无项目方身份与任何可参与发行。）, @Jova_Beta（个人号反复刷 solana:dog1viw… 合约地址喊单，属已上线代币推广，非极早期新项目。）, @BMCryptoSwe（Runes/Ordinals 数据新闻号，只统计 $DOG 持有人与交易数，非项目方也未发布任何发行预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3676)：ufNext=945, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
