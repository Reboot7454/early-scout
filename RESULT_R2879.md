# RESULT R2879

- 时间：2026-12-13 02:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 41.384 -> 41.226 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1616 -> 1666 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=84 nonNft=80 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=436, bytes=3002344)

## 新收录 (1 张)

- cascashfun｜CasCashFun｜@CasCashFun｜台子/Meme｜focus:false｜links.x=https://x.com/CasCashFun｜BNB Chain 上 CAS20 发射台官号，极早期仅1条推文且发预告视频，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (24): @amaltxt（Dragonfly 投资人的个人账号，非项目官号，无打新项目。）, @HiltnerJim（Superstate 商务负责人的个人账号，属成熟 RWA 项目高管发言，非极早期打新。）, @Debot_Official（成熟 AI 链上交易工具官号，已有大量功能更新，非极早期、非发射台/首发资产。）, @Ai18zFDN（AI agent 产品平台官号，无代币/铸造/发射，属基础设施类产品，不收。）, @schmidsi（ENS DevRel 个人账号，讨论 ENS/AI 实验，非项目官号且无打新。）, @Micki_ShortVol（Paradex/Paradigm 联合创始人的个人账号，成熟衍生品项目的个人发言，不收。）, @thib0ault（Polymarket 商务的个人账号，成熟预测市场项目员工个人号，不收。）, @kubimensah（Gattaca/Titan 区块构建基础设施创始人的个人账号，属基础设施类，不收。）, @JReedRosenthal（Index Industries CEO 的个人账号，讨论指数/RWA，非极早期项目官号。）, @BreathOfEstova（Monad 上公开 Alpha 的像素 MMORPG，属游戏且已上线，非极早期打新，游戏品类不收。）, @DeVinci__Bot（Elysium/Robinhood/Solana 上的规则化喊单记录机器人，非可参与的早期项目本身。）, @abtonmoy00（个人 KOL/BD 号，宣传 TapeOut 与 $BEM，非项目官方极早期账号。）, @RogueInfra（Zcash Equihash 矿池，属基础设施且已稳定出块运营，非极早期打新。）, @playcambria（浏览器 MMO，$RSGP 已上线交易，属游戏且代币已发，非极早期。）, @unvault（多链 NFT 市场与发射台，2024 年已运营且预铸进行中，非极早期打新项目。）, @DrDoge_PLS（PulseChain 上已发币迷因 $DRDOGE（CA 已公布），代币已流通非极早期。）, @rwaperp（已运营的 RWA 永续合约 DEX，进入 reduce-only 维护，非早期打新项目。）, @Payward（Kraken 母公司，成熟金融集团，非极早期项目。）, @flarememecoins（Flare 迷因币数据核查工具，既非发射台也非早期代币项目。）, @NoosProtocol（项目已发币上线运营，主网/代币经济/ACN已跑通，非极早期可参与打新。）, @qivaliseu（欧洲银行背书的合规欧元稳定币(EMT)，非极早期打新/发射台，仅机构发行。）, @Anchorage（2018年成立的老牌加密托管巨头，成熟机构，非极早期项目。）, @RWA_xyz（2022年成立的RWA数据仪表盘，成熟分析平台，非极早期项目。）, @btc1668899（个人KOL号，内容为TapeOut生态每日资讯翻译与布道，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2880)：ufNext=1666, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
