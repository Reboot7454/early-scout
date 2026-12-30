# RESULT R3729

- 时间：2026-12-31 00:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.984 -> 108.973 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 478 -> 528 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3060025)

## 新收录 (1 张)

- inkbratsnft｜INKBRATS｜@inkbratsnft｜台子/Meme｜focus:false｜links.x=https://x.com/inkbratsnft｜Ink 链上极早期 launchpad，官号自宣 launchpad LIVE、免费 mint 即将上线并开放 guestlist 与 GTD WL，仍可参与。

## 观察 / 拒绝

- watch (5): @Chain0xs（创始人个人号预告 LitecoinVM/LitedotFamily launchpad coming soon，但非项目官方号，应改跟 @LitedotFamily。）, @HumanBehindArt（官号零推文，仅创始人个人号提及，无官号自身预告或可参与信息）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期抗量子L1，官网/公共测试网/浏览器钱包/水龙头均上线可参与，无主网代币时间表）, @OpportunityDeFi（链上期权协议有积分/大使计划可参与，但2023年项目非极早期，且无 mint/开盘信息）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit官方GIWA链，主网尚未上线、测试网(Sepolia)可用，属官方且可参与的早期公链）
- reject (28): @ncsgy（以太坊基金会研究员个人号，谈抗量子研究/Kohaku 技术，无 mint、代币或可参与发射事件。）, @apoorveth（钱包开发者个人号，谈 EIP-8141 帧交易与 WalletChan 开发，无 mint/代币发射。）, @atomictessellat（关键矿物/材料替代品深科技公司，非加密打新项目，无代币或可参与发射。）, @johnhenderson（Airtree VC 合伙人个人号，内容为 AI 产品观察与行业闲聊，无打新事件。）, @Mzhr_XBT（行情/内容 KOL 号，发市场分析与 #AllocoCreatorLeague 拉新，非项目官方号。）, @saxenasaheb（Base 生态从业者个人号，谈生态观点与招聘，无 mint/代币发射事件。）, @ehsan_3（ZIGFinance 生态增长个人号，zEMS 已带合约上线，无 mint/预售可参与窗口。）, @vikdevs（West Kite 创始个人号，做物理世界数据 API，无代币/ mint 发射事件。）, @Treggs6（个人号，内容为Seedplex/Launch to Seed观点讨论，非项目官号且无自身可参与打新）, @alloco_fi（ETFT已正式上线BNB Chain并开放mint，属已上线产品而非极早期可参与打新）, @caissonone（X Layer发射台已上线运营并提交CoinGecko，属已上线基础设施而非极早期）, @OnChainGm（已上线多链faucet/桥接工具平台，属成熟基础设施，非极早期打新）, @rCOMSDEP（加纳实体矿业合作社项目，非加密打新项目）, @luciaprotocol（已发币$LCI并开启空投Season 1，TGE定Q1 2027，属已上线项目）, @ocelot_fi（杠杆代币平台已上线多市场运营，属已上线产品）, @newgodev（个人安全研究员账号，开源工具分享，非项目官号）, @deloraprotocol（跨链桥/API已上线并接入多个合作方，属成熟基础设施）, @zksecurityXYZ（密码学审计公司/技术媒体号，发布AI找bug基准与审计服务，非可参与的极早期打新项目）, @0xTugg（个人开发者账号，多为机器人/日常吐槽，提及 pair.fund 但无 mint/开盘可参与线索）, @axxel_ai（AI量化交易产品号，推返佣注册链接与纸面交易，无代币/mint的极早期打新机会）, @syntral_（AI agent目录网站且已上线，无代币/mint/白名单等打新可参与点）, @ZeroScanNet（LayerZero Zero链的第三方区块浏览器工具号，属基础设施，无 mint/开盘可参与）, @noir_wallet（隐私钱包产品号，已运营并主打Zcash生态/黑客松，无代币/mint的极早期打新机会）, @DannyHongBlog（个人艺术博客号，分享NFT创作经历，关联项目@HumanBehindArt无推文/无mint线索）, @bitcoin2themars（这是一名个人行情 KOL 账号；推文多为 emoji、口号或 #TapeOut 式喊单，没有项目官号开盘或 mint 预告，也没有可参与入口。）, @BruceBlue（这是个人 AI/投资博主账号；简介只是挂名 @TapeOutCF 社区，本身没有开盘、mint 或白名单预告，不属于项目官号。）, @mfanyu17（这是个人行情点评 KOL，推文分析 ZEC、NIGHT、TAO 等涨跌和市场叙事，没有项目官号预告或参与入口。）, @singularity_bly（这是个人 AI/数学科普研究者账号，内容为数学突破和 ASI 解读，与加密打新、mint 完全无关。）
- 404/失效 (3): @https, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3730)：ufNext=528, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
