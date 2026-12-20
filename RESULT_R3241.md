# RESULT R3241

- 时间：2026-12-20 15:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.823 -> 125.779 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 7, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1014 -> 1064 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2937618)

## 新收录 (2 张)

- nomiroxyz｜Nomiro｜@nomiroxyz｜打新｜focus:false｜links.x=https://x.com/nomiroxyz｜官号极早期（推特1条、粉丝39）带视频预告，独立官网，合约已写好未部署，仍可参与。
- archliquid｜ArchLiquid｜@archliquid｜台子/Meme｜focus:false｜links.x=https://x.com/archliquid｜官号早期并发布 waitlist soon 视频预告，应用仍在开发中可参与；$ARCH 虽已在 Pump.fun 上线需注意风险。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @Thaolarry01（个人KOL/大使账号，内容为赞助式项目点评，非项目官方号，也非可参与打新。）, @noetic_empath（创始人个人号，$MEKUSI 已在 Solana 发币上线，非可参与的极早期项目号。）, @MEKU_SI（创始人/CEO 个人号，项目代币已发币上线，内容为研发叙事更新，无打新动作。）, @Yizhiyangfund（个人中文炒币KOL号，喊单与晒收益，非项目官方号。）, @NostraaProo（法语体育博彩推荐号（含抽奖返现），非加密项目官方号。）, @chasers24k（AI/本地模型资讯聚合号，非项目官方发新号。）, @tomieinlove（个人博主/Substack 写作者，讨论AI与哲学的随笔，非项目官方号。）, @ArrakisFinance（2022年成立的老牌链上做市基础设施项目，非极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3242)：ufNext=1064, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
