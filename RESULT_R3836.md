# RESULT R3836

- 时间：2027-01-02 06:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 104.581 -> 104.573 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2711 -> 2761 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=384, bytes=3002178)

## 新收录 (3 张)

- openalmondhq｜Open Almond｜@OpenAlmondHQ｜打新｜focus:false｜links.x=https://x.com/OpenAlmondHQ｜这是极早期项目官方账号：tw=1、fwing=23、有独立官网和 AI 推理交易层定位；它被 alpha-1 捕获，属于仍可参与的早期官号。
- q512coin｜Q512｜@Q512coin｜挖矿｜focus:false｜links.x=https://x.com/Q512coin｜这是极早期后量子 PoW 币的官方账号；项目于 2026-12-04 公平启动、零预挖，CPU 现在仍可挖矿参与。
- xchangeokx｜XChange｜@XChangeOKX｜台子/Meme｜focus:false｜links.x=https://x.com/XChangeOKX｜官号半月前创建、仅2条推文，X Layer 上的发射台刚从今日上线并公布 CA，属极早期且仍可参与，按发射台收录。

## 观察 / 拒绝

- watch (3): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该账号是项目官方账号，Pre-TGE 空投 Season 1 仍在进行，TGE 定于 2027 年第一季度，闭测仍可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 X Layer 上极早期发射台的官方账号；发射台已上主网并可立即使用，每次发射都需要后量子双重签名许可。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 官方 L2 账号，主网明确未上线、测试网与硬分叉进行中，仍属极早期且可参与测试网/交互。）
- reject (28): @Mcpee_xr（这个账号的个人号以音乐和生活随想为主，没有项目定位也没有预告，不属于打新标的。）, @kus_inaa（这个账号是 NFT 收藏 KOL 的个人号，它提到的 Doo Doo mint 来自第三方信息，因此不为其建立新卡。）, @NPC_68（这个账号是空投和分析类 KOL，内容为对 @metricxyz 等第三方项目的估值研究，非项目官号。）, @lone13z（这个账号记录个人 AI 副业，内容包括抖音小游戏和短剧，与加密打新无关。）, @AgentDrop（这个账号没有简介、没有官网、0 条推文，无法确认它是项目官方账号，也没有任何可参与线索。）, @0xNakita（这个账号是 Social Mining 参与者的个人号，主要发布咖啡和写作心得，不是项目官方账号。）, @MKrupper13630（这个账号是 NanoClaw_AI 创始工程师的个人号，发布开源 Agent Office 作品，属于个人号，且没有代币或 mint。）, @nftpricefloor（这个账号是 NFT 数据聚合平台官方号，项目已成熟并运营多年，近期只是网站改版，不属于极早期打新。）, @jicapal（这个账号是 jica 的个人号，发布模型和模型社区相关内容，没有项目预售或打新线索。）, @leftclickbuynft（由创始人的个人艺术家账号运营，已持续运营多年；免费领取已是第 12 期，属于长期艺术 IP，并非极早期打新项目。）, @Treggs6（此为个人账号兼 KOL（Seedplex_io 联创），内容多为观点评论，没有项目官方发行信息。）, @DogiDrc20（$DOGI 是 2023 年 3 月首发的 DRC20 老币，已有 1.1 万以上持有者，属于已上线老项目。）, @amiasmg（该账号是 QED Investors 合伙人 Amias 的个人账号，内容属于 VC 个人观点，并非项目官方账号。）, @kaleidoswap（KaleidoSwap 是已在主网上线的比特币 RGB 工具，提供开源钱包和扩展；没有代币发行或可参与的空投。）, @QEDInvestors（该账号是 fintech 风险投资机构的官方账号，发布行业报告与组合公司动态，不是打新项目。）, @LiquidiumFi（Liquidium 已是成熟的比特币或以太坊借贷协议；2026 年借贷额达到 583 万美元，属于已运营的老项目。）, @Bakxys（LayerZero Labs 高管的个人号，只发观点与站台内容，非项目官号也无参与窗口。）, @sonsofsatoshi0（2024 年起的 Bitcoin Ordinals 老项目，最新推文已是数月前的宣传图，无新 mint 也无参与窗口。）, @LayerZero_Labs（成熟机构金库号，仅发 ZRO 增持公告，代币已长期上线，不属极早期打新。）, @blakecduncan（Alchemy 工程师个人号，只谈个人观点与基础设施进展，非项目官号。）, @LoopScale（3.6 万粉的成熟链上信贷协议，推文均为已上线产品与金库运营，非极早期打新。）, @HalseyHuth（PayBox 创始成员个人号，发个人经历与观点，非项目官号。）, @PayBox（4.5 万粉的已上线产品（AI agent 钱包），运行已久且无新代币发行，非极早期。）, @kleffew94（Coinbase 前员工个人号，只发 agent 交互设计观点，非项目官号。）, @caleb_banister（LayerZero 联合创始人个人号，仅玩梗短帖，非项目官号也无发行线索。）, @arilitan（LayerZero 前 COO 个人号，仅 2 条原创且无项目/打新信息。）, @omniriskio（AI 风险情报分析号，推文均为泛行情警句，无代币/mint 或任何早期参与入口。）, @iruletrenches（交易员个人 KOL 号，发 Solana meme 情绪与交易所评论，非项目官号、无打新标的。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3837)：ufNext=2761, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
