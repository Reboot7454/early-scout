# RESULT R3507

- 时间：2026-12-26 08:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.203 -> 114.202 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1846 -> 1896 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=29 nonNft=27 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2992800)

## 新收录 (2 张)

- cetuscomputer｜Cetus｜@CetusComputer｜台子/Meme｜focus:false｜links.x=https://x.com/CetusComputer｜Ink 链上极早期的 post-quantum 一键发币台，官方账号刚宣布上线且仍可参与，符合早期发射台收录条件。
- vellumpad｜VellumPad｜@VellumPad｜台子/Meme｜focus:false｜links.x=https://x.com/VellumPad｜Ink 链上极早期 post-quantum 代币发射台，官方账号 12-26 刚宣布上线且仍可参与，符合早期发射台收录条件。

## 观察 / 拒绝

- watch (4): @kerlve（个人内容创作者转述 itia genesis（12-29 1pm UTC，Opensea 发射）信息，非项目官号，需等 @itia 官号自证。）, @Multisea_io（多链NFT聚合/跨链托管桥，已上线运营，非极早期打新）, @mefta_（TapeMind电路工具开发者个人号，非项目官号，无打新窗口）, @TapeDefi（TapeOut生态DeFi项目，仅waitlist无官号确认开盘时间，极早期可列观察）
- reject (28): @Joseadeoye（个人号，仅转发别人mint链接与日常吐槽，非项目官方推特。）, @Merynlo（个人号，连续参与别人免费mint并转发，不是项目方官号。）, @yugenioo（个人NFT数据分析号，无自有项目或可参与的新盘预告。）, @Mahoragapolymat（个人号，仅1条原创且为OpenSea应用推广，无自营项目。）, @wslhca（NFT收藏者个人号，内容为参与BLOCKBOND/ink20等第三方项目，非官号。）, @astra_hood（Robinhood Chain 上 NFT 项目号，但 mint 早于7月完成，现仅转发行转让抽奖，已上线非极早期。）, @FINZY_X（个人预测/内容创作者号，以推广与八卦为主，非项目官方推特。）, @0xAvii1（社区经理个人号，仅转推与讨论已发币项目，非项目官号。）, @dilgsy（BAYC 持币者/KOL 个人号，只讨论老牌 NFT，非项目官号。）, @CanaryFunds（Canary Capital 是成熟 ETF/资管机构官方账号，不属于极早期打新项目。）, @TheCryptoPills（这是 2021 年已发售的成熟 NFT 项目（Pills 与 Bitcoin Pills）的官方账号，并非极早期项目。）, @xiaozhanyangx（这是个人开发者/KOL 账号，不是独立项目官方账号，内容为 TapeOut 生态开发日志。）, @deadpouule（这是 Hookit 创始人个人账号（项目官方账号应为 @hookitfun），且 Hookit 已上线交易，不属于极早期项目官方账号。）, @Megalodon9491（这是 Canton 链 KOL/推广账号，所推 $YESSAH/$CC 已上线并产生市值，不是项目官方账号。）, @Zibitechfun（这是 Solana 抗量子安全基础设施项目，且已发币上线，属于基础设施和已上线项目，不收录。）, @hashdex（Hashdex 是成熟加密 ETF/资管机构官方账号，不属于极早期打新项目。）, @Rafacampos271（$DOG 社区粉丝自制游戏的账号，不是官方项目账号，且 $DOG 已成熟。）, @DiscoveryAlert（澳洲股票/矿业提醒服务，非加密打新项目，属股票行情类）, @J72MeDia（足球集锦剪辑个人号，与加密无关）, @MichaKlein1（数字艺术家个人号，非项目官号）, @Jova_Beta（$DOG社区KOL个人号，非项目官号）, @ThaCryptoSaiyan（加密说唱音乐人个人号，非项目官号）, @3d_punk（NFT艺术家个人号，非项目官号）, @xing8047（TapeOut生态KOL个人号，非项目官号）, @EMPEROR158519（个人KOL/社区成员号，只发 TapeOut 生态互动与抽奖内容，无自有项目或任何 mint/预售预告）, @Jiajia_OKX（OKX 品牌经理/社区大使个人运营号，以直播、抽奖与科普为主，非极早期项目亦无 mint）, @Strive（纳斯达克上市比特币财资公司($ASST)，日更分红公告，属已上线老项目/资管机构）, @dogdatabtc（DOG CITY 已上线运营的比特币数据终端/游戏，围绕已发币 $DOG，无新 mint/预售，游戏类不收）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3508)：ufNext=1896, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
