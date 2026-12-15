# RESULT R3031

- 时间：2026-12-16 06:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 11.242 -> 11.07 | spendUsdEst≈0.1550
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2982 -> 3032 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=52 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=32 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2846533)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台官号，仅 3 条推文、30 关注，发布预告视频，仍可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台官号，仅3条推文、低关注，官号发布预告视频，仍可参与。）
- reject (60): @lauradang0（个人账号发布招聘、生活类内容，无项目方预告或打新信息。）, @ibmcrypt_sol（转推型剪辑创作者个人号，无官号原创预告。）, @_b33ts（Coinbase 设计师个人号，推文为生活吐槽，无项目预告。）, @CyberRektruck（韩文个人 KOL 号，内容是行情与项目评论，非官方预告。）, @CryptoNataNata（Kraken 员工个人号，发布 AI 与个人作品，无项目打新。）, @0xTangle（Hyperliquid 生态 BD/营销个人号，日常内容无项目预告。）, @dumbnamenumbers（Facet 已是运行中的以太坊 Rollup 基础设施，非极早期打新，且无 mint 预告。）, @AndrewSchoen（NEA 合伙人宣布成立 AI 公司 AllPurposeAI，非加密打新项目。）, @0xZerah（meme 交易付费群主个人号，内容为喊单与复盘，无官方预告。）, @TreasureHeroes（代币与游戏 12-15 已上线并发 CA，属已发币游戏盘，不再收录。）, @TAVEXAMINI（已上线 Google Play 的闲置挖矿游戏，属游戏/基础设施，非极早期打新。）, @fade_capital（$FADE 代币已上线并公布 CA，属已发币项目。）, @realfi_co（稳定币收益产品已上线多链，属成熟 DeFi 项目。）, @usegivest（代币已在 PonsV3 上线并公布 CA，属已发币项目。）, @crypto_ninjas（新闻研究媒体号，非项目官号。）, @flarememecoins（Flare 链上 meme 币数据检查工具，属基础设施/数据号，非打新。）, @ereborbank（已运营的美国特许银行，非加密打新项目。）, @QuantumCats（已上线 Bitcoin NFT 系列，属老项目。）, @SaimunSiam03（个人 KOL 号，非项目官号。）, @Bitcoin_Punks_（2023 年即已上线的 Bitcoin Ordinals 10k PFP 老合集，无新 mint 或预告，不符合极早期收录。）, @bitcoinshroom（2023 年 Ordinals 铭文老项目 Bitcoin Shrooms，已上线流通多年，无新 mint 预告。）, @nomorelabs（2023 年老牌链上艺术集体，新合集 Comrades of the Hood 已推迟至明年且无 mint 价格细节，当前不可参与。）, @miex_one（2023 年即上线的加密钱包/交易 App，功能完整非极早期项目，无新币或新 mint 预告。）, @PQabelian（2022 年上线的抗量子 L1 公链，$ABEL 已在 MEXC/SuperEx 交易，成熟老项目。）, @baltexio（2025 年上线的跨链隐私兑换平台，产品已运营并有 Personal 账户落地，属基础设施老项目。）, @perptools（DEXTools 官方永续 DEX，已上线运营并接入 LayerZero ATLAS，属成熟老项目非打新。）, @MaHaDi71Dm（个人 KOL 账号，内容为转推 NFT 免费 mint 抽奖与行情分析，非项目官方账号。）, @upshift_fi（稳定币收益/信贷基础设施，已在 30+ 链上线并与 Uphold 落地产品，属成熟项目。）, @AnchorWatch（比特币托管保险与白标托管公司，商业模式成熟，非极早期打新项目。）, @lauradang0（个人营销从业者账号，无项目/代币/打新预告，非项目官号。）, @ibmcrypt_sol（纯转推无原创，KOL/剪辑号，无项目官号属性。）, @_b33ts（个人设计师账号，生活类内容，无项目打新信息。）, @CyberRektruck（韩语KOL/行情分析号，非项目官号，无自有打新。）, @CryptoNataNata（个人号，内容为AI/游戏创作，无项目打新。）, @0xTangle（个人BD/营销号，Hyperliquid评论，非项目官号。）, @dumbnamenumbers（Facet联合创始人个人号，讨论EIP-8182，非新项目官号。）, @AndrewSchoen（AllPurposeAI为AI公司非加密打新，个人VC号。）, @0xZerah（个人meme交易KOL，收费群，非项目官号。）, @TreasureHeroes（游戏项目，已发币上线，按规则游戏不收。）, @TAVEXAMINI（Google Play放置挖矿游戏，游戏类不收。）, @fade_capital（$FADE已发币上线，属已上线项目，非极早期。）, @realfi_co（稳定币收益产品已上线运行，非极早期打新。）, @usegivest（代币已发币上线（CA已公布），非极早期。）, @crypto_ninjas（新闻媒体号，纯新闻解读，按规则不收。）, @flarememecoins（Flare链上meme数据追踪/分析号，非项目官号，无打新。）, @ereborbank（美国持牌银行，非加密打新项目。）, @QuantumCats（老NFT项目，已上线交易，非极早期。）, @SaimunSiam03（个人KOL/社区布道号，非项目官号。）, @Bitcoin_Punks_（老NFT项目，已上线交易，非极早期。）, @bitcoinshroom（老Ordinals NFT项目，已上线，非极早期。）, @nomorelabs（老NFT艺术团体，已上线，非极早期打新。）, @miex_one（已上线加密钱包/支付App，非极早期打新。）, @PQabelian（已发币上线老项目（$ABEL），非极早期。）, @baltexio（已上线隐私跨链swap产品，非极早期打新。）, @perptools（已上线perp DEX，非极早期打新。）, @MaHaDi71Dm（个人NFT free mint信息聚合KOL号，非项目官号。）, @upshift_fi（已上线稳定币收益基础设施，非极早期打新。）, @AnchorWatch（已上线比特币托管保险产品，非极早期打新。）, @MantleNetwork（Arma 3 Altis Life游戏服务器社区，非加密项目，且与Mantle链无关。）, @bittensor（Bittensor为已上线老项目，非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3032)：ufNext=3032, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
