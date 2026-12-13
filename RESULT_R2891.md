# RESULT R2891

- 时间：2026-12-13 08:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 39.292 -> 39.134 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2216 -> 2266 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=75 nonNft=68 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=439, bytes=2996791)

## 新收录 (1 张)

- rugdotrip｜rug.rip｜@rugdotrip｜台子/Meme｜focus:false｜links.x=https://x.com/rugdotrip｜rug.rip 官号 2025-09 新建仍属早期，11-29 官号自预告 big things coming soon 并挂免费入口，正在持续拉新。

## 观察 / 拒绝

- watch (1): @hertzlinechart（12-09 新建、106 粉的 Solana MM 基础设施，但 $HERTZLINE 已上主网运行并有回购销毁，无新的打新窗口，暂列观察。）
- reject (24): @eCalmAlpha（2023 年老号，NFT 门控交易喊单群，正文全是交易所/机器人返佣链接，无自有打新项目。）, @WhatMathMeans（理论物理学者个人号，讨论光子几何与质量来源，与加密打新无关。）, @sagrawal（个人号，创始人推销自家 exotic/pod 产品，非项目官方打新官号。）, @curious_mind21（2013 年老个人号，仅发投资观点与转推，无项目、无预告。）, @remi_gai（Inco 创始人个人号，讨论隐私与治理，属个人号非新项目官号。）, @Esk3nder（VC 合伙人个人号，发随想与表情包，无项目官号与预告。）, @maxime_bucaille（Draper VC 投资人个人号，发投资随笔，非项目官方打新主体。）, @justinalick（交易员/顾问个人号，发生活与情绪贴，无项目官号与任何打新预告。）, @BreathOfEstova（Monad 像素 MMORPG 已公开 Alpha 上线运营，属游戏类，非打新窗口。）, @ProjectShiesty（NFT 已 mint 完并形成地板价，产品为交易工具 + 自动 mint 机器人，无新发行窗口。）, @RogueInfra（运营中的 Zcash 矿池服务，属基础设施，非早期打新项目。）, @crypto_ninjas（加密新闻资讯媒体号，仅解读 CAS20 等第三方事件，按规则不收录。）, @DeVinci__Bot（Elysium/Robinhood Chain 打新信号机器人，非项目方，也无具体部署公告。）, @VampsOnChain（曾官宣 Robinhood Chain 免费 mint 与 allow list，但 bio 标注 MINTED OUT IN 4 MIN，已不可参与。）, @playcambria（$RSGP 已在 Base 上线并在 OpenSea/MEXC 交易，属已发币老项目。）, @CCFF00club（自身 ERC-6551 会员 NFT 已 mint（持有者中位持有 64 天），近推仅为分销他人免费 mint 名额。）, @TGRC_RH（The Goat Ranch Club NFT 已发行并有地板价，近期内容为抽奖与合作方 TOSHEEZ 白名单。）, @rwaperp（12/11–12/20 进入 reduce-only，停止入金与新开仓，产品收缩不可参与。）, @Payward（这是 Kraken 的母公司，属成熟合规金融集团，账号注册于 2013 年，没有早期可参与的 mint 或预售，不属于极早期打新标的。）, @newonpolsia（该账号是 AI 应用聚合平台的“新用户播报”机器人，已发 50 万条推，既没有代币发行，也没有打新参与入口。）, @flarememecoins（该账号是 Flare 生态的 meme 数据看板，只发布行情与持仓统计，既不发币也无 mint 计划，属于媒体或数据号。）, @qivaliseu（这是欧洲大银行联合发起的欧元稳定币项目，其 MiCA 白皮书已发布、EURqi 已进入定向发行阶段，公开上市要等到 2027 年，不属于极早期可参与的打新。）, @Anchorage（该账号是 Anchorage Digital 的合规托管机构官号，属于成熟持牌基础设施，没有代币发行或早期参与机会。）, @RWA_xyz（该账号是 RWA 代币化数据看板，只做资产映射与合规数据，没有自家代币或 mint，属于成熟数据基础设施。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2892)：ufNext=2266, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
