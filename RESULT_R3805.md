# RESULT R3805

- 时间：2027-01-01 15:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 123（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 107.427 -> 107.405 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1161 -> 1211 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=18 nonNft=17 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=32)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2997364)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @conesdotfun（零推文、无官网、无任何预告，仅 Discord alpha-1 出现，信息不足。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号，处于封闭测试与预TGE空投阶段，代币未上线且仍可参与。）, @InkBoundsNft（官方NFT新号但零推文，只有简介，无mint或参与信息，暂列观察。）
- reject (22): @LunariansX（戏仿/叙事类账号，无代币、无 mint 或预售机制，非打新项目。）, @Leanboysol（已上主网并发币（pump 合约），属已上线老项目，非极早期。）, @GeneralWeigs（个人 KOL 号，内容为 NFT 收藏与转推，非项目官号。）, @Digtownxyz（浏览器挖矿游戏，已发币并上线 DEX，属游戏类且已上线。）, @CryptoProwess（个人创作者号，讨论 CC0/铭文理念，无自有打新项目。）, @CryptoRunnersGG（浏览器放置 RPG 游戏，官号明确无 NFT 无代币，属游戏类不收。）, @drylinemix（个人艺术家号，内容为 NFT 创作与日常，非项目官号。）, @alexandrafted（个人 KOL/网红号，内容为生活与推广，非项目官号。）, @dougen_btc（Ordinals 收藏者个人号，内容为收藏与转推，非项目官号。）, @Treggs6（个人KOL号谈论CAS20/Launch to Seed，非项目官方号，无自身可参与的早期发行。）, @sonsofsatoshi0（Sons of Satoshi为既有Bitcoin Ordinals项目，非早期未发行，且无新mint/预售。）, @BOCCHI_GDL（日本偶像团体官号，发布演出与票务信息，非加密项目。）, @TheAntAcademy（NFT教育/社群项目，成立较早，非极早期发行，无本轮mint或预售。）, @EudemoniaCC（OKX员工个人号，发布XLayer/OKX DEX内容，非项目官方号。）, @Astraluna66（中文加密KOL/占卜师个人号，非项目官方号，无mint或预售。）, @liuxiaolin（近乎空号，仅一条working，无项目定位与任何参与信息。）, @DennisFurrer（个人builder发布PvP perps产品构想，属perp类硬排除，且非项目官方号。）, @EMPEROR158519（个人 TapeOut 生态建设者/KOL 账号，非项目官号，Fusebox/TapeTape 已上线且无早期打新入口。）, @xing8047（个人粉丝/KOL 号，内容以转发和感想为主，无项目官方预告或参与入口。）, @misaENFP（OKX 品牌经理个人 KOL 号，发布交易所活动与生活内容，非独立新项目官号。）, @0x_in4nn（个人社区推广号，仅转发并宣传 $BEM/TapeOut 相关内容，无项目官方新预告。）, @HausHoppe（个人比特币艺术家/开发者账号，OrdpoolSpace 等为既有工具，非极早期可参与的打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3806)：ufNext=1211, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
