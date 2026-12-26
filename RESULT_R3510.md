# RESULT R3510

- 时间：2026-12-26 09:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.179 -> 114.172 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1996 -> 2046 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=420, bytes=2997676)

## 新收录 (4 张)

- keyroomtech｜Keyroom｜@keyroomtech｜打新｜focus:false｜links.x=https://x.com/keyroomtech｜Ink链极早期项目官号，waitlist开放且官号确认即将上线（21:00 UTC），仍可参与。
- overpourink｜Overpour｜@overpourInk｜打新｜focus:false｜links.x=https://x.com/overpourInk｜Ink链极早期官号，tw仅2条、fwing4，发布预告视频/图片，符合极早期官号预告必收。
- aismc-20｜AISMC (AISMC-20)｜@aismc_20｜挖矿｜focus:false｜links.x=https://x.com/aismc_20｜AISMC-20 是 Solana 上 AI 挖矿发射台（12-25 才建号），用 Claude Code/Codex 订阅即可挖 $AISMC，也能自建挖矿池发币；项目尚处极早期，仍可参与
- mefta｜MEFTA / TapeMind｜@mefta_｜Tape/电路｜focus:false｜links.x=https://x.com/mefta_｜TapeOut 生态原生项目官号，自研 TapeMind 电路系统已上线原型并对开发者/用户开放参与，属 Tape/电路 极早期可参与项目。

## 观察 / 拒绝

- watch (0): 无
- reject (30): @yugenioo（个人KOL号，仅发NFT市场观点与数据，无项目方预告或可参与打新。）, @Mahoragapolymat（个人开发者号，仅转推与零散感想，无项目方打新预告。）, @wslhca（个人NFT收藏号，仅转发他人项目白名单/邀请，非项目官号。）, @astra_hood（Robinhood Chain上NFT已mint上线，属已发币/已上线老项目，非极早期。）, @Twoinklock（$TWO代币已上线并公布合约地址，属已发币上线项目，非极早期。）, @0xAvii1（个人社区经理号，仅发个人交易与闲聊，无项目方预告。）, @dilgsy（个人NFT收藏者号，仅发个人收藏与闲聊，无项目方预告。）, @kerlve（个人内容创作者号，仅转发他人项目itia genesis信息，非项目官号。）, @amiasmg（QED 投资人 Amias Moore Gerety 的个人号，只转发 fintech、AI 观点，没有项目官方预告）, @TheCryptoPills（CryptoPills 是 2021 年就已发售的成熟 NFT 项目（Micha Klein 作品，已上 Opensea/Ordinals），并非极早期可参与）, @xiaozhanyangx（TapeOut 生态开发者的个人号，内容是开发日志和日常，没有项目官号级别的新发行或 mint 预告）, @deadpouule（这是个人号（Hookit 团队），$INKAT 等代币已在 Hookit 上线；属于已发售项目运营者，并非极早期新标的）, @QEDInvestors（这是 QED 风投机构的官方号，发布 fintech 报告与行业观点，没有任何代币发行或 mint 线索）, @Zibitechfun（Solana 抗量子安全基础设施项目，$ZIBITECH 代币已公开上线交易、没有 mint/白名单等仍可参与环节，且属基础设施类另有排除）, @Bakxys（这是 LayerZero Labs CBO 的个人号，ATLAS/LayerZero 都是已上线成熟基础设施，没有早鸟参与机会）, @Rafacampos271（$DOG 社区粉丝号，$DOG 早已在 Solana/Bitcoin 上线；所谓 soon 是粉丝自制卡通游戏，游戏类不收）, @LayerZero_Labs（这是 LayerZero Labs 机构官方号（tw=2），只发布 ZRO 增持说明；ZRO 已上线多年，不是极早期可参与标的）, @blakecduncan（Alchemy 工程师个人号，仅技术讨论，无自有项目、无 mint/参与入口，非官号打新。）, @clanker_world（Clanker 已是成熟代币发射平台，主产品上线已久，仅新增 Ink 支持，不符合极早期条件。）, @LoopScale（Loopscale 是已上线运营的 Solana 借贷协议，仅发布产品更新与风控公告，非早期打新。）, @HalseyHuth（Moonpay/Paybox 成员的纯个人号，观点与转发为主，无自有项目官号发行信息。）, @PayBox（PayBox 已在 iOS/Android/桌面/网页全量上线，属成熟产品，无早期参与或 mint 窗口。）, @kleffew94（个人号（x402 共同作者），内容为观点与转推，非项目官号且无打新动作。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，无新发行或参与机会。）, @arilitan（前 LayerZero COO 个人号，多为转推，无项目发行与参与入口。）, @AnubisLayer1（Anubis Chain 已于 4 月上线主网并运行 2.8 亿笔交易，属成熟 L1，非极早期。）, @omniriskio（AI 风险情报/数据分析工具，属基础设施与行情解读类，无代币发行或早期参与安排。）, @MichaKlein1（数字艺术家 Micha Klein 的个人号，仅宣传已发行的老项目 CryptoPills/Bitcoin Pills，非新项目官号且无可参与的新发行。）, @Jova_Beta（$DOG 社区型账号，$DOG 为早已上线运行的比特币符文 meme，非极早期未开盘项目官号。）, @ThaCryptoSaiyan（加密说唱音乐人个人号，为 $DOG 社区做音乐视频宣发，属个人/KOL 号且涉及已上线老 meme。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3511)：ufNext=2046, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
