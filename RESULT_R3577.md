# RESULT R3577

- 时间：2026-12-27 19:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.747 -> 112.741 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2229 -> 2279 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=398, bytes=2975092)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态模块化代币发射台刚全面开放测试网，可创建并交易代币，极早期且仍可参与。）, @fliqgg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期 NFT 发射台官号（成立 2026-11）自曝「白名单开放」且价格曲线今日启动，仍可参与。）
- reject (32): @frostdio（个人创作者号，仅 1 条原创「all roads lead back to solana」，无项目、无代币、无任何 mint/白名单预告。）, @HopefulofNFTs（NFT/Ordinals 内容型 KOL 号，只有 GM 与行情闲聊，非项目官方，无任何打新动作。）, @Transformer_gg（已上线的社媒网红投放平台（Shutterstock 创始人），属工具/基础设施类，无代币与 mint 计划。）, @Prius633372（NFT 圈个人号/CM，只转述他人项目（如 @BARK_RH free mint）与抽 GTD，非项目官方。）, @Topic_0x（NFT 个人号/Collab Manager，仅做 GTD 抽奖与日常吐槽，非项目官方。）, @LQDmanzana（LQDM 平台代币已发行上线，官号近期只做合规科普与投票，属已发币项目，非极早期。）, @mcquonalds（$MCQ 已在 Sentry 发射台上线约 100 天，官号做 meme/NFT 运营，属已发币项目。）, @Im0x24（NFT Alpha Caller/研究者个人号，为他人项目发 GTD 抽奖，非项目官方。）, @RemiDaking（NFT 个人号/CM，只发 gm 与点评他人已结束项目（Grimveil），非项目官方。）, @therealturch（个人号，Stripe 加密卡业务负责人，内容为餐厅清单与任职动态，非项目官方。）, @paskywallet（passkey 钱包已上线且 $Pasky 已在 pump 发币交易，属基础设施/已发币上线，非极早期可参与打新。）, @voutwallet（比特币 RGB 钱包已上线并内置发射台，属基础设施而非极早期打新项目。）, @unseendotmoney（隐私交易协议已上线、累计量 $22.44M 且已发币并销毁 5.5% 供应，已发币上线非极早期。）, @extendedapp（成熟 perp DEX，$XTEN 已发币并持续回购销毁，属老项目已上线。）, @EaglyFi（Hyperliquid 上的 prop firm 已上线运营并开积分，非代币打新且无 Elysium 具体部署。）, @epayelysium（$EPAY 已迁移并在 Uniswap v4 上线交易，已发币上线不符合极早期打新。）, @Quicknode（2017 年成立的老牌区块链开发基础设施平台，非打新项目。）, @zellic_io（安全审计与密码学服务公司，非打新/发射台项目。）, @osec_io（区块链审计公司 OtterSec，属服务/基础设施非打新项目。）, @MixBytes（2018 年老牌智能合约审计机构，无任何首发/mint 可参与性，属基础设施服务商。）, @elliptic（2013 年成立的合规链上分析公司，属合规/媒体型老号，无任何首发参与点。）, @upochtech（AI agent 链上检查点基础设施且已公布 CA（代币已发），非未开盘的极早期打新机会。）, @USDDecentralize（USDD 已是 TRON/以太/BNB 多链流通的老稳定币，TVL 行业第二，无早期参与空间。）, @Samiul730920（个人 KOL 号（简介为通用欢迎语），内容为转述 TapeOut/TAPELIQUID，非项目官号。）, @maksimmoon（个人开发者/表情包号（DOGE MOON 为游戏），游戏与个人号均在排除范围。）, @rakibmahmud2025（个人 KOL 号（Web3 Explorer/Creator），所发 ZEXVI 预售与 TAPELIQUID 均非其自有项目。）, @EMPEROR158519（个人分析/粉丝号，内容为 TapeOut 社区活动与产品点评，非项目官号。）, @xing8047（中文个人号（自述个人观点），仅 2 条原创、18 条转推，非项目官方推特。）, @Cxntury7（个人研究/分析号，只发 HYPE、MONTRA、KNTQ 观点，没有项目官号身份，也没有 mint 或预售。）, @0x_in4nn（TapeOut 生态社区宣传号，$BEM 已上线流通，不是新项目官号。）, @TokyoFuturo（$ZENI 代币已流通并持续发工资，项目已运行多月，不是极早期打新窗口。）, @Ingalandia（Starknet 生态个人评论号，谈密码学与宏观，无任何打新或参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3578)：ufNext=2279, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
