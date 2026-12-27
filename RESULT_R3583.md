# RESULT R3583

- 时间：2026-12-27 22:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.627 -> 112.623 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2529 -> 2579 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2976970)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @RaccooonForge（个人开发者号，TapeCircle/TapeGit 为开源工具，非项目官号且无打新预告。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号宣布测试网全面开放可创建/交易代币，仍可参与。）, @TapeCrewApp（TapeOut 生态小项目，官号仅请求小额投票测试，无明确打新/开盘预告，列观察。）
- reject (31): @gami_vc（个人KOL账号，非项目官方号，且无任何新项目/打新预告）, @ordrtrade（$ORDR 已发币并上线 Titan 交易所，属已上线项目，非极早期打新）, @kemkhoa（个人联合创始人账号，非 @ligmadotsh 项目官号，且无打新预告）, @dynolang（机器人编程语言极早期官号，但属非加密基础设施，无代币/打新标的）, @Airdropinsider_（空投资讯聚合KOL账号，非项目官方，只做第三方信息搬运）, @0xShvkes（个人研究型KOL，非项目官方账号）, @Eliteonchain（个人DeFi教育/研究KOL，非项目官方账号）, @Whisper__7（个人内容创作者/KOL，非项目官方账号）, @JPGRHOUISSA（个人 Ink 生态KOL，非项目官方账号）, @hyperbloomxyz（已上线 HyperEVM/Ink 流动性收益产品（WHYPE 金库），非极早期打新）, @paskywallet（自托管钱包已发币($Pasky)并持续迭代功能，属已上线产品非极早期打新。）, @satflow（Ordinals 交易市场已成熟运营并已发币($QBT)，属老项目。）, @unseendotmoney（隐私交易协议已上线并已发币、有周度交易量数据，属已上线项目。）, @extendedapp（Perp DEX 已发币($XTEN)并做回购销毁，属成熟项目。）, @ord_net（Ordinals 聚合市场已运营并展示大量成交，属成熟平台非极早期。）, @EaglyFi（Hyperliquid 上 prop firm 已上线运营并推积分活动，属已上线产品非极早期打新。）, @Ordinal_io（Ordinals 市场老项目，最新推文为 8 月，长期无更新且无打新预告。）, @epayelysium（$EPAY 已于 12-22 在 Uniswap v4 上线并自由交易，现处二级市场，非极早期仍可参与的打新标的）, @trygamma（2021 年成立的成熟 BTC NFT 发行/交易平台，无新一期发行、白名单开启或升级预告，不属极早期）, @voutwallet（2023 年即运营的 BTC RGB 钱包与工具类基础设施，无新一期打新窗口，属基础设施不收）, @OnChainnAlpha（第三方推广与抽奖号，代发他人 Free Mint 的 GTD 名额，非项目官方账号）, @lifofifo（ord.net（◉RD）创始人个人账号，产品动态由 @ord_net 官号发布，个人号不收）, @CreatorBitcoin（2023 年 Ordinals 老项目 Creator/Ordinal 应用推广，仅以私信邀请体验，没有新一期发行或参与窗口）, @upochtech（AI Agent 基础设施，代币已发行且 bio 已公布 CA，主网产品已在运行，不属极早期可参与打新）, @MeteoraEco（成熟 Solana 发射台生态官号，推特 3 万条、成立已久，多为社区活动，无新池认购或白名单窗口）, @bitcoin2themars（中文个人 KOL 喊单 #TapeOut/$BEM，属个人号，非项目官方推特，没有自身发射计划）, @maksimmoon（DogeOS 上 DOGE MOON 游戏类构建者，游戏不收，且无新 mint、预售或白名单开放预告）, @onchainlurk（这是个人交易者与 KOL 账号，内容围绕 Bankr 生态和自己的持仓，不是项目官方推特，也没有 mint 或预售可供参与，属于个人号不收范围。）, @spockwoz（这是创始人个人账号，项目官方账号是 @corpus_protocol；当前只有 agent 租赁构想与 Season 0 练习拍卖，个人账号不收，也没有官方 mint 或预售时间点。）, @spongemochi（这是 TapeOut 生态内的个人建设者和社区推广账号，不是项目官方账号，也没有自有 mint 或可供参与的发行，属于个人号不收范围。）, @0xOmnia（这是 Kinetiq 与 Elysium 生态的个人研究员或投资人账号，不是项目官方推特；帖子是对测试网 precompiles 和回购的评论，没有 mint 或预售可供参与。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3584)：ufNext=2579, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
