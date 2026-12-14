# RESULT R2953

- 时间：2026-12-14 15:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 29.018 -> 28.855 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2199 -> 2249 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=80 nonNft=77 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=381, bytes=2843388)

## 新收录 (1 张)

- aton-network｜ATHERON｜@ATON_Network｜挖矿｜focus:false｜links.x=https://x.com/ATON_Network｜官号宣布 ATHR 预售 Wave 2 正在官网进行（$0.0020+15% 奖励），四算法 PoW 主网实验室已可查看，属极早期且仍可参与。

## 观察 / 拒绝

- watch (3): @SparklingAI（交易 App 已上线运营，官号只发了一次节日活动预热，没有代币或铸造入口。）, @MagnificenzaAI（极早期官号，但只有博客链接，没有可参与动作，继续观察。）, @TheSuitedApes（官号仅公布 Mutant Litepaper 与解谜活动，尚未给出明确的 mint 或白名单参与入口，且项目自 2024 年已有系列，暂列观察。）
- reject (29): @alexmichael（个人号，主要转发和闲聊，非项目官号，也没有任何打新预告。）, @UpscaleTrade（Web3 prop firm 已成熟运营，属老项目，没有打新动作。）, @blynt_ai（语音模型公司的融资公告，属于非加密基础设施，没有代币或铸造参与入口。）, @Curiumai（已出 stealth、完成 900 万美元种子轮融资的 AI 营销产品，没有加密打新属性。）, @jumpaheadai（零推文的中小企业技术赋能平台，没有任何官方预告，也没有可参与内容。）, @trytalp（AI 模拟人类意图的早期公司，没有代币或铸造动作，只有产品介绍推文。）, @teton_ai（养老医疗 AI 硬件公司，已到 Series A 并长期运营，无打新属性。）, @0xKreko（个人 alpha/NFT 策展 KOL 账号，非项目官方号，不符合收录主体要求。）, @hypurrworld（Hypurr 生态的 3D 多人游戏世界，Hypurr 山已上线、扑克房 beta 也即将上线，属于游戏类且不是打新。）, @OrdiLinkTrade（$ORDILINK 已发币并有回购销毁，主网产品与文档已上线，不属于极早期可参与的打新。）, @exoticdotxyz（DeepSeek pre-IPO 等股票类市场已在 app 上线可交易，属于已上线交易平台，并非极早期打新。）, @crypto_ninjas（这是研究型新闻媒体，只是报道 CAS20 等标准，不是项目官号。）, @perptools（这是 DEXTools 旗下成熟 perp DEX，产品早已上线运营，不是极早期项目。）, @blupryntco（这是合规区块链基础设施公司，Explorer 已与 Binance、Dinari 合作上线，不属于极早期可参与项目。）, @tradeparagon（Power Perps、股指 perp 等已在 Hyperliquid 上线可交易，属已上线产品而非极早期打新。）, @OpenPayTeam（Pi 生态钱包已完整上线运营，3000+ 推文、老项目，不属于极早期打新。）, @Outcomexyz（Hyperliquid 预测市场已上线成熟运行，账号体量大且产品完善，非极早期可参与打新。）, @NoosProtocol（NOOS 代币已流通并有排放、销毁与节点机制，属已上线老项目，非极早期。）, @entropyIO（交易平台已上线多市场并完成 1400 万美元融资，产品成熟非极早期。）, @Borsa_HL（Hyperliquid 现货与永续前端终端已上线运营，属成熟工具类项目。）, @folio_market（候补名单已关闭且产品陆续上线进入私测，非仍可参与的极早期阶段。）, @IntelTrade（Hyperliquid 数据情报终端已进入私测并需邀请码，非打新类早期机会。）, @HyperliquidR（属 Hyperliquid 研究/媒体号，非项目发射或可参与打新，不予收录。）, @hydration_net（老牌 DeFi 协议且近期遭攻击处理中，非极早期打新项目。）, @Spiko_finance（受监管基金代币化产品规模成熟（32.5 亿美元 AUM），非极早期打新。）, @WecanGroupSwiss（2014 年老项目且代币已在交易所流通，非极早期可参与打新。）, @KuCoinFutures（2019 年上线的大型交易所合约业务官号，只发布行情与竞赛内容，不属于极早期可参与的打新项目。）, @WeAreTellor（2019 年就存在的去中心化预言机老项目，代币早已流通，不符合极早期仍在参与阶段的条件。）, @blockfrost_io（Cardano 基础设施 API 服务商，且官方已宣布关停并迁移，属于老项目退出，不是可参与的打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2954)：ufNext=2249, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
