# RESULT R3411

- 时间：2026-12-24 05:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 115.631 -> 115.628 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 163 -> 213 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=71 nonNft=69 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=387, bytes=2927667)

## 新收录 (1 张)

- ultramint-xyz｜Ultramint｜@ultramint_xyz｜打新｜focus:false｜links.x=https://x.com/ultramint_xyz｜官号处于极早期，Season 0 和 FP 积分已开放、Beta 主网可参与，项目在 Base 上做预测市场，且拿到 a16z frontier 和 Lemniscap 背书。

## 观察 / 拒绝

- watch (0): 无
- reject (29): @galdayan1895（AI 公司 Dial 的创始人个人号，内容是 AI 代理打电话的功能演示，无代币、mint 或参与入口。）, @lodhb（TX Ventures 的风投合伙人个人号，只讨论 fintech 与跨境支付，不是任何项目的官方号。）, @Zexo_hype（这是搬运和刷量的 KOL 个人号，只是帮 TapeOut、MossAI 做社区宣传，不是项目官方号。）, @ValloAmerica（个人创作者号自建 NFT 市场分析工具，已进入公测，没有代币或 mint，属于个人号与工具类。）, @cryptonft00（这是 NFT 收藏者和 KOL 的个人号，内容是在评价 @Sector_444，并非项目官方号。）, @AbyssOfGains（链游项目，$AOG 已在 pump.fun 发币上线，属于游戏和已发币项目，按规则不收录。）, @flowstated（这是设计师的个人号，展示 @bot 的 AI 界面设计，没有代币或打新线索。）, @Madcrypto28（这是 NFT 艺术家兼创始人的个人号，讨论 art 与生活内容，没有处于极早期的可参与打新机会。）, @MetaSamii（这是软文式个人博主号，持续发 RollerCoin 推荐链接，属于推广返佣，并非官方号打新线索。）, @obscuravpn（成熟商用隐私VPN服务，已上线多年，非加密极早期打新项目。）, @DAMM_Capital（量化DeFi资管机构，已上线Morpho与ARGt，属成熟DeFi非极早期。）, @Auto_Router（AI模型路由基础设施，已上线商用，非加密极早期打新。）, @Testnetly（测试网聚合平台，已运营多年并提供指南，非极早期可参与项目。）, @ZKGraph（代币已在Solana/Starknet上线并锁仓，非极早期未开盘项目。）, @nadoHQ（Kraken团队背景的永续交易所，已成熟运营并有交易赛，非早期。）, @retoswap（门罗币P2P多签DEX已长期运营并发布维护更新，非极早期。）, @tydroHQ（Aave驱动的借贷市场TVL已达十亿美元并接入Kraken Pro，成熟项目。）, @mailcow_email（十年开源邮件服务器项目，非加密打新，且已成熟。）, @DenariaFinance（永续合约交易应用已上线并持续办活动，非极早期项目。）, @heypcbai（AI PCB/硬件设计平台，无代币、无mint或预售，与加密打新无关）, @OndoPerps（Ondo旗下已上线的股票/加密永续产品，非极早期且无mint）, @ProprXYZ（已运营的永续/预测市场prop firm，无代币mint，非早期）, @starkfiapp（开源Starknet DeFi CLI/Agent工具，无代币mint或空投预告）, @SOCKETProtocol（老牌跨链路由协议(2021)，已成熟运营，非极早期打新）, @mayan（成熟跨链swap协议(2022)，非极早期，无代币打新线索）, @TacBuild（TON EVM链TAC，已有$TAC代币并发生桥安全事件，非极早期）, @JMP_chat（JMP电话号/通信服务，非加密项目，无代币或打新）, @forexus（Rarible社区经理个人号，推广已发NFT项目PrimalApes，非新项目）, @BEROHOST（德国传统主机/服务器商，非加密项目，无代币事件）
- 404/失效 (1): @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3412)：ufNext=213, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
