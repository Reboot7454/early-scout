# RESULT R3153

- 时间：2026-12-18 19:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 132.209 -> 132.163 | spendUsdEst≈0.0410
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2848 -> 2898 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=435, bytes=2940513)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @mhizzy_bby（个人 Web3 博主号，只发 gm/gn 生活向图文，无任何项目方 mint 或预售预告，不属项目官号。）, @Crypto_Nerrd2（个人交易号，主号被封后重建，内容为喊单已上线 Solana 代币与科普 SHRINCSBOOK，非自有极早期项目官号。）, @fiatovershadow（个人号，20 条里 19 条为转推，仅 1 条 5 月旧帖提到 pump 代币，无任何官号预告，也不满足极早期仍可参与。）, @LeeJacobs（Long Journey VC 合伙人个人号，内容为投资理念与机构宣传，属 VC 个人号而非可参与打新项目。）, @H1G3GMGN（个人开发者的开源 GMGN 钱包提醒插件（自述与 GMGN 官方无关），属工具/基础设施，非打新项目官号。）, @btcbigshort（交易理念 KOL 个人号，'4000+ coming soon' 指 BTC 价格而非项目 mint，无项目方预售信息。）, @0xStorm（个人 meme 号，围绕已上线 Solana 代币持续喊单（Not selling. Keep buying.），非新项目官号且已过极早期。）, @ThalexGlobal（2020 年起运营的成熟加密期权/期货交易所，产品连续上线，非极早期仍可参与的打新项目。）, @HyperionDeFi（美国上市 Hyperliquid DAT 公司（$HYPD），已上市并发布季报与回购，不属极早期可参与打新。）, @ScalpingX（交易信号与行情播报号，内容为清算地图、盘面与宏观快讯，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3154)：ufNext=2898, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
