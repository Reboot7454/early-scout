# RESULT R3141

- 时间：2026-12-18 13:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 133.749 -> 133.594 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2248 -> 2298 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=30 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=425, bytes=2922205)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @apeitwallet（2019年老钱包品牌，新推Launchpad且presale宣称live，但主体非极早期、未见具体预售钟点，先观察。）
- reject (29): @ClawdCrab（$CLAWD 已上线 MEXC 并持续发币后营销，属已发币项目而非极早期可参与打新。）, @z0tho（个人开发者账号，非项目官号，按规则个人号不收。）, @try_quotai（$QUOTA 已发币并已开始链上分红与回购销毁，属已上线项目。）, @nftsupply（零推文、无官网、无任何项目定位或预告，无法确认是项目官号。）, @boboboro_roboto（0 推文、无官网、无项目定位，仅 Discord 捕获，无法确认项目。）, @orisondev（0 推文、无任何预告或定位，仅 Discord 捕获，无法确认项目。）, @MazeOfGains（已上线运营的游戏项目（Onchain Heroes 生态），按规则游戏不收。）, @SlaterHeil（个人账号，非项目官号，按规则个人号不收。）, @jsmarr（个人账号（Anthropic 工程师），非加密项目官号，不收。）, @SuperteamSG（Solana 生态社区/黑客松组织号，非打新项目官号。）, @RamsesExchange（2022年已上线的多链成熟 DEX，有代币与链上交易数据，非极早期新项目。）, @perptools（2024年已上线perp DEX，已登陆LayerZero Atlas并运营Season 2，非极早期。）, @crypto_ninjas（加密新闻媒体号，内容为安全事件与行情报道，非项目方且无早期参与机会。）, @flarememecoins（Flare链上数据追踪/文章号，属分析媒体而非项目官方打新，无参与窗口。）, @ApyPulsePro（DeFi收益/链上数据长文号，属研究媒体，非极早期项目方。）, @DogiDrc20（2023年已发的首个DRC-20老项目，代币在二级市场交易，非极早期。）, @DEFADE_（Solana/Elysium代币扫描与信号工具，已运营两周以上，属基础设施而非新发射项目。）, @SoftSyncAI（Web2 AI CRM SaaS已在Product Hunt上线，非加密项目也无mint参与。）, @FlareDevHub（Flare官方开发者基础设施账号，内容为FCC测试网/主网上线与开发者文档，非打新。）, @Firelightfi（Flare 上已上线的保护层/质押协议，stXRP 已有 44M FXRP 规模与 APR 数据，属成熟运行项目而非极早期新标的。）, @conduitxyz（企业级区块链基础设施/Sequencer 服务商，2022 年至今的老牌基础设施，按规则基础设施不收。）, @envio_indexer（链上索引/API 基础设施（HyperIndex、HyperSync），非打新或发射台项目，按基础设施不收。）, @Icebergdotcash（已发币（$ICE）并运行中的去中心化 prop firm，有持续回购与出金记录，属已上线项目非极早期。）, @celinehaverstad（个人号（SoftSyncAI 联合创始人），项目为 AI CRM 而非加密打新，个人号不收。）, @vorexa55（个人 KOL/接单号，内容为 @TapeOutWorld 推广及「卖浏览量」广告，无官号确认的挖矿/发射入口。）, @mempoolsurfer（个人开发者号，发布自建 hyperdrive 编译器（Solidity→Starknet）与 boop.it，无官方发射/参与机制。）, @xing8047（个人中文号，内容为无关社会话题与 TapeOut 游戏拉人返佣招募，非项目官号也无官方发射信息。）, @EMPEROR158519（个人社区成员号转述 Tape/BEM 动态，明确「还没有 launch date」，且非项目官方号，不满足官号+极早期可参与两条。）, @xlayer（58 关注、0 推文的空壳账号，无任何官方身份或项目信息，仅被第三方 WatchLink 提到。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3142)：ufNext=2298, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
