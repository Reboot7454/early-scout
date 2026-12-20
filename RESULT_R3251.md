# RESULT R3251

- 时间：2026-12-20 20:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 101（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 2、Mentions 0 + 候选复核 66）
- GetXAPI: balance_total 125.271 -> 125.148 | spendUsdEst≈0.0990
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1514 -> 1564 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=26 nonNft=24 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2937364)

## 新收录 (2 张)

- inkatfun｜inkat ($INKAT)｜@inkatfun｜台子/Meme｜focus:false｜links.x=https://x.com/inkatfun｜Ink 链上 12-19 新建的极早期 meme 官号（tw 42、fwing 20），官号自带 CA 与 hookit.fun 交易页，仍可参与，并被 Discord #alpha-1 捕获。
- laserbeamxyz｜Laserbeam｜@laserbeamxyz｜台子/Meme｜focus:false｜links.x=https://x.com/laserbeamxyz｜官号明确waitlist开放、与LayerZero Atlas合作、首波onboarding预告，极早期可参与。

## 观察 / 拒绝

- watch (2): @caracal_fi（Solana 流动性层项目，官号仅 2 条原创，称 private beta 且「very soon」，无具体 mint/预售动作，暂列观察）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 由项目自己运营的官方推特，发布数只有 9 条、粉丝数只有 21，属于极早期；Starknet 上的无许可 ERC-721 NFT 发射台已上线主网，付费 STRK mint 仍可参与，因此符合新收录门槛的两条要求。）
- reject (29): @MSKxWeb3（个人 KOL/合作经理号，内容为抽奖与大量转推，非项目官方推特。）, @Kennetoshi（NFT 艺术家/音乐人个人号，内容为自家作品抽奖与创作，非可参与的新项目。）, @Raiyweb3（个人 alpha 分享/内容创作者号，内容为行情评论与帮他人项目抽奖，非项目官号。）, @TheLastVvder（NFT 收藏者个人号，内容为 GM、行情吐槽与替他人项目转发抽奖，无自有项目。）, @ZaraBennettNFT（NFT 推广/抽奖个人号，长期替他人账号做 giveaway，非项目官号。）, @Uthymann（个人生活向账号，正宣布迁移到新账号，无任何项目或打新标的。）, @noetic_empath（MEKU 创始人个人号，$MEKUSI 已在 pump 上线约三周，属已发币且偏 AI 研究，非可参与的新打新。）, @MEKU_SI（官号但 $MEKUSI 已在 pump 上线约三周，内容为 AI 研究/硬件与界面论文式更新，属已发币且偏基础设施，非极早期打新。）, @jlcjak（个人硬件工程师号，展示用 AI 做开源硬件（声学相机等），非项目官号、非打新。）, @instarbuilds（AI机器人自建身体项目，非打新/发射台，属基础设施类，不收。）, @Albertardira_（个人号，内容为GIWA测试网任务与KOL式点评，非项目官号。）, @Forma_Robotics（机器人RaaS项目，非打新/发射台，且近期更新停滞。）, @ratelbot（已在Elysium上线$RATEL代币，属已发币项目，不收。）, @larionewlife（个人开发者号，内容为点评NORI等GIWA项目，非项目官号。）, @bunkronstark（Starknet社交平台项目，已发$STRK相关代币与钱包，非极早期打新。）, @0xnirel（perp.city联合创始人个人号，项目尚未上线，非项目官号。）, @0xmryan（Spout Finance个人号，项目已有beta与waitlist，非极早期官号。）, @Kvothe_Web3（个人开发者号，Rattlesnake为Solana客户端研究，非打新项目。）, @mlunghi2000（Liquid Labs 创始人个人号，内容为观点与产品推广，非项目官号且已上线）, @RenaudDUBOIS10（zknox 创始人个人号，内容为密码学讨论，非项目官号）, @Marcello_AI（multiscalar_ai 联合创始人个人号，内容为 AI 研究讨论，非项目官号）, @Transformer_gg（已上线 influencer marketplace 产品，内容为运营博客，非极早期打新）, @poolsidehq（代币化美股产品已上线开放注册，属已上线产品而非极早期打新）, @CambrianNetwork（a16z/Polychain 背书的数据基础设施项目，API 已上线，属基础设施非打新）, @AnubisLayer1（EVM L1 已于 4 月主网上线，属老项目，非极早期）, @ZeroCool_AI（AI 代码审计服务已上线运营，属基础设施/服务，非打新）, @a_g_e_n_c（Solana agent 劳动力市场已上线运行，有 30 天交易数据，属已上线产品）, @blackright0（这是日本语时政、AI 与马斯克相关内容的新闻评论账号，并非项目官方推特，也没有任何 mint 或可参与的极早期动作。）, @zh（这是开发者个人账号（2007 年注册），主要分享 BCH、NEAR、NFT 相关的 CLI 钱包与 AI 工具链接，没有项目方官号，也没有可参与的极早期项目。）
- 404/失效 (1): @GIWA
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3252)：ufNext=1564, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
