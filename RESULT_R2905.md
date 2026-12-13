# RESULT R2905

- 时间：2026-12-13 15:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 37.479 -> 37.318 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2916 -> 2966 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=68 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=404, bytes=2915833)

## 新收录 (4 张)

- returndotxyz｜Return｜@returndotxyz｜打新｜focus:false｜links.x=https://x.com/returndotxyz｜12月3日建号、仅178关注8跟随的极早期协议官号，持续shipping并预告单边流动性 Soon，可收录。
- nyronbnb｜Nyro｜@nyronbnb｜打新｜focus:false｜links.x=https://x.com/nyronbnb｜12月12日建号极早期官号，明确公布 13日3PM UTC 于 OpenSea/BNB Chain 开 mint 且 WAITLIST 开放。
- plenum-network｜Plenum Network｜@PLENUM_NETWORK｜挖矿｜focus:false｜links.x=https://x.com/PLENUM_NETWORK｜官方号运营的手机端挖矿项目，App已上线、每6小时可挖PLN，仍处早期可参与。
- furtiveapp｜Furtive｜@furtiveapp｜Elysium 生态｜focus:false｜links.x=https://x.com/furtiveapp｜Robinhood Chain隐私交易App，主网beta刚开放、日更开发日志，仍可参与创始持有者计划。

## 观察 / 拒绝

- watch (2): @e4_xyz（极早期高关注但无官网、无项目定位、仅泛行情言论，暂列观察。）, @PPRGBthereal（2023年即已发行的RGB社交资产，当前主网与P2P平台仍在Signet测试，无新发行窗口。）
- reject (26): @odetteonchain（2025年4月建号、已完整上线交易的 Base 期权平台，非极早期打新项目。）, @Vincentqt03（个人宏观/外汇 KOL 号，内容为行情观点，无项目可参与。）, @byrohanphilip（个人账号，内容为数学/历史研究，与打新无关。）, @DavidPlakon（个人账号，warpdotdev 员工，无项目打新信息。）, @holdspacemoon（$SPACEMOON 已发币上线并在 BSC 交易/销毁派息，属已上线老盘。）, @Gamearenahq（已上线成熟游戏平台（v2 上线、Season 43、G$ 可提现），游戏类不收。）, @zhaidf_（个人 LP/撸币交易员账号，内容为个人策略分享，非项目方。）, @longbowlend（Robinhood Chain借贷协议已上线多市场并有大量合作，属成熟DeFi产品而非极早期打新。）, @BreathOfEstova（像素MMORPG游戏，公开测试已上线，游戏类不收录。）, @BitMask_App（成熟RGB/闪电钱包，GOAT mint已结束并进入销毁收尾，无新的早期参与窗口。）, @crypto_ninjas（加密新闻媒体号，仅做CAS20等标准科普解读，不收。）, @0xHedgehood（股票代币期权协议已在Web与iOS测试版全面上线，属成熟产品而非极早期发行。）, @RGB_Bitcoin（RGB协议信息枢纽与教程号，非项目方发行主体，不收。）, @newonpolsia（AI应用构建平台的用户上新公告流，与加密打新无关。）, @NoosProtocol（已发币NOOS并运行主网与Agent生态，非极早期打新。）, @GldstnOnChain（Robinhood Chain投资DAO，已发多代币并运行vault，非极早期首发。）, @flarememecoins（Flare meme数据/分析号，非项目官方发射。）, @rooqtrade（$ROOQ已发币，隐私perp DEX运行中，已过首发。）, @AbsurdbunnyABSB（$ABSB已发币，主要为新闻搬运并推销关联代币，非极早期打新。）, @Payward（Kraken母公司大型金融基础设施，非极早期打新。）, @lumeotechnology（$LUMEO已发币，AI品牌工具基础设施，非打新首发。）, @idlexnetwork（$IDLEX已发币，GPU算力网络基础设施，非打新首发。）, @pantheonvaults（DeFi创作者指数vault已运行数月，非极早期打新。）, @DeVinci__Bot（Elysium/Robinhood链交易call信号bot，非项目官方发射。）, @qivaliseu（欧洲银行联盟的欧元稳定币（EURqi）发行方，已按 MiCA 白皮书开始向指定合作方发行，属于受监管金融基础设施，并非早期可参与的发行。）, @Anchorage（2018 年成立的大型合规数字资产托管机构，业务成熟，与早期打新项目无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2906)：ufNext=2966, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
