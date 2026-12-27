# RESULT R3576

- 时间：2026-12-27 18:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.794 -> 112.787 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2179 -> 2229 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=398, bytes=2974901)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，testnet已开放可参与，官号活跃预告）
- reject (33): @Prius633372（个人 NFT KOL/CM，非项目官号，无自营打新或预售。）, @Topic_0x（个人 NFT Builder/CM，非项目官号，无自营项目预告。）, @LQDmanzana（LQDM 平台代币已上线，非极早期未开盘项目。）, @mcquonalds（$MCQ 已上线约100天，非极早期，无新 mint/预售。）, @Im0x24（个人 NFT Alpha/抽奖号，非项目官号。）, @therealturch（个人支付业务高管号，非打新项目官号。）, @Money_1Dollar（$1 为已上线 Solana Meme，非极早期。）, @KarstenPalmer（个人 AI 工具开发者，非加密打新项目官号。）, @FardeemM（个人创业者/AI 内容号，非打新项目官号。）, @ArcanusNetwork（隐私基础设施项目，暂无代币/ mint/预售等打新入口。）, @paskywallet（已发币($Pasky)且为成熟钱包产品，非极早期打新）, @amiasmg（QED投资人个人号，非项目官号）, @voutwallet（RGB钱包已上线运营，非极早期打新）, @unseendotmoney（已发币并上线交易，非极早期）, @QEDInvestors（老牌VC机构号，非打新项目）, @EaglyFi（Hyperliquid自营交易平台已上线运营，非打新）, @Bakxys（LayerZero CBO个人号，非项目官号）, @epayelysium（$EPAY已发币上线Uniswap，非极早期）, @LayerZero_Labs（LayerZero官方机构号，非极早期打新）, @blakecduncan（Alchemy 工程师个人号，非项目官方账号，无打新动作）, @LoopScale（成熟链上借贷协议，已有主网产品，非极早期）, @HalseyHuth（个人号，PayBox/Moonpay 相关建设者，非项目官号）, @PayBox（AI agent 钱包产品已上线多端，45K 粉丝，非极早期）, @kleffew94（个人号，x402 白皮书作者，无项目打新信息）, @caleb_banister（LayerZero 联创个人号，无打新内容）, @arilitan（前 LayerZero COO 个人号，无打新内容）, @extendedapp（perp DEX 且已发币 XTEN，34K 粉丝，非极早期）, @omniriskio（AI 风险情报工具，无 mint/预售动作，非打新项目）, @Quicknode（成熟区块链开发平台，47K 粉丝，非极早期打新）, @zellic_io（该账号是安全审计与研究公司，推文全部为审计研究、漏洞 CVE 与演讲内容，既没有代币首次发行，也没有 mint 或早期参与机会，因此不符合打新雷达的收录条件。）, @osec_io（该账号是 OtterSec 安全审计公司，推文为漏洞赏金、CTF 与审计合作内容，没有代币发行或可参与的早期机会，因此拒收。）, @MixBytes（该账号是审计机构 MixBytes，推文为审计报告与安全扫描服务推广，没有代币发行或早期参与机会，因此拒收。）, @elliptic（该账号是 Elliptic 合规与链上分析公司，推文为监管解读与合规业务宣传，既没有代币发行，也没有早期参与入口，因此拒收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3577)：ufNext=2229, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
