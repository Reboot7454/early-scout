# RESULT R3663

- 时间：2026-12-29 14:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.36 -> 110.352 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 295 -> 345 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3048908)

## 新收录 (1 张)

- montra-agent｜Montra Agent｜@Montra_agent｜Elysium 生态｜focus:false｜links.x=https://x.com/Montra_agent｜极早期官号（tw=7、fwing=4），官号明确预告免费创建 agent 并在 Elysium 发射代币，仍可参与。

## 观察 / 拒绝

- watch (2): @runmoney_app（Base 上的跑步储蓄应用，官方活动 1/4–31 仍可参与；但没有代币或预售动作，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，测试网开放可参与，官号持续发布预告）
- reject (31): @run_terreva（官号简介已公开 pump 合约地址，$TERREVA 已发币上线，且项目为 RF 基础设施，不符合「极早期未开盘」条件。）, @jabbar2078907（个人推广号，2279 条推文中仅有 1 条原创，且只是替他人喊单，其余全是转推，不是项目官方推特。）, @CyberBu11（这是个人 NFT 收藏者和交易者账号，内容全是晒图、晒仓，没有自有项目或官方预告。）, @QuestAndTrade（这是浏览器 RPG 游戏官号，$EGGS 已于 12/29 上线并大量成交，属于已发币游戏项目，不收录。）, @HeyResearch（这是 Robinhood Chain 等链的研究和构建者情报平台，$HEY 已在流通并用于付费服务，属于已上线基础设施或数据平台。）, @playlumenfield（这是浏览器像素农场游戏官号，2.0 已上线并持续售卖外观和通行证，属游戏项目不收录。）, @farmingfungame（这是农场 MMO 游戏官号，简介明确声明没有代币、没有空投，最新帖仅为「Hi!」，也没有 media 预告，游戏类项目不收录。）, @PIEby169Pi（这是 Solana 上的 AI 基础设施代币 $PIE，合约已公开交易，可按 200+ PIE 解锁 API 等服务，属于已发币上线。）, @mumpquant（这是发布 NHL/NFL 球员数据量化预测的个人投注号，没有项目官网、代币或打新预告，不适合作为加密打新雷达的收录对象。）, @UmbraPrivacy（隐私基础设施已上线运行，非极早期打新项目）, @HODLonAnubis（已发币且市值达2000万美元，属老项目）, @RGB_Pioneers（RGB生态资讯聚合媒体号，非项目官号）, @Oringold_（个人KOL号，仅提供叙事角度，非项目官号）, @AstraCoreGlobal（钱包基础设施已运营，非极早期打新）, @HumanBehindArt（零推文无任何预告或项目信息）, @Anubis_Labs（Anubis生态孵化器/资本机构，非打新项目）, @inkbitsv4（零推文，无任何预告或项目信息）, @bittensor（知名老项目，已发币上线，非极早期）, @AuraLayer（官号已宣布 $AURA 上线并可在 Montra Markets 交易，属已发币上线项目，非极早期可参与。）, @Rocket_Swap_（成熟 DEX 产品，官号长期运营 V2/V3 流动性功能，非极早期新项目。）, @HELLOTradefun（Beta 已上线且 $HELLO 已流通，属已上线交易台子，非极早期可参与。）, @perceptroncloud（已运营的 AI 推理/Agent 云平台，有代币与活动，非极早期打新项目。）, @briann1312（个人开发者号，推文为已发币 meme 的 DEX 支付与直播喊单，非项目官号。）, @spinor_（个人 KOL 号，内容为 Hyperliquid/Elysium 观点评论，非项目官号。）, @yanzhimin1987（个人号，内容为 TapeOut 生态评论与生活感悟，非项目官号。）, @maksimmoon（个人号，内容为 DogeOS 游戏与个人互动，非项目官号。）, @playtcggo（游戏项目，Beta 已向 waitlist 发放，属游戏类，按规则不收。）, @JohnsmitMCN（中文匿名交易员个人号，内容为行情心得、量子猫评论与社会话题，无项目身份、无 mint/预售/参与入口。）, @0xOmnia（Elysium/Kinetiq 生态核心评论账号，已成熟（2.2万推、单条5万浏览），只谈生态进展，无自身 mint 或可参与早期窗口。）, @EMPEROR158519（TapeOut 社区活跃成员个人号，只发社区视频与设想提案，非项目方，也无 mint/开盘/参与入口。）, @_itzsammy（美国政治时评个人号，内容为养老、税改、社保等议题，与加密项目或打新完全无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3664)：ufNext=345, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
