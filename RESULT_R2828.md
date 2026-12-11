# RESULT R2828

- 时间：2026-12-12 00:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 10.636 -> 10.49 | spendUsdEst≈0.1370
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2183 -> 2233 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=74 nonNft=71 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=428, bytes=3158068)

## 新收录 (1 张)

- jpegraider｜Jpeg Raider｜@JpegRaider｜打新｜focus:false｜links.x=https://x.com/JpegRaider｜官号极早期（关注14、推文10、创建于2026-12），自称发放 GTD 名额并呼吁申请，属仍可参与的早期发行

## 观察 / 拒绝

- watch (4): @Fatcatpluss（极低关注且抓取无任何推文/官网/简介，Discord alpha-1 捕获但信息不足无法确认项目性质，暂列观察）, @QMSNetwork（抗量子 L1 属基础设施，Testnet2 与 Builder 计划可参与但非打新，列观察。）, @DeVinci__Bot（早期打新 call 机器人，自建 launchpad 仍测试网未审计，可参与性未定，列观察。）, @ZeroKnownHQ（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 代币安全核查官号，极早期且自助 API 与白名单入口已开放，正筹备自有 $ZKN v2 发行，仍可参与。）
- reject (29): @jamesjacoby_（SpaceX/Notion 员工个人号，仅分享工作动态，无任何项目发行或预告）, @tori_finance（机构级收益协议，trUSD/strUSD 已上线运营并派发超200万美元奖励，属老项目非极早期打新）, @with_lumina（B2B 金融基础设施，宣称助机构发行链上产品，无代币/mint/预售预告，属基础设施类排除）, @benshapiroau（量子科研从业者个人号，发行业观点，非项目官方，无发行预告）, @amandatums（政策倡导者个人号（DeFi Education Fund CEO），转发政策议题，非项目发行）, @Kikispams（KOL/社群经理个人号，仅转发他人项目 GTD，非项目官方号）, @AustineChu26295（自称 ALPHA CALLER 的个人 KOL 号，推广他人项目（Hamieverse/MossAI/TwinTown），非项目官方）, @Frogtoshi_（2023 年成立的成熟 Ordinals 项目 bitcoinfrogs 创作者，关注8千、推文2千余，非极早期）, @launches（空号，0 推文 0 关注无任何项目信息，非可参与早期项目。）, @pandorfsol（个人开发者号，只在各 GIWA 测试网撸交互，非自身项目官号且无可参与首发。）, @BreathOfEstova（像素 MMORPG 游戏且 Public Alpha 已上线，属游戏类已上线项目不收。）, @crypto_ninjas（新闻研究媒体号，仅科普解读 CAS20 等标准，媒体/KOL 号不收。）, @LayerZero_Labs（成熟 LayerZero 项目方，仅 2 推文披露自购 ZRO，非极早期可参与首发。）, @AFSAFETY（美国空军安全中心官方政府号，与加密打新无关。）, @HypedLaunches（Hyperliquid NFT 市场/生态资讯号，成熟基建兼媒体，非极早期打新。）, @caleb_banister（LayerZero 联合创始人个人号，闲聊为主，非项目官号无可参与首发。）, @Dogepay_DRC20（已发 DRC-20 代币的老项目，非极早期打新。）, @arilitan（个人账号，前 LayerZero COO，无早期项目发售。）, @amiasmg（个人账号，QED 投资人，无项目发售。）, @QEDInvestors（风投机构账号，非可参与的打新项目。）, @Bakxys（个人账号，LayerZero CBO，无早期发售。）, @blakecduncan（个人账号，Alchemy 开发者，无打新项目。）, @Sylic_AI（已成型 AI 链上分析产品，官方声明未发币，非打新。）, @LoopScale（成熟 Solana 借贷协议，非极早期打新。）, @HalseyHuth（个人账号，PayBox/MoonPay 开发者，无新发售。）, @PayBox（已上线多端 AI 钱包产品，非极早期打新。）, @flarememecoins（Flare 链上 meme 币核查与资讯解读号，只有科普事实，没有自有发行或参与入口，属 KOL 类。）, @newonpolsia（平台新作品播报机器人号，50 万条推文批量广播用户项目，无代币发行或早期参与入口。）, @omniriskio（AI 链上风险情报工具，时间线仍是泛交易语录式内容，无代币发行或早期参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2829)：ufNext=2233, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
