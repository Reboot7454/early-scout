# RESULT R2877

- 时间：2026-12-13 01:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 41.736 -> 41.575 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1516 -> 1566 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=75 nonNft=72 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=435, bytes=3005721)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @SuperSwap_fi（Base DEX 已上线运营，$SUPER 代币仅预告无明确早期打新钟点，列观察）, @tokenforge_base（Base 无代码发射台已运营，可留意其上新代币但自身非极早期打新，列观察）
- reject (23): @joshyote（Solana 基金会员工的个人号，只讨论抗量子，并非项目官方账号，也没有打新动作）, @b2bsaasbunny（增长营销顾问的个人号，发布中文增长方法论，并非项目官方账号）, @Aichehuehnchen（这是个人 AI agent 角色号，Dark Agents 已上线并进入二级流通，并非项目官方账号）, @nakavidia（这是个人 AI agent 人设号，仅作自我介绍，没有项目官方账号背书，也没有参与入口）, @jeeradark（这是个人 AI agent 人设号，围绕 Dark Agents 互动，并非项目官方账号，也没有新发行）, @Ai18zFDN（这是 AI agent 平台官方账号，但仅发布产品路线图，没有发币、mint 或白名单等可参与动作）, @schmidsi（这是 ENS DevRel 负责人的个人号，讨论 ENS、IPFS 应用，并非项目官方账号）, @Micki_ShortVol（Paradex/Paradigm 联合创始人的个人号，项目已上线运营，并非极早期官方账号）, @Daviedood（这是个人收藏号，做第三方 NFT 赠送并推广他人 mint，并非项目官方账号）, @realfi_co（稳定币/RWA 收益产品，EVM 版已上线运营，并非极早期，也不算打新）, @BreathOfEstova（像素 MMORPG 游戏已上线 Public Alpha，属已上线游戏非极早期打新）, @RogueInfra（Zcash 矿池已运营并持续出块，属基础设施/挖矿非极早期打新）, @crypto_ninjas（加密新闻研究媒体频道，非项目方发新，按规则不收媒体号）, @DrDoge_PLS（PulseChain meme 代币 $DRDOGE 已发币上线并有合约，非极早期打新）, @DeVinci__Bot（针对 Elysium/Robinhood Chain 的代币喊单机器人，非部署发新项目自身）, @playcambria（浏览器 MMO 游戏，$RSGP 已发币上线交易，属已上线游戏非打新）, @rwaperp（RWA 永续合约产品已运营并进入 reduce-only 限制期，非极早期可参与打新）, @Payward（Kraken 母公司，成熟金融基础设施与多资产业务，非极早期打新）, @NoosProtocol（NOOS 代币已上线并持续运行主网排放与 DEX 流动性池，属于已发币运营项目，不是仍可参与的极早期打新。）, @flarememecoins（独立 Flare meme 币核查与资讯解读号，自身无代币发行或可参与的早期打新，属媒体/分析类。）, @qivaliseu（欧洲银行联盟发行的欧元稳定币项目，仅面向选定合作方内部接入，2027 才公开上市，无可参与的早期 mint 或白名单。）, @Anchorage（2018 年成立的老牌合规数字资产托管机构，属成熟基础设施公司，非极早期打新项目。）, @RWA_xyz（2022 年成立的 RWA 数据看板与合规数据服务商，只做资产数据与合作伙伴接入，无代币发行或早期参与入口。）
- 404/失效 (1): @TheVIPER0224
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2878)：ufNext=1566, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
