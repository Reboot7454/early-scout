# RESULT R3710

- 时间：2026-12-30 15:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.306 -> 109.302 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2645 -> 2695 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=453, bytes=3068968)

## 新收录 (2 张)

- thekroovs｜KROOVS｜@thekroovs｜打新｜focus:false｜links.x=https://x.com/thekroovs｜项目官方账号极早期（关注 423、推文 13 条），明确为 2,222 个免费 mint，Robinhood Chain 上的复古手绘 PFP，Guest List / GTD 名额已开放，仍可参与，符合两条收录门槛。
- elyon-chain｜Elyon Chain｜@Elyon_Chain｜打新｜focus:false｜links.x=https://x.com/Elyon_Chain｜项目官号，$ELN 空投任务仍在开放、代币未上线（推迟至 2027），极早期且仍可参与。

## 观察 / 拒绝

- watch (7): @ainn_tv（12-30 才建号、24/7 AI 新闻台概念极早期，但官号已公布 $AINN 的 CA，并在 pump.fun 开盘直播，属已发币上线，暂不建卡，列入观察后续。）, @Quinnie_AI（AI Agent 自主运营的量子安全评级号，但 bio 已挂 pump.fun 代币 CA 并已在链上交易，属已发币内容号，无参与机制，列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方号当前 TGE 前，处于 closed beta、可申请以及 Season 1 空投进行中，仍可参与，符合极早期官方账号门槛。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方账号极早期（关注 67、推文 96 条），PAWUP 是 DogeOS 上的可编程发射台，测试网已全面开放、可用 $DOGE 创建和交易代币，仍可参与且未正式发行。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上募资发射台官号，公测开放且称主网临近，极早期仍可参与。）, @FX100Perp（永续合约产品测试网已运行 20 周但无代币/发行明确线索，暂列观察，每轮重判。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期 Uniswap v4 发射台官号，平台可参与且自有代币刚上线。）
- reject (25): @ibuprod（个人号（lolomaps 创始人），发的是生活、派对与感悟内容，不属项目打新官号。）, @zyang001（中文个人号，转发羊毛活动并晒白名单，属个人羊毛/搬运号，不建卡。）, @shelleymaeph（个人 KOL/研究号，内容为各类黑客松与漏洞赏金的信息整理，非项目官号。）, @SpringFallGame（独立游戏《Springfall》的开发日志号，属游戏类，按规则不收。）, @bombawayio（游戏项目且 $BWAY 已于 12-29 11:00 UTC 在 Solana pump.fun 上线，游戏也已开放，属已发币上线的游戏，不收。）, @HeorotGroup（传统工业并购控股公司（收购欧洲隐形冠军），与加密或代币无关，不收。）, @CreteLabsAI（YC W27 机器人公司（Mason 自主施工部署），属非加密基础设施，无代币或空投。）, @vitruvialabs（健康领域 AI 世界模型初创（旧金山），零推文、无任何加密资产或活动，不收。）, @Karlsen_Labs（Karlsen 的 $KLS 已发币并上线多年，有 GPU PoW 主网、节点更新和 Karlsen AI 产品，属于老项目维护，并非极早期可参与打新。）, @Treggs6（这是个人账号，内容偏向 KOL 观点和 Seedplex_io 项目推广，不是项目官方号，不符合新收录条件。）, @amiasmg（这是 QED Investors 合伙人的个人账号，内容为 fintech/VC 观点，非项目官方号。）, @OnChainGm（该平台已运行一年，有 2.8 万关注者，提供多链水龙头、跨链和任务徽章，聚合 DogeOS、Orbinum、QMS 的测试网水龙头，属于成熟工具平台，不是极早期项目。）, @mdadnankabir575（这是个人挖矿推广账号，带有返佣链接，推广 Sible Network 和 Zenora，不属于项目官方推特。）, @clanker_world（clanker.world 是 2024 年上线、有 3.7 万关注者和 5.8 万条推文的成熟代币发射台，并非极早期项目。）, @QEDInvestors（这是 fintech 风投机构的官方账号，发布行业报告与合伙人文章，非打新/挖矿项目。）, @ssheyii（个人 KOL/营销号，非项目官方推特。）, @Bakxys（LayerZero CBO 个人号，非项目官方推特。）, @LayerZero_Labs（LayerZero 为已发币上线老基础设施项目，非打新。）, @blakecduncan（Alchemy 工程师个人号，非项目官方推特。）, @0xOBSlDlAN（个人行情/新闻资讯号，非项目官方推特。）, @LoopScale（Solana 上已运营的借贷协议，非极早期打新。）, @HalseyHuth（PayBox 创始人个人号，内容为 x402/MCP/AI 行业点评，无任何项目官方预告或可参与入口，按个人号不收。）, @PayBox（AI Agent 钱包/支付基础设施，产品已在 iOS/Android/桌面端上线，属已上线基础设施而非极早期可参与打新，按规则不收。）, @kleffew94（x402 合著者、前 Coinbase/Replit 员工的个人号，仅有 Agent 界面观点与表情贴，非项目官号亦无发行预告。）, @caleb_banister（LayerZero Labs 联合创始人个人号，推文为零散短句与旧帖，非项目官号、无任何发行或早期参与入口。）
- 404/失效 (2): @berkemudi, @marygooneratne
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3711)：ufNext=2695, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
