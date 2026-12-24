# RESULT R3447

- 时间：2026-12-25 01:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.038 -> 115.034 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1963 -> 2013 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2979146)

## 新收录 (1 张)

- euints｜euint()｜@euints｜打新｜focus:false｜links.x=https://x.com/euints｜官号极早期且免费 mint 抽签开放至 12/31，仍可参与，无钟点也按规则收录。

## 观察 / 拒绝

- watch (1): @BitlaunchFun（极早期Solana meme币（账号12-01创建），但代币已上线且正迁移Meteora重发，风险高，列观察。）
- reject (32): @Degen__BTC（个人 BTC 交易 KOL，非项目官号，无新项目预告或参与入口。）, @Piworldonbase（Pi World 代币及游戏均已上线，属已发币游戏项目，不在新收录范围。）, @mythbtc（老牌 BTC/BRC-20 个人账号，推广新币但非项目官号，不符合极早期收录。）, @Agent4978（Sapiens 免费 mint 已售罄并开放交易，不再满足仍可参与条件。）, @Senpai_020（NFT 抽奖与 WL 类 KOL 账号，非项目官号，无新项目可收录。）, @nara_usd（NaraUSD 为稳定币/FX 结算项目，非极早期打新，且无 mint 参与入口。）, @GerardGamba（个人游戏/KOL 账号，推广 Solana pump 代币，非项目官号。）, @Jackisnotinabox（个人 KOL 账号，讨论 Nado 交易活动，非项目官号，无新收录价值。）, @stehendie（个人加密交易者账号，无项目自营预告或 mint 信息。）, @nadoHQ（已上线运营的永续交易所（Kraken团队、Ink链），当前只是交易竞赛活动，不是极早期可参与的新发行，按新收录两条规则不建卡。）, @clanker_world（已运行两年、累计发币超150万枚的成熟发射台，官号仅做生态玩法推广，不属于极早期仍可参与项目。）, @tydrohq（Ink 上已破 10 亿美元规模的 Aave 借贷市场并接入 Kraken Pro，属成熟 DeFi 产品，非极早期新发行。）, @EtchytheAlpaca（该项目是已上线数月的 Solana/Runes 迷因代币吉祥物号，通篇喊单持币，无任何新 mint 或早期参与窗口。）, @DogiDrc20（2023 年 3 月即铭刻上线的首个 DRC-20 老币，市值下行、持币者留存为主，只是预告后续 marketplace，不符合极早期新发行条件。）, @zodl_app（Zcash 原协议开发者做的手机钱包，3.24 版本迁移更新，属已成熟运行的基础设施，无任何极早期发行或可参与额度。）, @FiresatWallet（2021 年即在运营的 BSV 钱包，功能为 1Sat/BSV-20 铸造与交易工具，属老牌基础设施，无新发行或早期参与窗口。）, @avantprotocol（TVL 过 1.1 亿美元的链上收益协议并做品牌升级，属成熟 DeFi 项目，非极早期新发行。）, @kaepora（密码学者个人号，发加密研究博客与谜题网站，属个人账号，按规则不收录。）, @commonwarexyz（开源共识/基础设施代码库号，推文只有短链、无任何发行或参与预告，属基础设施类排除项。）, @Dialectic_Group（知名加密基金/VC，发布DeFi Bench与代币化股票内容，非极早期打新项目。）, @hryhorii77（个人号，自称在Base上开发afterbook，非项目官方打新号。）, @PairSync（股票与加密配对交易数据服务（MCP+REST），非打新/首发项目。）, @RGBMap_（RGB资产开放注册/数据可用性基础设施，纯科普，无代币首发或mint。）, @kaleidoswap（已上线产品的比特币跨层DEX/桥，无新mint或预售，属已上线项目。）, @Rocket_Swap_（已运营的DEX产品，仅功能推广与节日互动，无mint/预售。）, @Etch（英国设计/软件代理公司，非加密项目，与Etchy撞名。）, @Cokobar（英国/尼日利亚活动演出推广号，完全非加密项目。）, @ai2humannetwork（AI验证层研究/基础设施项目，代币已在Base上线4个多月，非极早期新首发。）, @RGB_Bitcoin（RGB 是比特币协议开源基础设施官号，仅发布版本/赏金/访谈等协议动态，无任何新项目打新或可参与首发。）, @misaENFP（OKX 品牌经理个人 KOL 号，发布社区活动/抽奖/辩论赛，非项目官方号，无可参与的首发。）, @notveloxcity（个人号，仅推广自己发的 meme 代币（"if ur not buying my deploy"），无项目官网与可参与首发机制。）, @NevieTheDog（个人生活/游戏吐槽账号（上古卷轴讨论），与加密打新无关。）
- 404/失效 (1): @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3448)：ufNext=2013, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
