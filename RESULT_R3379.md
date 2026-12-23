# RESULT R3379

- 时间：2026-12-23 13:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.175 -> 116.171 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1680 -> 1730 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=368, bytes=2895177)

## 新收录 (2 张)

- hashbotsio｜HashBots｜@hashbotsio｜挖矿｜focus:false｜links.x=https://x.com/hashbotsio｜官号明确 PoW NFT 项目将上线 Base、公平发射无白名单，属极早期可参与打新。
- godark｜GoDark｜@GoDark｜打新｜focus:false｜links.x=https://x.com/GoDark｜Solana去中心化暗池官方号，waitlist/early access开放并发布Coming soon预告，极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @Blockpaws88（像素风 meme 号，无官网、无官号预告内容，仅简介，暂列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet无许可NFT发射台官方号，Genesis 3,333枚STRK付费mint已在主网上线，极早期仍可参与。）
- reject (30): @Antseed（ANTS 代币激励与 AIP-7 治理已上线运行，属已发币运营项目，无新开盘或 mint/预售可参与节点。）, @axiboinc（加拿大人形机器人硬件公司，与加密打新无关，无代币或发行线索。）, @Gray_Mackenzie（Global News 记者个人号，发布加拿大政治新闻，非项目官号。）, @Cubic_dirt（自称社区版主/raider 的个人喊单号，推文为 Solana meme 币推广，非项目官号。）, @inferencescaled（极早期但为 AI 团队管理 SaaS，官号仅发创始人故事，无代币/mint/白名单等任何加密发行预告。）, @Fort（力量训练可穿戴硬件公司，官网仅商品预购，无加密/发行要素。）, @PayneLarkin3（英国政治话题个人号，全部推文为 Reform UK 选举议题，非加密项目。）, @KrakenWalletHQ（Kraken 官方钱包成熟产品号，发版本更新与功能说明，无新开盘/mint 可参与机会。）, @Zerodartz（隐私赛道研究员/KOL 个人号（Zcash 资助），非项目官方账号，且本轮无原创推文可核。）, @fabPlane（AI PCB 设计工具/硬件科普号（Raspberry Pi、柔性板等），无代币、mint 或预售线索，非加密打新。）, @Auto_Router（AI 路由工具，非加密打新项目，无代币或发射计划。）, @Uni_Hexa（已上线运营的比特币资产 DEX，非极早期新项目。）, @ZKGraph（已发币上线（有 pump 地址与锁仓），属已上线项目。）, @TruePrintSeal（链上研究/情报平台，产品 2027 年才上线，非打新发射项目。）, @heypcbai（AI PCB 设计工具，非加密项目，无代币或发射线索。）, @Testnetly（测试网聚合导航平台，非极早期新项目，无新发射。）, @Peplord（PulseChain 生态 KOL/资讯号，非项目官号，无打新发射。）, @Rates_Exchange_（利率互换协议已公开发布并运营，非极早期新项目。）, @CrusherHODL（PulseChain生态个人分析师/YouTube博主，非项目官方号且无打新事件。）, @OndoPerps（已正式上线的永续合约产品（依托Ondo），非极早期、无打新可参与环节。）, @dr_pegger（PulseChain宏观/策略个人KOL，非项目官方号。）, @VexicanHexican（PulseChain/Hex社区KOL个人号，非项目官方号。）, @ProprXYZ（已运营的prop firm（营收$7.5M+、已发款），非极早期、无打新可参与。）, @DeFiTriggs（PulseChain个人KOL/交易者，非项目官方号。）, @yourfriendSOMMI（加密YouTube宏观KOL，非项目官方号、无打新事件。）, @zkcodex（多链钱包追踪/任务工具，成熟运营产品，非极早期、无打新可参与。）, @conduitxyz（2022 年成立的企业级 RaaS 区块链基础设施商（客户 Plume/Polygon/Ronin 等），既非极早期也无任何打新或发行预告，属基础设施排除项。）, @perptools（$TOOLS 已发币并已上线运营、正申请 CMC 收录，属已上线老项目，非极早期，按规则不收。）, @0xDeployer（bankrbot 创始人个人号（59k 关注），主要发言为行情评论与产品推广，非项目方官号且 bankr.bot 已上线，按个人号与已上线项目排除。）, @EShoreSpaceflt（航天摄影/YouTube 爱好者账号（2008 年注册），内容为 Wallops 发射场模型与火箭影像，与加密打新完全无关，GO盘 标签为误标。）
- 404/失效 (2): @giwa, @lev_sats
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3380)：ufNext=1730, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
