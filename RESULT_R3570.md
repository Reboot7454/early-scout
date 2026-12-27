# RESULT R3570

- 时间：2026-12-27 15:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.917 -> 112.917 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1879 -> 1929 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2983596)

## 新收录 (2 张)

- unxdotzone｜Undernet eXiles (UNX)｜@unxdotzone｜打新｜focus:false｜links.x=https://x.com/unxdotzone｜官号已开放 UNX 申请与白名单，1,221 个角色在 Ink 链免费 mint，仍可参与。
- inkersfun｜Inkers｜@inkersfun｜台子/Meme｜focus:false｜links.x=https://x.com/inkersfun｜Ink 链发射台官号宣布 launching soon 并开放 waitlist，极早期可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号宣布 testnet 已开放可创建代币，仍可参与。）
- reject (31): @FardeemM（个人号发 AI/agent 思考与日常分享，不是项目官号，也没有任何发射或 mint 信息。）, @vitorialima_42（Notion 员工个人号，内容是行业/公司分享与评论，不是项目官号。）, @Cyberzks（中文 KOL 号，解读 RGB 资产（WIZ、PPRGB），属媒体/投研解读，不是项目官号，也非早期可参与。）, @FanAccountPyon（粉丝自建号，非官方账号；对应 Solana 代币已发币上线并上 DexScreener。）, @01Resolved（已上线的基本面数据产品（Chrome 插件、CoinGecko 集成），属基础设施/数据服务，非极早期打新。）, @VanishNetwork_（$VANISH 已正式上线并给出 CA、成交量 10 万美元，发射台已全开放，属已发币上线项目。）, @catcursormeme（官号已宣布 live on Solana 并上 DexScreener、给出 pump CA，已发币上线。）, @therealturch（Stripe 加密卡业务负责人个人号，推文为餐厅清单与日常，非项目官号。）, @paskywallet（已发币上线（CA 已公布）且为钱包产品，非极早期打新。）, @amiasmg（QED 投资人个人号，无项目打新信息。）, @Tokenized99（Pi 挖矿 KOL 号，推广多款手机挖矿 App，非项目官号。）, @unseendotmoney（已上线运营四周、有交易量与代币销毁，属已发币老项目。）, @QEDInvestors（传统 fintech VC 机构号，无打新内容。）, @EaglyFi（Hyperliquid 上的 prop firm 产品，已上线运营，非极早期打新。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号。）, @voutwallet（RGB 钱包产品，已上线运营，非极早期打新。）, @epayelysium（$EPAY 已迁移上线 Uniswap v4 并交易，属已发币项目。）, @LayerZero_Labs（LayerZero 官方实体号，ZRO 已发币上线，属老项目，不满足极早期仍可参与。）, @blakecduncan（Alchemy 工程师个人号，只讲技术和智能账户，无项目官号与可参与额度。）, @LoopScale（Loopscale 已上线运营的借贷协议，3.6 万粉丝，属成熟项目非极早期。）, @HalseyHuth（Moonpay、PayBox 任职者个人号，只讨论 x402、MCP，无官方发行。）, @PayBox（PayBox 已上线多端产品，4.5 万粉丝，属成熟项目且不是打新。）, @kleffew94（x402 论文作者、Coinbase 前员工个人号，无项目发行与可参与线索。）, @caleb_banister（LayerZero 联合创始人个人号，LayerZero 已发币多年，无新发行可参与。）, @arilitan（LayerZero 前 COO 个人号，仅 2 条原创，无项目发行可参与。）, @omniriskio（OmniRisk 是链上风险情报工具，已运营且非打新项目，最新更新停留在 6 月。）, @mboilyETH（比特币生成艺术家个人号，DMT-CENT 拍卖已结束，属个人与艺术号非打新。）, @Arietoshi（这是 Bitcoin Ordinals 艺术家的个人账号，运营 Ordskul 666 1/1 与 Shielded DigiGolds 999 等较早系列；推文仅为圣诞抽奖和收尾进度更新，没有提到 mint、白名单或 free mint 等预告，也没有可以参与的窗口。）, @SIMANLABS（这是一家提供跨链孵化、流动性、营销与资产管理的服务公司；推文都是祝贺别人和 10 USDT 抽奖，自身没有代币发行或预售计划，因此不是极早期打新标的。）, @KLXS1319（这是一个个人 KOL 账号，内容主要是国学易经、八字命理，并夹带 #TapeOut 社区宣传；没有项目官方的发行信息，也没有可参与的 mint 窗口。）, @BruceBlue（这是 TapeOut 社区基金会负责人的个人账号，日更 GMGM、BEM 奖励和 AI 长文；BEM 已经流通，社区已运行 134 天，属于已运行项目，也没有新的 mint 或预售窗口，因此不是项目官方发行号。）
- 404/失效 (2): @marygooneratne, @Bloxbroke
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3571)：ufNext=1929, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
