# RESULT R3794

- 时间：2027-01-01 09:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 107.906 -> 107.898 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 611 -> 661 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=3000124)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @sonsofsatoshi0（这是 Bitcoin Ordinals 叙事项目的官号，但推文只反复喊口号，没有 mint、预售、whitelist 等任何官号预告或可参与入口；已发状态不明，先观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是官方账号（fwing 仅 157，tw 225，属于早段），自己宣布 Pre-TGE 空投 Season 1 已上线、封闭 Beta 正在招募、TGE 定于 2027 Q1，仍可参与，因此符合收录条件。）
- reject (32): @gvrn_ai（Web3 企业注册与法律服务商，属于基础设施/服务且无发行或预售预告，不在打新范围。）, @BearGrizzzy（个人交易号，内容为转发 OpenSea mint 与 airdrop 链接，非项目官号。）, @GeneralWeigs（个人 NFT 收藏号，仅转发第三方 mint，非项目官方账号。）, @Digtownxyz（浏览器挖矿游戏，且已发币上线并重发新 CA，规则明确游戏及已发币项目不收。）, @ashleywolf（个人开源维护者账号，内容为开源生态与活动信息，与加密打新无关。）, @collectible（个人交易/KOL 号，内容为 Pumpfun callout 与 meme 讨论，非项目官号。）, @Phil_Holland（个人账号，内容为 Grok 与个人 iOS 小工具，非加密打新项目。）, @coleJJ3（个人 AI 创作者账号，内容为 Newtake 创作与韩文视频分享，非加密项目。）, @alexandrafted（个人 KOL 号，内容为日常与节日随笔，非项目官方推特。）, @dougen_btc（个人账号，Bitcoin Ordinals 收藏者/OrdsBot 创始人个人号，非项目官方推特。）, @lean（官号 0 条推文、无简介无官网，且 fwing=0，没有任何项目信息可供核实，无法确认它是哪个项目的官号。）, @Treggs6（这是个人账号（bio 自称在 @Seedplex_io 工作），只是评论和转发 Launch to Seed 的交易币案例，并非项目官号；而且所提到的币已经进入公开发射阶段。）, @amiasmg（这是 QED Investors 合伙人的个人账号，属于 VC 从业者言论，不是项目官方推特。）, @StarknetBro（每日一句配图、拉 TG 的 Starknet meme/互动号，不是项目官号，也没有任何发行预告。）, @mrru5s3ll（这是个人开发者的账号，发布的是 AI 工具 Gantry、Enyo、Ares 和一款名为 Emberwake 的游戏，并非加密打新项目。）, @hashdex（这是 Hashdex 的官号，Hashdex 是 2018 年就存在的加密指数 ETF 资产管理机构，属于老项目，并非早期打新。）, @QEDInvestors（这是 QED Investors 这家 fintech 风投机构的官号，发布的是行业报告和播客，并不是打新项目，已排除。）, @StarkMoustache（$STACHE 已在 @Pumpfun 上线交易一段时间（10 月至今，82 天，175 个持仓者），属于已发币的二次 meme，不是极早期仍可参与的打新。）, @Bakxys（LayerZero 首席商务官（CBO）个人号，LayerZero 与 ZRO 早已上线，不属极早期打新标的）, @LayerZero_Labs（LayerZero Labs 官方号，但项目与 ZRO 早已发币上线，仅发国库增持 $ZRO 公告，非极早期）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊基础设施技术讨论，无项目或代币预告）, @LoopScale（Solana 上的订单簿借贷协议，产品已上线，包含多金库和合作方；项目成熟，不属极早期）, @HalseyHuth（MoonPay/PayBox 相关个人号，以 AI Agent 行业评论为主，非项目官号，也无发行预告）, @PayBox（AI Agent 钱包产品已在 iOS、Android、桌面端和 Web 全面上线，并获得行业奖项；项目成熟且已发币，不再是极早期）, @kleffew94（个人号，x402 协议合作者之一，内容为 AI Agent 接口讨论，无项目首发或参与线索）, @caleb_banister（LayerZero 联合创始人个人号，ZRO 早已上线，近期多为转推和玩笑帖，无新项目预告）, @arilitan（前 LayerZero 首席运营官（COO）个人号，推文极少，多为转推，无任何项目发行或早期参与信息）, @omniriskio（AI 加密行情和风险分析内容号，无代币、mint 或预售预告，也没有可参与动作，属于资讯类账号）, @mboilyETH（个人比特币生成艺术家账号，DMT-CENT 系列已完成拍卖并按件开箱，属于已上线存量作品，没有极早期、仍可参与的新项目预告。）, @Arietoshi（个人 Ordinals 艺术家账号，Ordskul 与 DigiGolds 均为已发售的存量系列，本轮仅表示收尾剩余 1/1 并赋予旧系列 utility，没有新项目的极早期参与方式或官号 mint 预告。）, @StarknetDegenz（Starknet 社区 meme 币 $DEGENZ 的喊单/社区账号，该币已上线流通多时；其推文内容为价格与社区的讨论，不是极早期项目的官方预告。）, @ryanzarick（LayerZero 联合创始人兼 CTO 的个人号，ATLAS 与 Zero 均已正式上线且是成熟项目，其推文只是抗量子路线与版本预告，不是极早期可参与的打新。）
- 404/失效 (2): @Santa999, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3795)：ufNext=661, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
