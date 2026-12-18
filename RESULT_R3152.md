# RESULT R3152

- 时间：2026-12-18 19:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 132.258 -> 132.212 | spendUsdEst≈0.0410
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2798 -> 2848 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=435, bytes=2940303)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @Noho_Labs（官号宣布的是自营药房和临床团队的肽类医疗护理公司上线，属于非加密传统医疗业务，没有代币、mint 或任何可参与的加密打新动作。）, @mhizzy_bby（内容为个人日常或打趣推文，以及大量视频自拍，既没有项目方公告，也没有可参与的打新动作，属于个人号。）, @Crypto_Nerrd2（这是被冻结的主号小号，全部内容是写关于 SHRINCSBOOK 的研究长文，以及为已上线 Solana 代币喊单，属于 KOL 个人号而不是项目官号。）, @fiatovershadow（几乎没有原创推文，5 月仅一条 pump.fun 代币喊单，长期没有项目官方预告和参与入口，属于个人号或喊单号。）, @LeeJacobs（这是 Long Journey VC 合伙人的个人号，内容是投资理念和该风投动态，既不是项目官方账号，也没有代币发行或打新动作。）, @H1G3GMGN（这是个人开发者分享自制的开源 GMGN 钱包提醒插件与交流群，属于工具、个人号内容，既不是项目官方账号，也没有代币打新。）, @btcbigshort（这是中文交易 KOL 的个人号，内容主要是交易理念、对行情的感想之类，全部都是个人观点，并非项目官方账号，也没有打新或 mint 动作。）, @0xStorm（这是个人的 degen 号，持续推广它自己的 NEET meme 币（Solana pump 代币已经上线交投），属于已发币并已上线的 meme 项目，与个人推销，并不是极早期可参与的打新；该账号的推文数和粉丝数也早已超过极早期标准。）, @ThalexGlobal（这是成立于 2020 年的成熟期权和期货交易所官方账号，目前以产品功能、市场结构、期权策略科普为主，属于已上线的老项目基础设施，不是早期打新项目。）, @HyperionDeFi（这是美国上市公司（$HYPD 已经公开交易），官方账号内容都是季度财报、回购与债务偿还、机构信贷业务，属于成熟上市公司，而不是早期代币项目或打新动作。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3153)：ufNext=2848, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
