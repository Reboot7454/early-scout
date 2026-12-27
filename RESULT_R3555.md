# RESULT R3555

- 时间：2026-12-27 08:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 127（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 113.242 -> 113.238 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1129 -> 1179 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=23 nonNft=21 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=34)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2988080)

## 新收录 (2 张)

- sporesocietyeth｜Spore Society｜@SporeSocietyEth｜打新｜focus:false｜links.x=https://x.com/SporeSocietyEth｜官号自发的以太坊 2,500 个像素蘑菇免费 mint 项目，极早期（粉丝 3）并公布今晚 8PM ET 揭示，仍可在二级参与。
- xrailpad｜XRAIL｜@XRAILPAD｜台子/Meme｜focus:false｜links.x=https://x.com/XRAILPAD｜X Layer 上的极早期发射台：粉丝 62、关注中 fwing 1、推文 24 条，2026-12 新建；V2 刚上线，仍可直接发币、还可参与，属于发射台（台子/Meme）。

## 观察 / 拒绝

- watch (6): @RaccooonForge（个人开发者号推广其开源 TapeCircle/TapeGit（X Layer），无 mint 与代币，属个人号暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的极早期发射台官号，测试网已全面开放可自建代币，仍可参与。）, @clownedapecc（官号 0 推文未自己发声，仅第三方 Cryptohunter 提到 1,111 Clown Apes（BNB，价格 TBA），列观察不建卡。）, @xiaozhanyangx（TapeOut 生态个人开发者号，TapePing 为无代币 SaaS，属个人号暂无打新窗口，列观察。）, @rattlasnet（平台处公开测试网试点仍可参与，但自身 $RATTLAS 已在 pump 上线交易，暂列观察。）, @Qavvixyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Qavvi 是 Solana 抗量子签名和审计极早期项目官号，粉丝仅 1382、推文数 71；官号明确发「something coming soon for you」预告，且仍可参与（npm 工具已上线、面向 builders 征集）。）
- reject (19): @aniratachekate（个人KOL号，仅发emoji与转推，无项目官号预告或可参与打新信息。）, @realworldjohn（个人号，内容为动漫/体育闲聊，无项目官号打新预告。）, @Focusd1B（个人搜索者账号，仅转推与短链，无项目官号预告。）, @SkeleBuddies（已上线NFT合集（4,444骷髅），非极早期未开盘项目，仅发防骗公告。）, @FrizCollects（NFT创始人个人号，内容为合作抽奖与GM，非新项目官号打新预告。）, @N3M3S1S_555（艺术家个人号，内容为MallardOrder生态互动，非新项目官号打新预告。）, @Demosthenes555（MallardOrder联合创始人个人号，内容为抽奖与观点，非新项目官号打新预告。）, @salekper（仅2条转推、无原创内容，无项目官号预告，无法判断为极早期打新。）, @mas_0xx（个人社区成员号，内容为行情闲聊与pump链接，非项目官号打新预告。）, @gloamlabs（隐私基础设施/技术公司（Pleat、Raspel），属基础设施类，按规则不收。）, @2013（账号0推文、无简介、无任何项目线索，无法确认为极早期项目官号。）, @CrawlScan_（代币已在 Robinhood Chain 上线且产品运行数月，属已发币的工具基础设施，不收。）, @AgenticSportsHQ（自身 $asports 代币已在运行且主打链上永续/做空基础设施，属已上线基础设施类，不收。）, @cryptoh89269075（空投/白名单聚合类 KOL 号，只转发他人项目与合作宣发，非项目官号。）, @MeteoraEco（Meteora 官方生态号（粉丝 1.8 万、推文近 3 万、2024 年建号），属于成熟 launch 生态，并非极早期新项目。）, @Checker1crypto（这是发布抗量子、隐私 L1 排行榜与研究长帖的分析类 KOL 号，并非项目官号，自身也没有可参与的发行。）, @EMPEROR158519（这是个人分析师、社区成员号，主要转发 TapeOut 相关内容并给其他项目提反馈，并不是项目官方账号，也没有可参与的发行。）, @zakk_okx（OKX 高管、官方人员账号，发布 OKX Wallet 和 X Layer 官方动态；属于大机构个人号，并非极早期项目。）, @xing8047（这是 TapeOut 信仰者个人号，几乎全为转推、仅 1 条原创，不是项目官方账号，也没有发行或参与窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3556)：ufNext=1179, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
