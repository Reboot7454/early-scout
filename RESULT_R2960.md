# RESULT R2960

- 时间：2026-12-14 18:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 27.69 -> 27.516 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 14, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2549 -> 2599 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=84 nonNft=78 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2853888)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @AlyssaSolen（个人号，内容为AI/意识哲学碎念，无项目或打新预告）, @successilver（pump.fun创作者/KOL内容号，非项目官号，无新项目预告）, @bonnazhu（研究/顾问个人号，内容为行业评论，无项目预告）, @0xjiawei（YZi Labs投资人个人号，无项目官号或打新预告）, @lulu70191243（Monad生态负责人个人号，内容为生态回顾，无新项目预告）, @MoneyStack9（韩语Web3内容/KOL号，无项目官号或打新预告）, @isiain（个人开发者号，仅转推与代码片段，无项目预告）, @stayliquidshow（加密访谈节目/媒体号，非项目官号，无打新预告）, @teton_ai（医疗AI公司，非加密项目，无打新信号）, @0xKreko（NFT KOL/社区经理个人号，仅转述他人mint，非项目官号）, @MimboNode（已上线运行的 GameFi 节点挖矿项目，非极早期打新，且属游戏类）, @OrdiLinkTrade（已上线主网并已发币 $ORDILINK 的交易平台，非极早期）, @exoticdotxyz（已上线交易的股票 pre-IPO 市场平台，非极早期打新）, @pennywhaleio（已运行 280 天的 GameFi 挖矿项目，非极早期）, @GetAxiora（已发币（CA 已公布）的 AI 助手工具，属基础设施且非未开盘）, @crypto_ninjas（新闻媒体号，仅报道 CAS20 等标准，非项目方）, @blupryntco（合规区块链基础设施公司，非极早期打新项目）, @SpringX_Finance（已运行的 Monad 生态收益协议，非极早期打新）, @miningchamp（PoW 矿池聚合分析平台，属基础设施非打新）, @perptools（已上线的 perp DEX，非极早期打新）, @LayerZero_Labs（LayerZero官方主账号，ZRO已发币上线且属成熟跨链基础设施，仅发增持公告，非极早期打新。）, @folio_market（已上线Folio MCP与F-Pool产品的代币化股票平台，waitlist已关闭，无代币mint/预售，非极早期打新。）, @caleb_banister（LayerZero Labs联合创始人个人号，推文为闲聊，非项目官号打新。）, @arilitan（前LayerZero COO个人号，推文极少且无项目预告，非官号打新。）, @hydration_net（Polkadot生态成熟DeFi协议Hydration官号，已发币上线并正在处理漏洞事件，非极早期打新。）, @amiasmg（QED Investors合伙人个人号，推文为行业随笔，非项目官号打新。）, @QEDInvestors（QED Investors风投机构官号，发布Fintech/监管观点与报告，非打新项目。）, @WecanGroupSwiss（Wecan为2014年成立的RegTech合规公司，$WECAN早已上线交易，非极早期打新。）, @Bakxys（LayerZero Labs CBO Simon Baksys个人号，发公司ATLAS进展，非极早期打新官号。）, @blakecduncan（Alchemy从业者个人号，推文为量子抗性/监管观点，非项目官号打新。）, @LoopScale（Solana 上已上线运营的订单簿借贷协议，属成熟项目，无新发币/预售窗口。）, @KuCoinFutures（交易所合约业务官号，只发行情播报与交易活动，非打新标的。）, @HalseyHuth（个人创始人号（Moonpay/PayBox），非项目官号，也没有发行预告。）, @PayBox（AI Agent 钱包产品已上线（iOS/Android/Web），但未见代币发行或预售钟点，并非极早期打新项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2961)：ufNext=2599, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
