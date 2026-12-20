# RESULT R3240

- 时间：2026-12-20 15:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.871 -> 125.829 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 964 -> 1014 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2936118)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @NostraaProo（法语体育博彩投注推介/下注提醒号（战绩晒单、抽奖250€），非加密打新项目，无代币或参与入口。）, @tomieinlove（个人 KOL 账号，内容为 AI/哲学/写作讨论（BobCoins 随笔），无官方项目与代币发行预告。）, @ArrakisFinance（2022 年成立的成熟链上做市协议，已上线运营多年，非极早期新项目。）, @sabrinalove__（2015 年注册的个人生活号，内容为 Vine 搞笑转推，与加密项目无关。）, @opsec_ai（$OPSEC 代币已发币上线且 LP 已烧毁（12-19 公布合约与锁仓交易），不满足“极早期仍可参与”门槛。）, @coal_alarm（仅高频发视频短链、无文字无官网无项目定位，且账号 2024 年注册、发推近 5 千条，非极早期项目官号。）, @instarbuilds（AI 自造机器人项目已通过 pump.fun 代币募资并持续用创作者奖励买零件，代币已发行交易，无新参与窗口。）, @otc_reserve（bio 已挂 Solana pump 合约地址，代币 $OSTR 已发行，时间线为机器人式自动买入 Desk NFT 记录，非极早期可参与。）, @MemeManonSF（$MEMEMAN 已在 StonkFun 发行的 meme 推广号，处于持币宣传阶段，非极早期仍可参与。）, @shaanspatels（Slash（slashapp）高管个人号，团队人事与见闻内容，非项目官号、无发币或参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3241)：ufNext=1014, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
