# RESULT R3024

- 时间：2026-12-16 02:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 6、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 12.499 -> 12.337 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2632 -> 2682 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2844571)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方背书的可编程代币发射台，极早期（30 粉、3 推、两条预告视频），目前仍在 Chikyū 测试网，可参与且官号已明确「即将上线」。）, @CryptoWax_NxS（账号极早期（19 粉、2025-12-11 创建），但官号内容为行情播报+比特币区块纪念商品现货商城，未见打新/预售或铸造预告，暂列观察。）
- reject (32): @uykusuztrader（已上线 Beepz 项目并持续讨论生态，非极早期可参与打新，属个人 KOL 号）, @elgambool（体育博彩 Kalshi 个人号，非加密打新项目）, @attilablenesi（个人号，仅转推与闲聊，无项目预告）, @brechio（个人号，仅转发 Fomies NFT 内容，无自有项目预告）, @hedoescrypto（个人 KOL 号，发问式互动与 KCEX 邀请链接，无项目预告）, @ZUBENzetss（个人分析师号，内容为他人项目（perptools/Handles/Fableborne）解读，非自有极早期项目）, @ManniASF（个人号，仅推广 Velvet Computer 项目，非自有官号）, @Circular_fi（Solana 交易基础设施已上线产品，属基础设施非打新）, @0xZerah（个人 meme 交易 KOL，仅 call 币与收费群，非项目官号）, @TreasureHeroes（代币与游戏已于 12-15 上线，非极早期可参与）, @realfi_co（RWA 稳定币项目已上线运行（USDrf/sUSDrf 质押、EVM 已接入），属于已发币上线项目，不是极早期打新窗口。）, @EkuboProtocol（Starknet 上成熟 AMM/DEX 基础设施，成立三年且有大量已上线功能，不是极早期打新。）, @soondump（个人 meme 喊单号，$COAL 已上线 pump.fun，另一条「new meme coin soon」无项目名、合约或链上信息，无法定位可参与标的。）, @crypto_ninjas（加密新闻/研究媒体号（5.7 万粉、7.6 万推），纯新闻科普，不收录。）, @hollows_nft（Ethereum NFT 项目，铸造分期（Guaranteed/FCFS 均 Overallocated）已结束，末条推文停在 2025-09，长期停更。）, @flarememecoins（Flare 链上数据播报/查询工具号，只做 FXRP 金库与持仓统计，不是项目发射或打新标的。）, @OranguNation（以动画/音乐视频和 OpenSea 版画为核心的 NFT 玩法，没有铸造、预售或代币发行预告，且并非极早期小号。）, @ereborbank（美国全国性持牌银行（资产超 80 亿美元），做信贷与存款，非加密打新项目。）, @keepitKrocco（日常 meme 图/动图内容号（6000+ 推、2025 年开号），全程没有任何代币、铸造、预售或上线预告，不构成打新事件。）, @QuantumCats（Taproot Wizards 旗下 BIP-420 铭文系列，2024 年已完成 mint，现为二级市场存量项目，非极早期可参与打新。）, @baltexio（隐私跨链 swap 已上线运营并持续发产品更新，属成长期基础设施而非极早期可参与打新。）, @hamieverse（TCG 产品与 IP 已在 Comic Con 发布并有赛事直播，属成熟游戏/IP 而非极早期可参与打新。）, @Bitcoin_Punks_（2023 年就已铭刻完成的 BTC 10k PFP 老项目，当前仅在二级市场交易，无新发行。）, @bitcoinshroom（早期 Ordinals 铭文合集（前 1000 铭文占 22%），早已上线 Magic Eden，属存量老项目。）, @TomatooKingdom（2022 年起的多链收藏品/IP 项目，推文均为已发售合集与周边导购，非极早期可参与打新。）, @perptools（DEXTools 官方永续合约 DEX 已上线并在 LayerZero Atlas 部署，属成熟产品非早期打新。）, @MaHaDi71Dm（个人 KOL 搬运号，转发他人 free mint/任务/ bounty 并带返佣链接，非项目官方推特。）, @amec_org（澳大利亚矿业与勘探协会官方号，属传统行业机构，与加密/打新无关。）, @miningcomau（澳大利亚矿业新闻媒体（金、铜等传统矿业资讯），与加密打新毫无关系，且非极早期项目。）, @IMARC_Mining（悉尼矿业行业会议账号，内容为展会与矿业公司宣传，非加密项目也非打新。）, @upshift_fi（已上线多链的稳定币收益金库基础设施（获 Dragonfly 等投资、合作 Uphold），属成熟基础设施产品，非极早期打新。）, @AnchorWatch（比特币保险与托管金库公司（Lloyd's 承保、2022 年成立），属成熟合规业务，非极早期打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3025)：ufNext=2682, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
