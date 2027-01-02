# RESULT R3842

- 时间：2027-01-02 09:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 104.217 -> 104.204 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3011 -> 3061 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2994764)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @AgentDrop（空壳账号：0 推文、无官网、无项目定位，无法确认是项目官号，暂列观察）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方账号仍在预 TGE 阶段，官方空投 Season 1 与封闭测试均开放参与，TGE 定于 2027 Q1。）, @GIWA_by_Upbit（Upbit 旗下 GIWA 链官号，主网未上线，但无具体 mint/发行预告，暂列观察）, @Arietoshi（Ordinals 艺术家兼 Ordskul 创始账号仍在完成 Ordskul 创作并推进 DigiGolds 的应用场景，但官方账号未发任何 mint 或白名单预告，暂列观察。）
- reject (30): @KazzYuzaNFT（个人交易与 Alpha 分享号，点评他人项目 mint，非项目官号）, @kus_inaa（NFT 收藏者/主持个人号，仅转述他人项目 mint，非项目官号）, @NPC_68（空投/链上分析 KOL 号，内容为对 @metricxyz 等第三方项目的估值分析）, @lone13z（中文个人号，记录 AI 副业/抖音小游戏，已声明币圈退坑，与打新无关）, @oslopraiz（NFT 玩家个人号，内容为日常闲聊与转发他人项目，非项目官号）, @Twinspalace（WL 猎人/信息搬运个人号，发布他人项目白名单，非项目官号）, @ATLASDegens（Ink 链 NFT 项目，2026-10 已开盘并售罄，属已上线老项目）, @jicapal（个人号，原创推文仅 2 条日常感想，无项目定位与发行信息）, @pinkpillco（市场文化媒体号，仅品牌年度更新，无 mint/发币预告）, @Treggs6（本人为 Seedplex 相关从业者的个人号，不是项目官方账号，按规则不收录。）, @DogiDrc20（$DOGI 是 2023 年 3 月公平铸造上线的老 DRC20 项目，已有上万持币者且持续交易，不属于极早期。）, @tardotfun（官号虽极新，但 $TAR 已公布 CA，并上线 DEX、付费 DEX Screener，属已发币上线，不是仍处打新期的项目。）, @amiasmg（QED Investors 合伙人的个人账号，属于投资人的个人言论，不是项目官方账号。）, @kaleidoswap（这是已在主网上线并开源的 BTC/RGB 兑换工具基础设施，没有代币、mint 或空投等可参与打新动作。）, @QEDInvestors（QED Investors 是风险投资机构的官方账号，不是项目发行方，按规则不收录机构账号。）, @LiquidiumFi（Liquidium 已在比特币链上成熟运营的跨链借贷协议，2026 年借贷量已达 $5.83M，属老项目而非极早期。）, @Bakxys（LayerZero Labs CBO 的个人账号，个人言论而不是项目官方发布，按规则不收录。）, @sonsofsatoshi0（这是 2024 年 Ordinals 合集项目，最后一次更新在 2026 年 6 月，已经发行上线，属于已停更的老项目。）, @LayerZero_Labs（LayerZero 官方机构号，已发币上线，非极早期打新项目）, @blakecduncan（个人号，Alchemy 工程师，非项目官号）, @LoopScale（已上线运营的借贷协议，非极早期项目）, @HalseyHuth（个人号，PayBox 团队成员，非项目官号）, @PayBox（已上线运营的 AI 钱包产品，非极早期打新）, @kleffew94（个人号，x402 作者，非项目官号）, @caleb_banister（个人号，LayerZero 联合创始人，非项目官号）, @arilitan（个人号，前 LayerZero COO，非项目官号）, @omniriskio（AI 风险情报分析号，非打新项目，且无发行预告）, @0xweb3_ti（该账号是 Tape 生态个人建设者账号，主要推广已发币的 $BEM 和早已上线的 TapeOut，没有新项目的 mint 或预售窗口。）, @mboilyETH（该账号是个人比特币生成艺术账号，DMT-CENT 的拍卖和开箱均已完成，没有新的 mint 或可参与窗口。）, @ryanzarick（LayerZero 联合创始人兼 CTO 的个人账号；LayerZero ATLAS 与 Zero 已上线，没有早期 mint、白名单或参与机会。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3843)：ufNext=3061, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
