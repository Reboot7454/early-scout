# RESULT R3402

- 时间：2026-12-24 00:57 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.788 -> 115.786 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2830 -> 2880 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=83 nonNft=82 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2918509)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @rybinfx（生成艺术项目发蛋drop，但属NFT艺术收藏而非打新/发射，且无明确参与窗口）, @supplycontrol（极早期meme工具链官号，仅招聘推文，无明确mint/参与入口）, @auni_io（极早期空号，无推文无官网，无法判断项目性质）, @pilldotdev（AI agent编排工具，属基础设施非打新，极早期0推）
- reject (30): @Gyokeres_eth（KOL/空投分析个人号，非项目官号，无自身打新或发射动作）, @KazzYuzaNFT（个人交易/撸毛KOL，非项目官号）, @Bheem_Lounge（交易信号/VIP社群推广号，非打新项目）, @AntiHerdtrader（已发币上线的交易App，非极早期打新）, @InferaPad（已发$INFERA并上线产品，属已上线项目非极早期打新）, @snappai_（体育赛事模拟/博彩类产品，非打新项目）, @DAMM_Capital（量化 DeFi 借贷/RWA 机构，ARGt 已在 Arbitrum 与 Morpho 上线计入真实资产，非极早期且无任何 mint/白名单/空投预告。）, @amiasmg（QED Investors 合伙人的个人号，内容为个人观点与转推，按规则个人号不收录。）, @ZKGraph（跨链代币发射协议已在 Solana 与 Starknet 主网上线且代币已发行锁仓至 2028，属已发币上线项目，按规则不收录。）, @nadoHQ（Kraken 团队打造的 Ink 链现货/永续/资金市场交易所主网已运营并办模拟盘活动，产品成熟，非极早期打新。）, @QEDInvestors（老牌 fintech 风投机构官号，仅发布行业研报与人物文章，与打新无关。）, @Testnetly（测试网资讯聚合平台，每日转述第三方项目测试网指南，自身无 mint/代币/白名单预告，属媒体工具号。）, @tydroHQ（Kraken 支持、Aave 驱动的 Ink 链借贷市场，TVL 破 10 亿美元并已接入 Kraken Pro，属成熟上线产品。）, @KabilaApp（Hedera 生态 NFT 工具与发射台，12/24 官宣无限期关闭全部产品且此前遭攻击，已完全不可参与。）, @DenariaFinance（Arbitrum 上永续合约应用已上线，真实 USDC 入金并办 Human vs AI 交易赛，非极早期且无 mint/白名单预告。）, @Bakxys（LayerZero Labs CBO 的个人号，以转推为主，非项目官方号，按规则个人号不收录。）, @Peplord（PulseChain 老牌行情/内容KOL（PulseTickers），无官号预告的新项目或可参与 mint。）, @LayerZero_Labs（LayerZero 官方号，ZRO 已发币上线多年，twitter 仅 2 条谈增持，非极早期。）, @CrusherHODL（PulseChain 生态个人 KOL/链上分析师，20k+ 推文，无早期项目预告。）, @dr_pegger（PulseChain 宏观/策略 KOL，仅评论生态，无早期可参与发行。）, @InkNameService（.ink 域名服务已正式上线一周并开放注册，非极早期/仍可参与的首发阶段。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊/账户抽象技术讨论，无项目发行。）, @VexicanHexican（HEX/PulseChain 个人社区KOL，内容为喊单与情绪贴，无早期项目。）, @DeFiTriggs（PulseChain 个人 KOL，转推为主、无官方 mint/预售信息。）, @yourfriendSOMMI（加密 YouTuber/行情 KOL，128k 推文，仅市场观点，无项目发行。）, @LoopScale（Solana 借贷协议已上线运营多年，TVL 与产品成熟，非极早期。）, @HalseyHuth（MoonPay/PayBox 员工个人号，推文为 AI Agent 与 x402 行业讨论，无项目官号发行或 mint 预告。）, @PayBox（AI Agent 钱包/支付产品已上线运营（iOS/Android/桌面/Web），属基础设施，官号无任何代币或 mint 计划。）, @kleffew94（x402 联合作者、前 Coinbase 员工个人号，仅分享 AI 产品体验，无项目发行或 mint 线索。）, @Auto_Router（AI 模型路由工具商，正招募企业免费内测，纯 AI 基础设施无链上代币或 mint 计划。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3403)：ufNext=2880, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
