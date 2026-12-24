# RESULT R3430

- 时间：2026-12-24 14:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.413 -> 115.411 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1113 -> 1163 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=91 nonNft=87 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2941063)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @tydrohq（Ink 上 Aave 驱动的借贷协议，TVL 已破 10 亿美元并接入 Kraken Pro，属已上线成熟产品，无 mint/预售窗口。）, @0xZhuya（个人中文 BSC 叙事 KOL，用 pump.fun 频道喊单，非项目官方账号。）, @rocketinspirit（Ink 链 Quotrons404 生态个人分析师号，转述二级套利，无自营发行。）, @fvckingdegen（个人动画开发者号，在 Ink 链发 meme 合约地址喊单，非项目官方且无新 mint。）, @Official_Axil（RWA 金库已上线并在 Binance Wallet 开售 APT，属已上线 DeFi 产品，无 mint/TGE 或极早期窗口。）, @max_romana（AI 模拟生命/游戏视频创作者，简介明示 NO cryptos，与加密打新无关。）, @merscovsol（纯 MERS 疫情新闻搬运号，无代币、官网或任何发行/参与信息，名字带 sol 仅为占位。）, @dogcowCLARUS（已发币上线的 Solana meme 币 $CLARUS，已公布合约地址与官网，非极早期。）, @grinchpolarbear（pump.fun 已发币的 $GRINCH 叙事号，简介直接挂合约，非极早期、无新 mint。）, @nikhilgeorge（个人科技/生活随笔号，2.2 万推文，无任何项目或发行信息。）, @maestrobots（2021年成立的老牌 Telegram 交易机器人，Maestro One 多链产品已上线运营，非极早期打新项目。）, @amiasmg（QED 合伙人个人账号，非项目官号，无任何开盘或打新信息。）, @OpenUncensored（AI 无审查模型 API 服务商，产品已商用、无代币或铸造机制，属非加密服务，非打新标的。）, @unseendotmoney（$UNSEEN 已发币并在二级市场流通、含回购销毁，属已上线项目，且为隐私基础设施，按门槛不收录。）, @QEDInvestors（老牌风投机构官号，仅发布行业研究，无项目发行或参与入口。）, @refuselessai（无审查 AI 模型 API 服务商，已商用运营，无代币、空投或铸造安排，非加密打新项目。）, @pocketcoded（仅 1 条 4 月旧推的 @pocketappx 吉祥物附属账号，无预告也无参与入口，非独立项目官号。）, @Bakxys（LayerZero CBO 个人账号，内容为个人观点与已上线产品 ATLAS 宣传，非极早期项目官号。）, @silkcompute（无审查 AI API 服务商，产品已商用、无代币或打新安排，非加密打新项目。）, @Tokenized99（Pi Network 社群 KOL 推广号，发多款手机挖矿 App 邀请码，非项目官方推特。）, @LayerZero_Labs（LayerZero 官方机构号，非极早期打新项目，且已发币上线。）, @OrcaRouter（AI API 网关产品，已运营上线，非加密打新/发射台。）, @aimlapi（AI/ML API 服务商，2024 年成立已运营，非极早期打新。）, @blakecduncan（个人开发者账号，非项目官方号。）, @Anonrouterai（AI API 路由产品，已上线运营，非加密打新/发射台。）, @Oathbreakerai（AI API 服务号，无加密资产发行或 mint 预告。）, @NoSafeAI（AI API 服务商，无加密资产发行或 mint 预告。）, @LoopScale（链上借贷协议已运营多年，非极早期打新项目。）, @crowllmapi（AI API 服务商，无加密资产发行或 mint 预告。）, @HalseyHuth（个人账号，非项目官方号。）, @AstoriasAi（无审查 AI API 服务商，无代币/mint/预售，非加密打新而属基础设施类，不收录。）, @PayBox（已上线多端产品的 AI Agent 钱包/支付基础设施，非极早期打新，不收录。）, @AskMorse（私有化无审查 AI API 服务商，无代币/预售，非加密打新，基础设施不收。）, @kleffew94（个人账号（x402 联合作者），非项目官号，无新项目/铸造，不收录。）
- 404/失效 (2): @Lift, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3431)：ufNext=1163, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
