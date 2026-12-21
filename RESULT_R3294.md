# RESULT R3294

- 时间：2026-12-21 18:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 46（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 121.588 -> 121.539 | spendUsdEst≈0.0440
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 547 -> 597 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=1 nonNft=1 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=11 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2895231)

## 新收录 (1 张)

- quark-id｜QuarkID｜@Quark_ID｜打新｜focus:false｜links.x=https://x.com/Quark_ID｜官号亲自发布「首次链上发行 coming soon」，极早期仍可参与，按新门槛收录

## 观察 / 拒绝

- watch (4): @pebblecityworld（官号 0 推文且无官网，无任何可核实的发行线索，列观察）, @monketrade_（官号 0 推文且为新闻交易终端定位，无发行线索，列观察）, @pebblecityworld（该账号位于 INK 链，是候选的 NFT/项目号；但 0 条推文，官号从未自己发言，只有第三方捕获，按规则列入 watch，不建卡。）, @monketrade_（这是新闻交易或预测市场终端，0 条推文，官号没有自述，也没有任何铸造或发币预告，无法确认极早期活动，因此仅列入 watch。）
- reject (16): @rootbitlang（Solana 开发者语言工具，自述无官方代币，属基础设施非打新）, @hydra_ai_base（$HYDRA 已在 Base 发币并有销毁与成交量，非极早期）, @Robodata_（已有 CA 且质押/任务市场已上线，属已发币上线项目）, @tectonicxyz（2025 年建立的老项目，内容为后量子加密科普营销）, @stencil_labs（已被 @fal 收购，产品为终端/模型工具，非打新项目）, @bloklakecom（链上数据 API 工具类账号，内容为数据科普，无发行计划）, @ProprXYZ（1.9 万粉、2800 推的成熟 prop firm，做促销活动非打新）, @xlayer（官号 0 推文、无官网无简介，仅有第三方 WatchLink 提及）, @xlayer（该账号 0 推文、简介为空，是 2014 年注册的休眠占名账号，仅由第三方 WatchLink 关联到 @alephtape；官号本身没有发布任何公告或预告，并且并非项目官号。）, @rootbitlang（这是面向 Solana 的开源编程语言工具，简介明确写着「No official token」；它属于基础设施开发工具，且不是打新标的。）, @hydra_ai_base（$HYDRA 已发币上线，并已有合约和销毁交易；项目属于已运营的 Base 生态 AI 代理盘，不符合极早期收录条件。）, @Robodata_（官网已经运行，并且简介直接给出 Solana 合约 CA；代币已上线，因此不符合「极早期、仍可参与」的收录要求。）, @tectonicxyz（这是一个有 2243 个关注者、1073 条推文、2025 年初注册的成熟信息安全公司账号，内容是量子安全科普，没有发币或打新预告。）, @stencil_labs（这是软件工具公司，已宣布加入 @fal；它属于被收购的基础设施或工具方，没有打新活动。）, @bloklakecom（这是链上数据分析或 RPC 用量计费工具号，只有 11 个关注者和 4 条推文，属于基础设施类媒体内容，没有打新预告。）, @ProprXYZ（这是成熟的自营交易公司（Prop Firm），有 1.9 万关注者和 2844 条推文，已实现千万级收入的运营活动，属于老项目而非打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3295)：ufNext=597, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
