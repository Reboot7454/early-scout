# RESULT R3078

- 时间：2026-12-17 06:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 145.532 -> 145.363 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2215 -> 2265 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=105 nonNft=100 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2889601)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @tradetheflow_（创始人个人号称 Caracal Fi 的 Solana DEX 模型「nearly ready」，非项目官号，暂列观察待官号确认。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，仅26条推文、fwing 15，有独立官网与预告视频，测试网社区已开放可参与。）
- reject (32): @mmmeijiii（个人博客型账号，只记录参会与回忆，无任何项目方打新/预售预告。）, @willll（创意技术工作室个人号，内容为艺术/网站作品，与加密打新无关。）, @swissjack888（纯转推的个人账号，零条原创，无任何项目方预告或可参与入口。）, @KambingBasih（个人 Meteora DLMM LP 交易日志号，非项目官号，无任何新项目发行预告。）, @samuel_vvvv（创始人个人号，项目为链上交易终端（基础设施），且近三个月无新动态。）, @RayLiuApeHK（NFT 收藏 KOL 个人号，内容为第三方空投推荐链接与领币，无自有项目预告。）, @Ape1926（BAYC 持有人个人号，主推自有酒类品牌与 NFT 讨论，无加密打新预告。）, @stefan_contiero（生成艺术家的 ArtBlocks 作品已开 mint 并于 9 月结束，非极早期可参与打新。）, @JanRobertLeegte（互联网艺术老牌艺术家个人号，内容为艺术史与既有 NFT 合集，无新发行预告。）, @ks（个人生活类账号，无任何项目或打新信息，属个人号不收。）, @SpiderPool_com（2014年成立的多币种矿池，属基础设施老项目，已上市公司并购，非极早期打新。）, @crypto_ninjas（纯加密新闻媒体号，内容为行情资讯解读，按规则不收。）, @extendedapp（XTEN 已发行上线并有回购、质押与验证者计划，属成熟已上线项目。）, @pacifica_fi（已在 Arbitrum 主网上线运行，产品与积分活动成熟，非极早期。）, @OndoPerps（Ondo 旗下永续产品已上线并有交易量与赛季奖励，属成熟已上线项目。）, @dYdX（老牌公链衍生品项目，v4 已运行并进入 v9.9/Arcus 阶段，不属极早期。）, @edgeX_exchange（已上线的永续 DEX，5万粉丝并从 12/10 起连续发放空投，非极早期。）, @tradeparagon（基于 Hyperliquid 的永续市场已上线多品种并在运营（含下架结算公告），非极早期。）, @popdex_（已上线运营三个月、有交易量与奖励活动的成熟永续DEX，非极早期。）, @papertrade_xyz（已上线并开放交易、有LP与市场创建机制的成熟协议，非极早期。）, @risextrade（已上线运营、有积分与交易量数据的成熟永续平台，非极早期。）, @PhoenixTrade（Solana 上已上线运营的成熟永续交易所，非极早期。）, @plether_fi（主网已上线、费用分成已启动的成熟协议，非极早期。）, @bulktrade（已上线运营、有交易量与流动性计划的成熟交易所，非极早期。）, @DecibelTrade（已上线运营、累计$10B交易量的成熟永续交易所，非极早期。）, @Poly_Perps（已上线运营的成熟永续产品，非极早期。）, @QFEX（已上线运营、有奖励活动的成熟永续交易所，非极早期。）, @perptools（已上线运营、接入 LayerZero ATLAS 的成熟永续DEX，非极早期。）, @Canborsa_DEX（产品已上线并累计1亿美元永续交易量，还开展了创作者激励计划，属于成熟项目，不是极早期且无法以打新方式参与）, @MonacoTrading（产品已经上线并累计1亿美元交易量，还设有 Telegram 人数上限，属于成熟运营项目而非极早期首发）, @ekidenfi（Ekiden V2 已开放交易、XP 与抵押体系都在运行，属于已上线产品而非极早期可参与项目）, @Hertzflow_xyz（Arc 主网已经上线，S1 到 S3 赛季全部结束，Genesis Vault 运行中，属于成熟上线项目而非极早期）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3079)：ufNext=2265, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
