# RESULT R2996

- 时间：2026-12-15 12:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 19.139 -> 18.957 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1232 -> 1282 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=377, bytes=2817310)

## 新收录 (1 张)

- pearlcomputer｜pearl.｜@_pearlcomputer｜打新｜focus:false｜links.x=https://x.com/_pearlcomputer｜Solana 上 AI 推理市场官号，极早期且已发 points 预告，仍可参与

## 观察 / 拒绝

- watch (3): @twenight_28（Solana 流动性质押产品官号，但代币已发且无新 mint 预告）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号发布比特币 RGB 原生发射台 Tolly RGB，v1.3 已在 Bitcoin signet 上线，可用 faucet 参与测试，属于仍可参与的极早期打新台。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 官方 GIWA 链官号，主网未上线、测试网进行中，属极早期且仍可参与。）
- reject (30): @divikkk1（个人开发者号，已发 pumpfun 币并进入投票玩法，非极早期新项目）, @WartimeErc20（代币已上线并有 V4 池流动性，属已发币老项目）, @robertjfclarke（个人号，讨论 Ledger 安全事件，非项目官号）, @Oliver6768（AI 公司 CEO 个人号，非加密打新项目）, @0xhimark（个人号，发布 milady 图片与旧 launchpad 调侃，非项目官号）, @realfi_co（稳定币项目已上线并有 APY 数据，属已发币老项目）, @velvetcomputer（代币 $VVET 已上线 Robinhood Chain 并已销毁，属已发币项目）, @nado3capital（个人交易分析号，非项目官号）, @LayerZero_Labs（LayerZero 已发币上线多年的老项目；该号仅 2 条推文且都在讲回购 ZRO，不属于极早期可参与打新。）, @bitflow（Stacks 上的成熟 DEX（2022 年创建，7500+ 推文），产品已上线运行，不是极早期打新。）, @crypto_ninjas（加密新闻与研究媒体号，只做快讯解读（含 CAS20 报道），按规则媒体与 KOL 号不收。）, @pantheonvaults（Creator Index Vaults 产品已上线运营（90+ 个金库、已有代币空投和 APR），属于已上线成熟项目，不属于极早期可参与打新。）, @caleb_banister（LayerZero 联合创始人的个人号，按规则个人账号不收。）, @GraniteBTC（2023 年即上线的比特币借贷协议，Points 计划早已运行，属于老项目，本轮无新发行窗口。）, @arilitan（前 LayerZero COO 的个人号，几乎全是转推，按规则个人账号不收。）, @PinkBrains_io（DeFi 创作者和研报工作室（DefiIgnas 等），属媒体与 KOL 型账号，按规则不收。）, @amiasmg（QED Investors 合伙人的个人号，个人账号和投资机构均不收。）, @QEDInvestors（老牌全球风投机构（2016年起），内容为金融科技投资观点与报告，非打新项目。）, @VelarBTC（2023年已上线并已发币的比特币DeFi项目，且出现PerpDEX被攻击事件，属老项目非极早期。）, @Bakxys（LayerZero Labs CBO 的个人账号，非项目官号，无新项目招募或发行预告。）, @one_bns（Stacks 上 BNS 域名项目，2023年起运营且产品与代币早已上线，非极早期、无参与窗口。）, @blakecduncan（Alchemy 工程师个人号，讨论后量子签名、监管等话题，非项目官号亦无发行预告。）, @ArkadikoFinance（2021年上线的 Stacks 稳定币协议，已发币且主网运营多年，属老项目。）, @LoopScale（2021年成立的链上订单簿信贷协议，主网长期运营并多次遭攻击暂停，非极早期新标的。）, @HalseyHuth（PayBox 创始人个人号，内容为 AI agent 技术动态与个人观点，非项目官号无发行预告。）, @PayBox（2024年成立、已在 iOS/Android/桌面/网页上线的成熟支付产品，非极早期也未开启任何参与窗口。）, @omniriskio（AI 加密风险情报账号，推文为泛泛交易格言，官号未发布任何 mint/上线或白名单预告，无可参与窗口。）, @ryanzarick（LayerZero 联合创始人个人号，非项目官号，且 ATLAS/Zero 已上线。）, @stx（STXTools 已更名 Tenero 的老项目工具号，非极早期打新项目。）, @OrdDropz（账号为已运营较久的 Ordinals 发射台/市场，非极早期新项目；新 drop 可另行观察。）
- 404/失效 (2): @1, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2997)：ufNext=1282, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
