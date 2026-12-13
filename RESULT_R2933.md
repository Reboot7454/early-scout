# RESULT R2933

- 时间：2026-12-14 05:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 123（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 32.547 -> 32.416 | spendUsdEst≈0.1210
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1199 -> 1249 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=19 nonNft=15 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=393, bytes=2853096)

## 新收录 (1 张)

- makinafun｜Makina.fun｜@makinafun｜打新｜focus:false｜links.x=https://x.com/makinafun｜项目官方号（非个人号），83 关注、56 推、2026-10 新建，属极早期且尚未发币，官网 makina.fun 的市场页已上线，符合“官号+极早期+仍可参与”两条门槛。

## 观察 / 拒绝

- watch (1): @xlayer（该账号名为 Xlayer，有 0 条推文、没有简介，也没有任何官方确认，只被 WatchLink 提及，因此无法核实为项目官号，列入观察。）
- reject (22): @lanceyyan（个人号（AI alignment 研究者），无项目官方属性，也无任何打新预告。）, @Temi_eo（摄影师/NFT 个人号，只在参与他人项目（@perpsonx 等）的抽奖与 mint，非项目官方推特。）, @edeyow（个人号（ZyperLabs 员工/建设者），项目官号应为 @ZyperLabs，个人动态不满足“项目自己的官方推特”门槛。）, @j_mart（前 Coinbase 员工的个人号，讨论 AI 与行业观点，无项目发行信息。）, @asiangirlintech（个人号（做 @getofflinexyz 活动），内容为线下聚会与生活照，非项目官方推特。）, @tcoratger（以太坊基金会研究员的个人技术号，讨论 PQ/EIP，不是打新项目官号。）, @mustafa01ali（Shopify 工程师个人号，分享自建 Vesper 工具，非加密项目官方推特。）, @HadickM（Dragonfly 合伙人的个人 VC 号，行业观点与安全话题，非项目官号。）, @alteperfect（加密 KOL 个人号（自称分析师/营销、NFT 玩家），非项目官方推特，也无自家 mint 预告。）, @crypto_ninjas（纯加密新闻资讯媒体号，只做快讯解读，非项目方，无打新入口。）, @newonpolsia（自动化刷屏平台号（50万推文），内容是 AI 应用上架播报，非加密打新项目。）, @NoosProtocol（NOOS 代币与主网已上线运行、已多次调整排放并销毁，属已发币老项目。）, @EkuboProtocol（Starknet 上已上线运行的 DEX 基础设施，产品与代币激励均已落地。）, @pecunfinance（$PEN 已发币上线并有合约地址，基金与迁移均在落地阶段，非极早期。）, @perptools（已上线运营的永续/现货交易产品，尾部标注 LayerZero 未核验，且非早期。）, @rgXser（个人创作者账号，围绕 Ordinals 被盗与艺术话题讨论，无项目发射。）, @Zun2025（个人 DeFi 研究与安全分析号，仅转述他人销售信息，非项目官方。）, @FantasyWhales（机器人行情解读号，批量生成代币涨跌分析，无项目方身份。）, @xing8047（个人 KOL 号，内容为游戏拉人和联盟招募，非项目官方。）, @DX_VAI_（推特号为个人 KOL 内容创作者，只是替 TapeOut 发宣传视频，并非项目官方账号，因此不属于打新标的。）, @EMPEROR158519（推特号为个人分析、喊单账号，内容主要是 TapeOut 生态第三方教学与宣传视频，并非项目官方账号，也没有可参与节点。）, @zh（推特号为个人软件工程师账号，发布 CLI 钱包、XMPP 等项目，没有官方打新或发币预告，属于个人号。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2934)：ufNext=1249, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
