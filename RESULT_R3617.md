# RESULT R3617

- 时间：2026-12-28 15:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 111.828 -> 111.819 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1112 -> 1162 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=33 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=2 | dsFallback=false
- docsSynced: true (candidates=427, bytes=3020181)

## 新收录 (2 张)

- rushpadio｜Rushpad｜@Rushpadio｜台子/Meme｜focus:false｜links.x=https://x.com/Rushpadio｜官号 12-28 新建、Alpha v3 刚上线，与 $RUSH 配对的发币台，费用自动挖 BTC 并回购销毁，处于极早期且仍可参与，官方推特即可收录。
- orc-id-hq｜Adar OrcFather / The Last Clan｜@orc_id_hq｜打新｜focus:false｜links.x=https://x.com/orc_id_hq｜极早期官号（仅 4 条推文、fwing=2）已有独立官网 orc.id 与 WebGPU MMORPG 实机演示视频且互动高，简介附 Solana 合约地址，按极早期官号预告规则收录。

## 观察 / 拒绝

- watch (2): @PlokETH（自称首个 ERC-417『Expectation Failed』ERC-20（亏损者由买单发 ETH），概念极早期但 0 推文、无官网/合约/参与入口，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号 20 条推文，Chikyū 测试网已开放可参与创建和交易代币）
- reject (28): @aerholdgame（本质为悬浮岛 3D 城市建造游戏（AERH 为游戏代币），按规则游戏类不收。）, @colonythegame（Solana 上的放置资源交易游戏（Colony），按规则游戏类不收。）, @1206Devisjim（个人生活号，内容为日常/足球，无任何加密项目或打新信息。）, @ace（数码影像评测个人号（YouTube 作者），内容为相机/无人机，与加密无关。）, @acegiwa（0 条推文、无简介、无官网，无法确认任何项目信息。）, @unredacted_org（501(c)(3) 非营利互联网基础设施组织（FreeSocks/数据中心），明确声明不发币，属基础设施不收。）, @SolanaVikingsIO（已发币上线：RAID 合约已公布并在 pump.fun 交易，且为 Solana 游戏，按规则不收。）, @satflow（2023 年上线的 Ordinals 交易/借贷平台，产品与代币激励均已运行，非极早期）, @Tokenized99（Pi/手机挖矿推广 KOL，推文全是邀请码返佣，不是项目官方）, @extendedapp（XTEN 已完成分发并持续回购销毁，27 个团队 Perp DEX 成熟项目，非极早期）, @ord_net（◉RD 已是运营中的 Ordinals 市场，荷兰拍等功能已上线并跑量，非极早期）, @Ordinal_io（2023 年成立的 Ordinals 平台，8 月后停止更新，非极早期）, @trygamma（2021 年成立的 BTC 发行/交易平台，成熟产品，非极早期）, @612ceros（交易所返佣 KOL，仅搬运行情与新闻，非项目官方）, @lifofifo（个人 KOL，为 ord.net 等平台站台，非项目官方发行号）, @CreatorBitcoin（个人策划的 Ordinal 应用，仅靠私信发访问码，无公开参与窗口且非极早期）, @cbspears（个人媒体/KOL 账号，非新项目官方推特，无极早期可参与发行。）, @MeteoraEco（成熟生态官号，属发射台/基础设施生态，非极早期新项目。）, @_itzsammy（个人政治言论账号，非加密项目官号，无打新线索。）, @bitcoin2themars（个人 KOL/社区账号，非 TapeOut 官方，无独立新盘发行。）, @maksimmoon（个人 Doge 生态号，DOGE MOON 为已上线游戏，个人号和游戏均不收。）, @EMPEROR158519（个人社区成员账号，非项目官号，所提 Chipet 无官方发行证据。）, @xing8047（个人 KOL/社区账号，非项目官号，无新项目发行信息。）, @0x_in4nn（个人社区/推广账号，非项目官号，无独立新盘线索。）, @BTCTerminal_（工具已上线且属基础设施，非极早期可参与新盘，CA 仅称稍后添加。）, @tenitoka_eth（个人加密分析 KOL，非项目官号，无新盘发行或参与窗口。）, @Ingalandia（个人KOL号，仅发Starknet/宏观评论，非项目官号且无打新动作。）, @AltQuickCOM（中心化交易所老平台，已上线运营多年，非极早期打新项目。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3618)：ufNext=1162, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
