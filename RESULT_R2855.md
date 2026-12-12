# RESULT R2855

- 时间：2026-12-12 14:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 5.53 -> 5.379 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 416 -> 466 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=432, bytes=3043388)

## 新收录 (1 张)

- enginerwa｜Engine｜@EngineRWA｜台子/Meme｜focus:false｜links.x=https://x.com/EngineRWA｜官号自述 Open beta 已开放、并明确预告 on-chain financial engineering / 创投篮子 soon，属极早期可参与的 RWA 结构化产品平台，尚未发币。

## 观察 / 拒绝

- watch (0): 无
- reject (33): @Qepe_OnSol（代币已上线并公布唯一CA，属已发币上线，非未开盘极早期项目。）, @IMDK312（个人交易KOL喊单号，非项目官方号，无自身可参与发行。）, @ittaia（密码学研究者个人号，仅发哈希签名科普，无项目发行。）, @Graham_008（个人研究/交易号，仅讨论agentic与$PAYAI，非项目官方号。）, @kaleb0147（个人NFT教育者号，仅推第三方Perle Labs，无自身发行。）, @Hector001X（个人NFT爱好者号，仅参与第三方Tosheez白名单，非项目官方发行。）, @morenatiyahh（个人创意/模特生活向账号，无任何加密项目发行。）, @lunar_vc（欧洲DeepTech风投基金账号，非可参与打新项目。）, @openface_ai（开源AI模型镜像基础设施，官号明示无公司无代币，属基础设施非打新。）, @CalypsoMeme（Anthropic创始人马斯主题Solana meme，代币已在pump.fun上线，属已发币上线。）, @Stonks_Exchange（Base 上的 meme 股票发射台已发币上线并完成 500+ 交易对里程碑，不属于极早期可参与的阶段。）, @BreathOfEstova（Monad 上的像素 MMORPG 已开启公开 Alpha 且持续更新版本，属于游戏类，不收录。）, @BaseStonk（Base/Robinhood/Arc 三链发射台已宣布 We are live，代币与池子均已上线，非极早期。）, @crypto_ninjas（加密新闻媒体号，只做 CAS20 等标准与行情科普解读，非项目官号，不收。）, @playcambria（浏览器 MMO 游戏且 $RSGP 已上线并在多所交易，属于已发币上线的游戏项目。）, @Qsantabald（$QSANTA 已在 Starknet 发币并反复贴出合约地址交易中，属已发币上线，非待参与的新盘。）, @clanker_world（成熟的一键发币平台，5.4 万推文且已迁至 v5 工厂，属老项目与基础设施。）, @Dogepay_DRC20（2023 年起的 Doge DRC-20 项目，$dpay 与 DPAYMARKET 均已上线运营，非极早期。）, @RogueInfra（Zcash 矿池运营方，属挖矿基础设施，无新代币发行或待参与额度。）, @feeldotcash（股票代币化交易平台，获 CB Ventures/Lattice 投资且已多链运营，非极早期。）, @HydrexFi（Base 上已上线的 DEX/流动性协议，非极早期打新，无新代币发行预告）, @rwaperp（RWA 永续合约平台已上线，且进入 reduce-only 模式，非极早期打新）, @yieldseekerxyz（已上线的 AI 收益代理产品，无新代币发行预告，非极早期打新）, @NoosProtocol（已发币上线并运营主网排放，属老项目，非极早期打新）, @brailmarket（Base 上已上线的预测市场产品，已发币 BMT，非极早期打新）, @asyncswap（已上线并已发币 ASWAP 的 DEX 协议，非极早期打新）, @AlienBaseDEX（2023 年即上线的 Base 老 DEX，非极早期打新）, @ZeroKnownHQ（代币安全基础设施工具，非打新/发射台，且已发币 ZKN）, @StoxCredit（已上线并已发币 STOXCREDIT 的借贷协议，非极早期打新）, @flarememecoins（Flare 生态数据/资讯分析号，非项目官号，不属打新）, @agentSTAQ（bio 已挂 CA，代币早已上线并开源，不是极早期可参与的未开盘项目。）, @orvyn_io（12-08 已按倒计时正式上线 $ORVYN 并发币，不属极早期可参与。）, @newonpolsia（自动播报平台新用户的应用商店式账号，推特 50 万条，无打新/空投线索且远非极早期。）
- 404/失效 (1): @OfficialOwl_AI
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2856)：ufNext=466, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
