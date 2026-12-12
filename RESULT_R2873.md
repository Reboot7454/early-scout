# RESULT R2873

- 时间：2026-12-12 23:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 42.437 -> 42.278 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1316 -> 1366 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=62 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=435, bytes=3008885)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @galenlowkey（极早期构建者号连发 6 条预热「高杠杆链上永续」，但没项目名、官网、Mint 或参与入口，先放观察名单。）, @SuperSwap_fi（Base 上已运营的 DEX，12-12 才公布 $SUPER 奖励代币，尚无参与入口，列观察）, @sagehhub（NFT 社区推广号，代发他人 Robinhood Chain free mint 合作，自身非发行方，列观察）
- reject (22): @birkanbatuk（前篮球运动员个人号，只有体育日常，没有任何加密项目或打新线索。）, @morenatiyahh（拉各斯模特兼创意人个人生活号，只有碎碎念和照片，没有项目或铸造信息。）, @yaowenjiaozi_（KOL/社区 CM 号，发的是撸游戏、转卖 OpenSea 纪念 NFT 和 TapeOut 游戏体验，不属于项目官方打新。）, @blakeminhokim（Myosin 联创，做企业 GTM OS 这类 B2B SaaS，讨论 agentic AI 落地，不是加密打新项目。）, @Aryonchain（CMT Digital 投研人员个人号，发的是行业评论与项目点评，不是项目官号。）, @m_mark_0（AlliumLabs 产品人员个人号，几乎全是转推，没有项目首发或可参与动作。）, @pooja_eth（Rain 产品负责人个人号，讲稳定币卡与 Fern 被收购，属成熟公司业务动态，非极早期打新。）, @pat_mayr（Prelude 联创个人号，发 LP 更新和 AI/量子安全观点，没有代币发行或可参与的早期环节。）, @xparadigms（Four Pillars 联创，做研究与验证节点，点评 LayerZero Zero Chain、Proto 等他人项目，非项目官号。）, @Icebergdotcash（$ICE 已上线并持续回购分润，产品已正式运营，不属极早期可参与阶段）, @BreathOfEstova（像素 MMO 已 Public Alpha 免费开放，属游戏类且非新发行，不收）, @JustHunt__（独立开发者产品发布目录，非加密项目，无代币或 mint，不收）, @crypto_ninjas（加密新闻媒体号，只做资讯解读与快讯，非项目官号，不收）, @DeVinci__Bot（机器人喊单号，只发 Elysium/Solana 代币调用，非项目方，不收）, @playcambria（$RSGP 已于 10-29 上线交易，MMO 已在运营，属游戏类且非极早期，不收）, @NoosProtocol（NOOS 代币与 ACN 网络已上线运行并持续产出激励，非极早期，不收）, @rwaperp（产品已上线，12-11 起进入 reduce-only 退出模式，既非极早期也不可参与，不收）, @Payward（老牌加密金融控股平台，非极早期打新项目且无参与入口。）, @flarememecoins（Flare meme 数据分析/检查器账号，无自身 mint 或代币首发。）, @qivaliseu（欧元稳定币基础设施项目，已进入发行阶段且非打新/预售。）, @Anchorage（2018 年成立的机构级托管平台，成熟基础设施，不属极早期打新。）, @RWA_xyz（RWA 数据仪表盘平台，成熟基础设施，无 mint/预售参与入口。）
- 404/失效 (1): @TheVIPER0224
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2874)：ufNext=1366, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
