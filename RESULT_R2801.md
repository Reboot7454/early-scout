# RESULT R2801

- 时间：2026-12-11 10:06 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 15.323 -> 15.176 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 833 -> 883 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=3261304)

## 新收录 (1 张)

- poachain｜Proof of Agent｜@POAchain｜打新｜focus:false｜links.x=https://x.com/POAchain｜极早期官号（tw=2）发布项目定位与官网，无预挖、开放参与，符合收录门槛

## 观察 / 拒绝

- watch (3): @hapecorp（官号0推文、无任何预告内容，仅Discord线索，无法确认项目状态）, @HyperWynn（零推文零关注，无任何信息，暂列观察）, @rooqtrade（Robinhood Chain测试网隐私永续台，早期可参与但非打新卡）
- reject (30): @studwud（个人号，主推链游The Crypt，游戏类不收）, @Tomooze_（个人号，无项目预告内容，仅转推）, @longwoodlabs（老牌game-fi工作室，游戏类且非极早期打新）, @YabThem（个人KOL号，接广告推广，非项目官号）, @saurinx（个人号，SpaceX背景开发者日常，无项目打新预告）, @lvvpumpy（个人交易KOL号，讨论pump.fun代币，非项目官号）, @0xTheEye（个人交易KOL号，发meme币喊单，非项目官号）, @Dogepay_DRC20（$ÐPAY 代币与 DPAYMARKET 已于多轮迭代后上线运营，属已发币上线的成熟项目，并非极早期仍可参与的打新标的。）, @FireblocksHQ（2019 年成立的机构级托管与基础设施供应商，规模成熟且无任何代币发行或打新环节，按规则排除基础设施。）, @AFSAFETY（美国空军安全中心的官方机构账号，与加密打新完全无关，属关键词误伤。）, @RogueInfra（Zcash 自建节点矿池服务商，靠手续费优惠码拉算力，属于挖矿基础设施服务而非可参与的极早期打新或代币首发。）, @NoosProtocol（NOOS 主网已运行、代币已按 epoch 排放并多次调整参数，ACN 首轮招募也已结束，属于已发币上线项目而非极早期。）, @medialane_io（Starknet 上已运营的 NFT 市场与创作者发射台，藏品已在交易，官网铸造长期开放，不属极早期新标的。）, @baltexio（多链隐私兑换聚合器，已接入多个前端并稳定运营，属成熟工具类产品，无代币首发或可参与铸造。）, @wheretogow（个人交易者账号，内容为持仓复盘与 Elysium 生态串，既非项目官方号也没有任何官方部署或测试网公告。）, @TheSuitedApes（NFT 已铸造完成并进入持有分红、游戏联动与 litepaper 2.0 阶段，属二级生态运营期项目，不符合极早期仍可参与。）, @xmaquina（已有 DAO 金库与治理、5.7 万粉丝的成熟 RWA 项目，RCM 为面向合格投资者的证券化结构，仅限特定司法辖区，不构成面向公众的打新参与机会。）, @artificiallyinu（$AI代币已上线交易，NVDA叙事meme，非极早期打新）, @0xBozwang（个人builder账号，无项目打新或预告）, @anakintrading94（个人交易员账号，无项目与打新）, @SKY_UPz（游戏内容创作者，与加密打新无关）, @Clovely_X（TapeOut社区KOL个人号，非官方项目）, @RynoMining（比特币挖矿基础设施/软件公测，非代币打新）, @stabledash（加密访谈播客/媒体号，非项目）, @cryptolution101（YouTuber/链上调查媒体，非项目）, @GldstnOnChain（已上线多支基金的链上投资机构，非极早期）, @biu_X（个人KOL用返佣链接推广已上线链游，非项目官号，不符合两条收录门槛）, @DX_VAI_（KOL个人号推广TapeOut的$BEM内容，非项目官方推特，不符合收录门槛）, @RamsesExchange（2022年老DEX，已在Elysium主网上线并有收入，非极早期新盘）, @EMPEROR158519（个人分析/社区号宣传TapeOut，非项目官号，不符合两条门槛）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2802)：ufNext=883, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
