# RESULT R3287

- 时间：2026-12-21 14:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 50（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 122.138 -> 122.08 | spendUsdEst≈0.0480
- smartFollow: {"calls": 17, "newHits": 4, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 197 -> 247 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=3 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=12 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2906504)

## 新收录 (2 张)

- yielderpad｜YielderPad｜@YielderPad｜台子/Meme｜focus:false｜links.x=https://x.com/YielderPad｜12-18 建号的 Solana 发射台，官号发视频预告且仍可发币参与，属极早期台子收录。
- ant-strategy｜ANT STRATEGY｜@ant_strategy｜打新｜focus:false｜links.x=https://x.com/ant_strategy｜官号 12-11 已发 soon 预告视频，仍在陆续公布 $ANTS 锁仓与算力分配机制，极早期可参与。

## 观察 / 拒绝

- watch (1): @LatentPhysics（极早期且有独立官网，但官号仅一句 Hello World、无任何发行或参与预告，本轮列观察。）
- reject (11): @rootbitlang（Solana 编程语言/开发者基础设施工具，官号明确「No official token」，属基础设施不收。）, @hydra_ai_base（$HYDRA 已发币并在 Base 上交易、有成交量与销毁记录，属已上线项目。）, @ProprXYZ（Hyperliquid/Polymarket 上的 prop firm，2025 年起营运、有收入与 1.9 万粉，非打新。）, @Moss_Eco（彭博专栏作家个人号，内容为宏观评论，与加密打新无关。）, @sbs0x（个人 KOL 号，仅点评 $wld/$ant 等既有代币，无项目官号属性。）, @IamVeeraa_（个人 KOL/AI 工具推广号，带返佣链接，非项目官号。）, @incalmo_ai（AI 网络安全研究机构，仅发布恶意软件研究博客，无代币与打新动作。）, @cryptomedics01（个人 KOL/招聘类账号（KW_TierC GO盘），非项目官号。）, @briandibriz（肯尼亚个人号，内容为本地政治视频，与加密无关。）, @cryptomedics01（个人 KOL、求职类账号，发帖是 Web3 工作鸡汤和行情闲聊，既没有项目官号身份，也没有任何 mint、预售或官网预告。）, @briandibriz（肯尼亚政治、生活类个人账号，与加密打新完全无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3288)：ufNext=247, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
