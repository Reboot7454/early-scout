# RESULT R3484

- 时间：2026-12-25 20:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.582 -> 114.575 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 696 -> 746 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=2976594)

## 新收录 (9 张)

- inkwell-trade｜InkWell｜@Inkwell_trade｜台子/Meme｜focus:false｜links.x=https://x.com/Inkwell_trade｜极早期 Ink 链交易终端官号，产品刚上线并有官网与 Trade Now 入口，尚未发币，仍可早期参与
- ovelofun｜Ovelo｜@ovelofun｜台子/Meme｜focus:false｜links.x=https://x.com/ovelofun｜Solana 上代币化股票对交易终端产品已上线，官号 12-09 新开且明确称 Token incoming、CA incoming，属于极早期官方预告。
- roastyagent｜Roasty｜@roastyagent｜台子/Meme｜focus:false｜links.x=https://x.com/roastyagent｜Base 上烤 token 的 AI agent 官号，2026-12-25 新建、仅 6 条推文，bio 称 Launch Second 且已出现 $ROASTY，属于极早期官方预告。
- agx20exchange｜AGX20｜@AGX20exchange｜打新｜focus:false｜links.x=https://x.com/AGX20exchange｜极早期 AI agent 铭文发射台，官号已确认 Base 铭文开盘与 $AGX20 上线，仍可参与
- slipsdotcash｜Slips｜@slipsdotcash｜台子/Meme｜focus:false｜links.x=https://x.com/slipsdotcash｜极早期 Solana 发射台，官号已发布产品与费用程序，仍可参与
- trygiftpad｜GiftPad｜@TryGiftPad｜台子/Meme｜focus:false｜links.x=https://x.com/TryGiftPad｜极早期 Solana 发射台，官号已上线并说明慈善费用机制，仍可参与
- curvepads｜CurvePad｜@CurvePads｜台子/Meme｜focus:false｜links.x=https://x.com/CurvePads｜极早期 Solana 发射台，官号已上线并说明回购销毁机制，仍可参与
- forkypad｜forky｜@forkypad｜台子/Meme｜focus:false｜links.x=https://x.com/forkypad｜创建仅18天、27粉4关注、官号亲发1条高互动推文（29赞）直接开放「Solana 发币即在 ETH/Base/BNB 生成原生版本」的多链 fork 发射台，仍可参与，按极早期发射台收录。
- upnexts26｜UpNext｜@upnexts26｜台子/Meme｜focus:false｜links.x=https://x.com/upnexts26｜官号自述 Solana 社交型 launchpad 并写明 Coming soon、产品为早期原型且可参与测试，符「极早期官号预告即收录（无需具体钟点）」。

## 观察 / 拒绝

- watch (3): @GiggleLearning（无推文、无简介、无官网，无法判断项目性质，暂列观察下轮重判）, @unseendotmoney（Hyperliquid 与 Elysium 生态的隐私基础设施已部署上线并销毁 5.5% 供应，但代币已流通、属于基础设施，暂列观察。）, @dokivaxyz（Elysium/Robinhood Chain 免费评分工具，官号极早期但无任何自身代币或 mint 预告，暂列观察。）
- reject (22): @0xiodotxyz（Octra 网络非托管钱包，iOS 与扩展已上线，属基础设施工具，无打新或可参与额度）, @SolguruNFT（NFT 分析师/社区经理个人号，无自有项目或打新动作）, @InkChann（Ink 链 lore 类 meme 已公布 CA 并在 Hookit 上线，属已发币上线项目）, @jellyjellyreal（Venmo 创始人成熟社交产品，App 已上线运行并分发多枚代币，属老项目非极早期）, @rira20233（个人 KOL/大使号，内容为推广与返佣码，非项目官方号）, @jelly_stamps（$STAMP 已发币并在 Meteora 建池，官号持续公布回购做市，属已发币上线）, @YumiC001（个人生活随拍账号，无项目、无预告、无打新动作）, @jonasciplickas（ScaleVC 投资人个人号，非项目官号、无任何打新信息）, @MynerBtcMine（已在 Solana/Raydium 发币并公开销售，且预告 Q4 2027 才上所，属于已经发币上线的项目，不是极早期打新。）, @MaestroBots（2021 年建号的成熟多链交易机器人，Elysium 只是接入的链，不是极早期打新项目。）, @amiasmg（QED Investors 合伙人个人号，仅发金融与 AI 评论，不是项目官方推特。）, @deadpouule（创始人个人号，宣传 hookitfun 与 Ink 生态基金，不是极早期项目官方推特。）, @QEDInvestors（2016 年建号的老牌 VC 机构号，仅发金融科技投资报告与文章，无任何打新标的。）, @clanker_world（2024 年建号的 Base 成熟发射台（3.7 万粉、5.7 万推文），属于老项目而非极早期打新。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，且非极早期可参与项目）, @Hannah_juzi（个人 KOL 交易记录与市场观察号，非项目官号）, @LayerZero_Labs（LayerZero Labs 官方号但已发币上线，非极早期可参与项目）, @Zibitechfun（Solana 后量子安全基础设施，属基础设施类，不收）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @LoopScale（已上线借贷协议，非极早期可参与项目）, @HalseyHuth（个人号（0xHalsey.eth，Moonpay 员工/投资人），推文为 AI、x402 观点与个人转发，非任何官号发新预告。）, @PayBox（已上线成熟产品（AI Agent 钱包/卡片，2024年至今、4.5万粉、iOS/Android/Web 全端），无新发行/打新可参与动作。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3485)：ufNext=746, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
