# RESULT R3148

- 时间：2026-12-18 17:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 47（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 18）
- GetXAPI: balance_total 132.5 -> 132.452 | spendUsdEst≈0.0450
- smartFollow: {"calls": 18, "newHits": 20, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2598 -> 2648 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=9 (probed=18)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=437, bytes=2942822)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (9): @omarmsimon（个人开发者账号，发布的是 SpaceX/Grok Bot 工作日常，不是项目官方账号，也没有任何打新或 mint 预告。）, @TooEarlyTyson（个人 KOL 账号，主要转发并宣传已经上线的 $ETCHY、$NEURON、$ZCAT，是老代币讨论，不是新项目官号。）, @0xStorm（个人教派式 meme 博主账号，推广自己的 NEET 代币，并带有个人 pump.fun 邀请链接，不是项目官方账号。）, @OxSimpleFarmer（Stonkbrokers 创始人的个人账号，项目已上线运营两个多月，并已发放 10 万美元营销奖励，不属于极早期、仍可参与的项目。）, @CashXman（这是一个加密 Alpha 交易员 KOL 账号，内容是对 PONS、Robinhood Chain 等已上线项目的行情长文分析，不是项目官方账号。）, @richardnhsu（这是 LP 内容创作者和已运营协议的创始人账号，主要输出 LP 教学和对已上线代币的看涨观点，不是极早期项目官方账号。）, @Natan_benish（LONG（long.xyz）联合创始人的个人账号，平台已上线并产生大量成交，不属于极早期、仍可参与的项目。）, @HyperionDeFi（美股上市公司账号（NASDAQ: $HYPD，连续三季度创纪录净利），属于已上市老项目，不是极早期且可参与。）, @Outcomexyz（Hyperliquid HIP-4 预测市场平台已上线运营并支持 AI 代理交易，属于已上线老项目，没有早期 mint 或白名单活动。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3149)：ufNext=2648, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
