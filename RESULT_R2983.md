# RESULT R2983

- 时间：2026-12-15 06:26 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 3 + 候选复核 52）
- GetXAPI: balance_total 22.511 -> 22.334 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 582 -> 632 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=53 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=373, bytes=2823608)

## 新收录 (1 张)

- neutronium-xyz｜Neutronium｜@neutronium_xyz｜打新｜focus:false｜links.x=https://x.com/neutronium_xyz｜2026-11-23 新号、仅13推、fwing=8，官号自发视频/图片预告且暗示 NFT，有独立官网，仍处极早期可参与，按极早期官号预告收录。

## 观察 / 拒绝

- watch (2): @useodall（新号（12-14 建号）零推文、零官网内容公告，只有简介与智能号关注线索，官号自己尚未开口，暂列观察不建卡。）, @epayelysium（官方号仍活跃且属 Elysium 生态早期项目，但 $EPAY 已于 12-15 在 Oxley 开盘（约10K FDV），打新窗口已过，列观察跟踪。）
- reject (23): @kokos_p0v（个人生活号（植物、穿搭、情感闲聊），无任何项目、代币或预告内容，非打新候选。）, @realfi_co（已成规模的稳定币收益产品（sUSDrf 市值约 $3.2M、EVM 版已上线、已有 Euler vault），属已上线老项目，非极早期仍可参与。）, @tsha444（个人号（Theta Software 联合创始人），仅 1 条原创推文且与发币/打新无关。）, @shiv_arcanist（个人创始人号，内容为 AI 模型闲聊与 Arcanist（AI 代码信任层）宣传，无代币发行或早期参与入口。）, @richxphan（个人创始人号（takeover），内容为 AI 视频与创业方法论，无任何代币、mint 或参与入口。）, @SchoenfeldTeddy（个人号（The Sentience Company 幕僚长），宣传 AI 数字分身产品，属已上线 AI 产品而非加密打新。）, @0xcoconutt（个人号（RelayProtocol 商务），推文为生活随想，无项目公告与参与入口。）, @Topj33t（ThePitApp 创始人个人号，产品已上线（限价单/跟单运行 2 个月），仅预告产品功能榜单，无代币发行或早期参与。）, @Gkas23（个人号（MoonPay 产品负责人），推文多为转推，无项目发射或参与入口。）, @itl_brazil（InterLink 巴西地区社区号，$ITL/$ITLG 已分发、快照与 KYC 已结束，属已发币老项目，非极早期。）, @bitflow（Stacks 上 #1 BTC DEX，已上线交易/限价单与深流动性池，属成熟老项目。）, @crypto_ninjas（加密新闻媒体号，仅报道 CAS20、量子安全等资讯，非项目官号，按铁律媒体/科普号不收。）, @CoinIntelOrg（Kaspa 行情/观点类 KOL 号，无项目本体与可参与额度，属媒体/个人号范围。）, @GraniteBTC（已运营多年的 BTC 抵押借贷协议，积分计划 8 月已上线，非极早期新发行。）, @NoosProtocol（$NOOS 已上线并持续主网排放、DEX 池与销毁数据，属已发币项目，虽在推新模块但不属极早期。）, @VelarBTC（老项目且 PerpDEX 已遭攻击、资金池被抽走，代币 $VELAR 已在回购，非早期项目。）, @one_bns（BNS 身份命名体系已在 Stacks 运行多年，产品与市场成熟，不属极早期新发行。）, @ArkadikoFinance（2021 年起运行的 Stacks 稳定币 USDA 协议，已流通运营，非极早期项目。）, @Borsa_HL（Hyperliquid 前端交易终端已成熟运营（brsPoints 第22周、API/TWAP 已上线），非极早期打新，也无代币或预售预告。）, @stx（旧号已改名为 Tenero 并迁走，仅公告旧域名即将关停，推文多为转推，无任何新项目预告。）, @rober（0 推文、无简介、0 关注者，无任何项目信息或官网，无法判断。）, @robertjfclarke（创始人个人号（Satflow/Qbit），内容为 Ledger Taproot 安全预警与生活吐槽，非项目官号亦无打新预告。）, @unlostmoney（已上线运营的资金找回服务（zkSync Lite、Kaspa 托管找回等），属已落地基础设施，无代币或发射预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2984)：ufNext=632, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
