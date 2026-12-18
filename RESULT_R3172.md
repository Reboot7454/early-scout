# RESULT R3172

- 时间：2026-12-19 05:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 112（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 2 + 候选复核 58）
- GetXAPI: balance_total 131.12 -> 130.992 | spendUsdEst≈0.1100
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 681 -> 731 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=30 nonNft=27 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=428, bytes=2947234)

## 新收录 (3 张)

- thewickghost｜The Wick｜@TheWickGhost｜打新｜focus:false｜links.x=https://x.com/TheWickGhost｜官号自建官网 wickworld.xyz 并连发世界观长文与“the spirit is waking”预热，HyperEVM 早期 NFT 宇宙（144 Founders/444 Genesis Spirits），官号已开口，按新规收录。
- cleonhoodnft｜CleonHoodNFT｜@CleonHoodNFT｜打新｜focus:false｜links.x=https://x.com/CleonHoodNFT｜官号明确“Free mint soon / 本月免费 mint”并公开收钱包地址，还开放 GTD 合作位，属仍可参与的极早期 NFT 免费 mint，按新规收录。
- saruseries｜Saru Series｜@Saruseries｜打新｜focus:false｜links.x=https://x.com/Saruseries｜项目官号还很早期（tw=4，fwing=11），669 个 1/1 作品在 OpenSea 与 Robinhood Chain 免费 mint，GTD 申请和 GTD collab 名额仍开放，目前仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (26): @OddsEngine（已发币$ODDS并长期运营，非极早期打新。）, @Nnewi_City（尼日利亚地方新闻媒体号，与加密打新无关。）, @cruelhandeth（个人号，内容为Kraken Launch等第三方项目评论。）, @_bankr0bb3r（个人号，转发/评论他人项目，非项目官号。）, @just_zazi（个人号，仅申请他人whitelist，非项目官号。）, @KarmaWallet_Eco（市场信号/研究类媒体号，非项目官号，且非极早期。）, @quditlive（已发币$QUDIT并上线主网，非极早期。）, @usevelta（已发币$VELTA并上线产品，非极早期。）, @ArgyroTools（已发币$ARGYRO并上线工具，非极早期。）, @eraworlds（硬件设备公司，非加密打新项目。）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已发币上线，仅 2 条推文谈增持回购，无任何早期打新机会。）, @caleb_banister（LayerZero 联创个人号，推文为多年零散闲聊，不属于项目官号也无任何发行/参与线索。）, @arilitan（前 LayerZero COO 个人号，推文与打新无关，非项目官号。）, @amiasmg（QED Investors 合伙人个人号，内容为 fintech/VC 观点，与早期打新无关。）, @QEDInvestors（QED Investors 风投机构号，发的是行业报告与播客，非项目官号也无发行行为。）, @Bakxys（LayerZero CBO 个人号，推文是 ATLAS 已上线与合作伙伴致谢，属已上线产品宣传而非早期打新。）, @blakecduncan（Alchemy 工程师个人号，推文为以太坊基础设施技术评论，非项目官号。）, @LoopScale（Loopscale 已在 Solana 主网上运营的借贷协议，官方号持续公告新增抵押品与金库，属成熟已上线项目。）, @HalseyHuth（个人账号（PayBox/MoonPay 从业者的观点输出），非项目官号，无任何打新或参与入口。）, @PayBox（PayBox 已是全平台上线的成熟 AI 钱包产品（4.5 万粉），没有代币、mint 或预售，不属于极早期可选项目。）, @omniriskio（内容是鲸鱼行为和市场风险的科普式推文，属于媒体或研究型账号，没有项目发行、mint 或参与入口。）, @ryanzarick（LayerZero 联合创始人的个人账号，讲的是 Zero 和 ATLAS 的技术路线，不是新项目官号或打新入口。）, @HypedLaunches（Hyperliquid NFT 交易平台已经上线运营，推文内容以 HYPE 行情和鲸鱼播报为主，不是极早期可参与的项目。）, @SteakhouseFi（这是机构级的金库和稳定币资管项目，产品正在运行，已经有 1.3 万粉丝，没有新的 mint、预售或早期参与方式。）, @reservoir_xyz（Reservoir 金库产品已经持续运行了几个月，TVL 超过 2000 万，属于成熟链上产品，不是极早期、可参与的项目。）, @TelcoinTAO（Telcoin 是老项目（TEL 早就发币了），这次是主网向公众开放和 TEL 迁移，不是新的可参与打新。）
- 404/失效 (4): @MaskHood_, @marygooneratne, @AcrossPro, @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3173)：ufNext=731, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
