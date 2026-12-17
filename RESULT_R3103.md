# RESULT R3103

- 时间：2026-12-17 18:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 140.676 -> 140.515 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 348 -> 398 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2923260)

## 新收录 (3 张)

- xara-fun｜Xara｜@Xara_fun｜台子/Meme｜focus:false｜links.x=https://x.com/Xara_fun｜Solana 上极早期发射台官号（2026-12-06 建号、140 粉），团队自营产品已发 11 个代币且 $XARA 毕业至 Meteora，平台仍可参与，按发射台收录。
- brokpadapp｜Brokpad｜@brokpadapp｜台子/Meme｜focus:false｜links.x=https://x.com/brokpadapp｜官方推特仅2条推文、极早期的BROK生态发射台项目，官网与发射面板已可用且官方CA已经公布，因此予以收录
- butternovajol3｜ButterNova｜@ButterNovajol3｜挖矿｜focus:false｜links.x=https://x.com/ButterNovajol3｜官号自建BNVA挖矿Telegram App并预告矿机2X/3X/4X加成，BNVA尚未开放代币领取与TGE，仍可参与挖矿

## 观察 / 拒绝

- watch (1): @StaxenAI（Robinhood Chain 上极早期官号（12-14 建号、53 粉），但 $STXN 已发币上线并完成 5 轮分红，属已发币阶段，暂列观察。）
- reject (30): @tinkerapi（Thinking Machines 的正式 AI 后训练 API 产品，已公测上线，非加密打新项目、无代币或首发事件。）, @coin_analyst_（个人研究分析师账号（自建 derivevisualizer 工具、量子安全 BTC 钱包），非项目官方推特，无发行事件。）, @4rdiansyahh（个人 Web3 KOL/内容创作者，明码接付费推广，发布 LP 教学视频，非项目官方账号。）, @EvilPanda（个人交易员/撸毛账号（Meteora LP），内容为行情感想与个人仓位，非项目官号。）, @MuseByMonday（艺术家个人号（自述为 @projpharos 创始人），项目官号为 @projpharos；且内容属艺术/游戏向，个人号不收。）, @HashlessZero（个人号（自称创世区块首位铸造者、多个 DAO 的 CM），以转推和日常内容为主，非项目官方推特。）, @olayiwolabuilds（软件工程师个人账号，内容为日常吐槽与技术随想，非项目官方推特。）, @rumptycloud（主权云基础设施项目（CLI、MCP、合规备案），属基础设施类且无任何代币/首发/mint 预告，不收。）, @perptools（DEXTools官方永续平台，已上线并运行Season 2，不是极早期打新项目）, @DeARK_BSC（$DAC代币已发币并可交易，粉丝量已达到数千，发射台仍在测试，属于已上线项目）, @crypto_ninjas（加密新闻媒体网站官号，仅发布资讯快讯，不是可参与的项目）, @wolfswapdotapp（Cronos与Ink的成熟DEX聚合器，已有6万多条推文并持续发放竞赛奖励，不属于新项目）, @extendedapp（XTEN代币已发行并有回购销毁计划，平台已迁移运营并长期存在，属于已上线老项目）, @pacifica_fi（Pacifica已在Arbitrum正式上线并举办圣诞日历抽奖，属于成熟运营期项目）, @OndoPerps（Ondo旗下已上线的美股永续平台，已进入Season 2奖励分发，不是极早期项目）, @dYdX（dYdX为老牌成熟衍生品协议官号，内容只是治理与迁移公告，不符合极早期标准）, @edgeX_exchange（已上线成熟永续合约交易所，代币已发放，非极早期也不存在可参与的早期额度。）, @tradeparagon（Hyperliquid 上的成熟永续市场发行方，已上线多组产品，无早期参与窗口。）, @popdex_（已运营三个月的永续DEX，交易量与奖励规模庞大，非极早期项目。）, @risextrade（已上线多时并完成21周积分发放的成熟交易所，非极早期。）, @PhoenixTrade（Solana 上成熟永续交易所，日活与产品线完整，非极早期可参与。）, @bulktrade（已上线运行的永续交易所，非极早期，无早期参与机会。）, @DecibelTrade（Aptos 上已达百亿美元交易量的成熟全链上交易所，非极早期。）, @Poly_Perps（背靠 Polymarket 的已上线永续产品，成熟品牌，非极早期。）, @QFEX（已成熟运营的股票/商品永续交易所，非极早期项目。）, @Canborsa_DEX（已达1亿美元交易量的成熟 AllFi 永续DEX，非极早期项目。）, @MonacoTrading（已上线运行的 frontier markets 交易平台，自报 $1 亿交易量，属成熟产品而非极早期打新，无 mint/预售可参与。）, @ekidenfi（Canton 上的机构级 perps 已上线 V2 可交易，属成熟产品，手机端 coming soon 不构成极早期打新机会。）, @Hertzflow_xyz（主网已上线、测试网逐步关停（21.9万用户/$4.6B 量），属已上线产品而非极早期打新，Genesis Vault 为存量绑定活动。）, @MeMeMan_okx（个人 KOL/OKX 达人账号，非项目官号，内容为 XLayer、TapeOut 与 Ignix 的评论，不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3104)：ufNext=398, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
