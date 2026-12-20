# RESULT R3239

- 时间：2026-12-20 14:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.917 -> 125.873 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 914 -> 964 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2935928)

## 新收录 (1 张)

- xenonhood｜XENON｜@xenonhood｜打新｜focus:false｜links.x=https://x.com/xenonhood｜极早期NFT官号(tw=4,fwing=34)，官方免费mint白名单表单已上线，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @nocktoshi（Nockchain生态NNS域名服务开发者号，属基础设施/个人开发者，非新打新项目。）, @NostraaProo（法语体育博彩下注推荐账号，非加密打新项目。）, @syntonate（音乐/数学可视化个人创作者号，非打新项目。）, @tomieinlove（AI/文化评论个人号，无代币或打新动作。）, @ArrakisFinance（2022年老牌DeFi做市协议，已上线成熟项目，非极早期打新。）, @sabrinalove__（2015年活跃的个人生活账号，与加密无关。）, @opsec_ai（$OPSEC已发币上线并烧LP，Phase one已live，属已上线项目不收。）, @coal_alarm（推文仅重复视频短链，无项目/代币/打新信息，无法确认。）, @instarbuilds（自建机器人项目已在pump.fun发币，属硬件/游戏类且非极早期可参与。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3240)：ufNext=964, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
