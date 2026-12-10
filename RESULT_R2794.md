# RESULT R2794

- 时间：2026-12-11 06:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 16.338 -> 16.191 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 483 -> 533 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=3305614)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @hapecorp（官号零推文，仅有 Discord alpha-1 与站点入口，未见官号预告，列观察不建卡。）, @xmaquina（官号宣布 RCM Protocol 本周上线（机器人私募资产上链），但仅限合格投资者且 XMAQUINA 已发币，非极早期打新，先观察。）
- reject (32): @studwud（官号在推链游 The Crypt，但游戏类按规则不收，且无代币/铸造预告。）, @Tomooze_（个人号无原创推文，未见项目名、官网或可参与预告，不收录。）, @longwoodlabs（Game-Fi 工作室官号，近期无原创预告，游戏类不收。）, @YabThem（个人选举/推广账号，非项目官号，无打新线索。）, @wyattlonergan（VanEck Ventures 投资人个人号，非项目官号，无参与入口。）, @alexmatthews95（VC 投资人个人号，非项目官号，无打新预告。）, @llamaintern（个人 DeFi 评论号，讨论已上线 Yield Basis，非新项目官号。）, @coingecko_api（CoinGecko API 官方更新号，属基础设施/成熟产品，非极早期打新。）, @PoShenLoh（数学教育者个人号，与加密打新无关。）, @PinetSwap（$PINE 已发币上线并开启质押，属已上线项目，并非极早期打新机会。）, @LayerZero_Labs（LayerZero 是成熟跨链基础设施，ZRO 早已发币，不属于极早期项目。）, @wearejpegfrens（JPEG Frens 的 NFT 已上线并在 OpenSea 有二级交易，拍卖和销毁属于存量市场活动。）, @FireblocksHQ（Fireblocks 是成熟托管与基础设施公司，不属打新，也非极早期项目。）, @HollowedNFT（Hollowed 已售罄并在 OpenSea 二级交易，一级铸造窗口已关闭。）, @AFSAFETY（美国空军安全中心官方账号，与加密、打新完全无关。）, @caleb_banister（LayerZero 联创的个人账号，非项目官方号。）, @Quotrons404（Quotrons 的 ERC-404 已上线并有 OpenSea 二级成交，活动已跑，非极早期。）, @arilitan（Ari Litan 为前 LayerZero COO 的个人账号，非项目官方号。）, @amiasmg（Amias Gerety 为 QED Investors 合伙人的个人账号，非项目官方号。）, @QEDInvestors（老牌 fintech 风投机构官号，只发行业报告与直播，非项目官号也无任何打新动作。）, @Bakxys（LayerZero Labs CBO 个人号，ATLAS 已正式上线并运行，非极早期可参与标的。）, @blakecduncan（Alchemy 工程师个人号，讨论后量子签名与监管进展，无项目发行或参与入口。）, @EtchytheAlpaca（Etchy 发射台吉祥物号，其 rune/代币已于 10 月发币上线，属已开盘项目。）, @LoopScale（Solana 借贷协议已上线运营多时，正在做 vault 扩展与攻击复盘，非极早期。）, @HalseyHuth（Moonpay/PayBox 团队成员个人号，发 AI agent 观察与产品动态，非项目官号。）, @PayBox（AI Agent 钱包已全端上线、45k 关注的成熟基础设施产品，无新 mint 或早期参与窗口。）, @flarememecoins（Flare 生态 meme 数据核查/媒体号，只做链上数据解读，非项目方无发行。）, @omniriskio（AI 风险情报内容号，推文全是行情警句式文案，无产品或发行可参与。）, @artificiallyinu（$AI 已在 Robinhood Chain 发币上线约 5 个月、1.6 万粉，属于老 meme 已发行，不是极早期打新。）, @ryanzarick（LayerZero 联创兼 CTO 的个人号，只做技术预告和个人观点，个人号不收。）, @ramsesexchange（2022 年即上线的成熟 DEX、$RAM 已流通多年，Elysium 只是新增部署，属于老项目不收。）, @perpsiumspace（$PERPSIUM 已带 CA 发币上线，且属 Elysium 上 perp 交易平台类（同类硬排除），非打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2795)：ufNext=533, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
