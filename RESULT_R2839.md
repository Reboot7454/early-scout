# RESULT R2839

- 时间：2026-12-12 06:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 4、Mentions 2 + 候选复核 64）
- GetXAPI: balance_total 8.419 -> 8.273 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2733 -> 2783 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=29 nonNft=27 | keywordSentToDs=23 | nonKwSentToDs=9 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=425, bytes=3100398)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @SashaOnHigher（极早期小号有视频/图片，但内容为猫图与Solana代币喊单，无明确项目预告）, @ZecBits（自称 Bitcoin×Zcash Ordinals 混合协议，时间线近全为图片链接，未见明确 mint 或白名单公告）, @OrdiLinkTrade（3 天龄极早期 Ordinals-on-Solana 交易台官号，但产品已上线、暂无明确铸币/打新入口，列观察。）
- reject (29): @stagedhappen（Dot AI 产品官号，已上线运营并推代币质押，非打新项目）, @kaleb0147（个人KOL号，仅转推他人项目，无自有打新）, @Hector001X（个人号，仅发NFT/游戏互动内容，无项目预告）, @BagelJean7（个人号，Variational员工分享，非项目官号）, @0xDannyHype（营销机构CEO个人号，无打新项目预告）, @claudeligula（AI段子/讽刺号，无加密项目）, @SarahSenobari（Black Forest Labs员工个人号，AI公司非加密打新）, @AeoriDewa（个人号，仅转推抽奖，无自有项目）, @BreathOfEstova（已上线公测的像素MMORPG游戏，游戏类不收）, @crypto_ninjas（加密新闻聚合媒体，仅做 CAS20 等标准的科普解读，不是项目官号打新）, @QMSNetwork（抗量子 L1 基础设施，Testnet 2 已运行，无代币发行或打新窗口）, @TheMiningGuySA（南非传统矿业工程师个人号，内容为线下矿业活动与生活，与加密打新无关）, @ZeroKnownHQ（Robinhood Chain 代币安全基础设施，自助 API 已上线且 $ZKN 已发币，非极早期打新）, @Dogepay_DRC20（2023 年上线的 Doge DRC-20 代币与交易市场，已发币运营中，非极早期）, @flarememecoins（第三方 Flare meme 币数据播报号，非项目官号且无打新动作）, @newonpolsia（平台自动播报新入驻小生意的机器人号，无代币发行或加密打新）, @USDDecentralize（USDD 稳定币官方号，TVL 超十亿美元已成熟运营，非极早期项目）, @OndoPerps（Ondo 旗下美股与商品永续合约产品，已上线运营，非极早期打新）, @Firelightfi（Flare 生态 DeFi 承保协议，产品已上线有真实 TVL，属成熟项目非极早期打新。）, @ConnorSullie（Firelight CSO 个人账号，发布见解，非项目官号，不收。）, @SocketAi（$ASK 已发币上线、CrypticPump 目录运营成熟，非极早期打新。）, @TrinaVerse（CrypticPump 运营者个人号，主持 Space，非项目官号，不收。）, @Ord_Dropz（比特币 Ordinals 市场/发射台已上线持续成交，非极早期打新。）, @King_Memento（Solana 交易员个人喊单号，非项目官方账号，不收。）, @SKY_UPz（主机/PC 游戏内容创作者个人号，非加密打新项目，不收。）, @perpltrade（Perpl 官号已宣布关停项目，终止无参与价值，不收。）, @hypurrdash（Hyperliquid 数据/交易终端付费产品已上线，属基础设施工具非打新，不收。）, @ForceDBK（个人行情分析号，发BTC/ZEC/MSTR等宏观解读，非项目官号也无打新动作。）, @digijointz（个人NFT/degEN号，转发他人mint与赛道活动，非自己项目的极早期官号。）
- 404/失效 (3): @Kaleb, @RogueInfra, @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2840)：ufNext=2783, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
