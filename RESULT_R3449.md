# RESULT R3449

- 时间：2026-12-25 02:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 115.008 -> 115.006 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 9, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2063 -> 2113 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=42 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=419, bytes=2981137)

## 新收录 (1 张)

- tradexyzd｜XYZD｜@tradeXYZD｜挖矿｜focus:false｜links.x=https://x.com/tradeXYZD｜项目官方推特极早期且刷量返佣活动仍在进行，仍可参与，按挖矿收录。

## 观察 / 拒绝

- watch (2): @nara_usd（官号仅发 PayFi/美元结算科普与 X Space 剪辑，未见 mint、白名单、积分或 waitlist 等可参与入口，本轮继续观察。）, @ApexRisingio（这是2024年起已运营、$APEX 早已发币的多链 DEX；但它刚在 Base 主网上线 APEX Launches 发射台，且首发位空缺，属于可参与的新产品，因此仅列入观察，不算极早期新项目。）
- reject (29): @tomsheffie（个人号，主业为 AI 冷邮件 SaaS Looply，与加密打新无关，无任何代币或 mint 计划。）, @favejohn_（生活/日常吐槽类个人号，无项目、无官网、无任何代币或打新预告。）, @goldsmols（近 20 条全为转推、零原创，无项目官网与任何官号自述或预告。）, @FalcoDuDee（体育/个人生活号（Jets owner 定位），21 条里仅 1 条原创，与加密打新无关。）, @Everything_Alt（加密 YouTube 内容创作者/KOL 号，推文为叙事与视频预告，非项目方首发或打新入口。）, @mialalala2（投资人/顾问类个人号，内容为人形机器人产业观察，无代币、无 mint 或白名单入口。）, @a_barman_（创始人个人号，项目为 AI 推理算力路由市场 Surplus，非加密打新，也无代币首发或白名单。）, @deepenfi（$DEEPEN 已发币并在市场交易（46 小时 $1M 成交量、758 持有者），属已上线项目，无待参与的 mint/预售窗口。）, @saprmarks（Anthropic 研究员个人号，内容是 AI 对齐/评估讨论，与加密打新无关。）, @clanker_world（已上线并运行一年多的成熟发币台（累计超150万枚代币），不属于极早期，因此不收录。）, @MynerBtcMine（比特币挖矿项目，但MBTC代币已在Solana/Raydium发币上线并在售买，属于「已发币上线」项目，因此不收录。）, @EtchytheAlpaca（这是 Etchy 发射台的吉祥物代币，10月已经发币上线并在 Ordinals 上线；官号持续喊单自己的币，属于已发币的老项目。）, @zodl_app（Zcash 原班团队打造的成熟移动钱包，发布产品版本更新公告，属于已上线产品，不是打新项目。）, @kaepora（这是个人 KOL 账号，内容是密码学博文和个人解谜游戏，不是项目官方账号。）, @commonwarexyz（Commonware 是 Rust 区块链基础组件/共识库，属于基础设施，按规则不收录。）, @Dialectic_Group（Dialectic 是加密投资机构/基金账号，展示 DeFi Bench 研究，不是打新项目。）, @hryhorii77（这是个人账号（Greg），主推已上线运营的 Base 代币化股票应用 afterbook，不是极早期新项目官号。）, @PairSync（这是美股/加密永续配对交易数据API，属于行情数据类（非Tape/电路），按规则不收录。）, @RGBMap_（RGB 资产注册/数据可用性协议属于基础设施，官方账号只发科普和协议更新，没有代币或参与入口。）, @kaleidoswap（KaleidoSwap 扩展 1.0 已开源上线，产品较成熟，没有新的 mint 或打新窗口。）, @Rocket_Swap_（营销型 DEX 官方账号，产品功能已上线，无早期 mint 或参与预告。）, @Etch（英国品牌软件设计公司，与加密或打新无关。）, @hibachi_xyz（Hibachi 已上线机构级稳定币 FX 交易所，非极早期打新，不收录。）, @ferma（俄语游戏评论或个人博客账号，与加密无关。）, @vanishree_rao（创始人个人号而非项目官方账号；其中提及的 Fermah/Ultramint 应由其各自官方账号另行审核。）, @Cokobar（尼日利亚活动主办或推广账号，与加密打新无关。）, @ai2humannetwork（代币已在 Base 上线近半年，且项目属验证基础设施，非极早期新机会。）, @RGB_Bitcoin（RGB 是比特币资产协议官号（开源协议与开发者资源中心），属于老生基础设施，无新代币发射、无 mint 或预售参与入口，不满足新收录两条门槛。）, @EMPEROR158519（个人号、KOL 性质账号（bio 写 Crypto Analysts），转推为主，仅做 TapeOut 生态科普与钱包晒单/红包，非项目官号也无任何发射或参与机会。）
- 404/失效 (1): @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3450)：ufNext=2113, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
