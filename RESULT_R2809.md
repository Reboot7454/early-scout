# RESULT R2809

- 时间：2026-12-11 14:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 14.116 -> 13.969 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1233 -> 1283 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=34 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=410, bytes=3212318)

## 新收录 (2 张)

- bondekofun｜Bondeko｜@BondekoFun｜台子/Meme｜focus:false｜links.x=https://x.com/BondekoFun｜极早期官方号，bondeko.fun 社交交易岛持续发布图片/视频预热，launch 启动中仍可参与。
- leptonpad｜LeptonPad.fun｜@leptonpad｜台子/Meme｜focus:false｜links.x=https://x.com/leptonpad｜极早期 Starknet meme 发射台官号，有独立官网，已发布 12.12 上线预告，目前仍可参与。

## 观察 / 拒绝

- watch (1): @RyleyOh（Art Blocks 工程师个人号发布 ChatEVM 免费认领项目，仍可参与但为个人账号需观察。）
- reject (29): @wolovim（以太坊基金会 pqai/forkcast 研究个人号，属基础设施，非打新项目。）, @sanchitmonga22（AI 初创 RunAnywhere CEO 个人号，讨论开源模型，非加密打新。）, @Gambla100x（极低关注meme交易者个人号，发币地址与梗图，无项目官号。）, @l_sanXo（个人号仅转发并吹 $OREY（Solana）代币，属 KOL 喊单。）, @inletrun（$ILT 已发币上线并可交易（开盘买入已销毁），非未开盘打新。）, @0xbiswasweb3（链上研究员/KOL 号，科普与转发别人 launchpad($t0)，非项目官方。）, @tradeifyforex（外汇自营交易平台，非加密打新，与雷达无关。）, @RiserFastBot（$RISERBOT 已上线并进 Curveball 前三，工具已 live，非未开盘打新。）, @Dogepay_DRC20（DRC-20 老项目已发币上线，非极早期打新）, @FireblocksHQ（机构级基础设施老牌公司，非打新）, @AFSAFETY（美国空军安全中心官方号，与加密无关）, @BitcoinPuppets（BTC 老 NFT 社区号，非极早期打新）, @unseendotmoney（Elysium 上隐私基建已上线运行，非极早期打新）, @NoosProtocol（已发币上线运行的老项目，非极早期）, @Qsantabald（Starknet 上已发币 meme 代币，非极早期打新）, @medialane_io（Starknet NFT 市场已上线运营，非极早期打新）, @Frogtoshi_（Bitcoin Frogs 创作者个人号，非打新项目）, @wheretogow（个人交易 KOL 号，非项目官号）, @MaestroBots（2021 年即上线的多链交易机器人，Maestro One 已正式上线运营，属成熟工具而非极早期新项目。）, @SKY_UPz（游戏内容创作者个人号，只发 GTA6、Crimson Desert 等游戏资讯，与加密打新无关。）, @stabledash（稳定币主题访谈节目/媒体号，发布嘉宾访谈内容，属媒体而非可参与项目。）, @HLMoonIt（个人 NFT 爱好者号，日常发 NFT 点评与 slop 图，非项目官方发行账号。）, @anakintrading94（兼职交易员个人号，发持仓与 rug 吐槽，无项目方发行动作。）, @DX_VAI_（孟加拉 KOL 个人号，仅在为 TapeOut/$BEM 做软文宣传，非项目官方且非可参与首发。）, @perpltrade（Monad 全链上永续订单簿已宣布关停，代币与积分已发放完毕，不可再参与。）, @cryptolution101（YouTuber/链上分析师个人媒体号，发新闻与喊单，非项目官方发行动作。）, @EMPEROR158519（自称加密分析师的个人号，仅在为 TapeOut 社群拉人，非项目官方且无新发行。）, @blmario669（中文加密 KOL 个人号，内容为行业资讯与八卦评论，非项目官方，无首发可参与。）, @trkemmere（个人交易者号，无项目官号与早期 mint，不属收录范围。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2810)：ufNext=1283, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
