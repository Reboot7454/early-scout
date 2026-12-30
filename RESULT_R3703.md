# RESULT R3703

- 时间：2026-12-30 11:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.389 -> 109.389 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2295 -> 2345 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=452, bytes=3066560)

## 新收录 (3 张)

- eggent-xyz｜EGGENT｜@Eggent_xyz｜打新｜focus:false｜links.x=https://x.com/Eggent_xyz｜官号公布 12-30 完整 mint 时间表，公开轮仍在，极早期 NFT 打新。
- pixletdotfun｜Pixlet｜@pixletdotfun｜挖矿｜focus:false｜links.x=https://x.com/pixletdotfun｜官号仅 2 条推文极早期，钱包即矿机赚 SOL，仍可参与。
- unixokb｜Uni X - UNIX｜@unixokb｜打新｜focus:false｜links.x=https://x.com/unixokb｜官号首条推文即 X Layer 免费 mint NFT，仅 1 条推文极早期。

## 观察 / 拒绝

- watch (4): @Primamarkets（官号零推文，仅简介称 Solana 信息市场，无官方公告或参与入口，列观察。）, @UmbraPrivacy（成熟隐私协议官号（36K 粉、2158 推），Deposit 开放但非明确新发行，需核实是否仍属极早期可参与。）, @ZeroScanNet（LayerZero Zero 链的第三方浏览器/数据号，非打新发行，可参与度低。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上募资发射台官方号，公共测试网开放仍可参与、主网未上线，属极早期台子。）
- reject (27): @yardworktown（官号已宣布上线并发币，pump.fun CA 已在交易，属已发币上线，不建新卡。）, @TakesideDotFun（$TAKESIDE 已开盘、DEX 已付并完成派奖，属已发币上线。）, @PlayMintXYZ（游戏发行平台已上线并含代币，官号在推直播与游戏，不属极早期打新。）, @PippinwareLLC（游戏与游戏引擎开发团队，无代币发行与打新动作，不属雷达范围。）, @caissonone（X Layer 发射台官方代币已发射并产生交易量，属已发币上线的基础设施。）, @INKpawnFi（Ink 上 NFT 借贷协议，$PAWN 已上线并有借款与销毁，属已发币基础设施。）, @Treggs6（个人创始人/KOL 账号，非项目官方号，内容为评论观点。）, @OnChainGm（多链任务/水龙头/桥聚合平台，属基础设施类，非极早期打新。）, @RealFinOfficial（已发币（$ASSET）的 RWA L1，测试网任务为主，非极早期。）, @luciaprotocol（营销基础设施类，2022 年创建且已多轮公告与空投，非极早期。）, @Elyon_Chain（L2 公链项目，$ELN 上市已延期至 2027，空投规模 318K 钱包，非极早期。）, @FX100Perp（永续合约 DEX 测试网项目，属交易基础设施，非打新发行。）, @0xOBSlDlAN（个人市场情报/宏观复盘账号，非项目官方号。）, @dogdamassa（$DOG 社区老号，2022 年建号、4.7 万条推，近期几乎全是转推，已验证上线且非早期，无新发射可参与。）, @ianai_lab（个人 KOL 号，2010 年建号，长期日更 $DOG 科普与行情，非项目官号、无招募/mint。）, @TangoTango（个人号，4.3 万条推文，$DOG 喊单转推为主，无项目官号属性。）, @Jova_Beta（个人号，$DOG 桥接/社群喊单，同链同一老币，非极早期官号。）, @BMCryptoSwe（BTC 数据统计个人号，追踪已封盘的 $DOG•GO•TO•THE•MOON，可参与性为零。）, @zkcodex（多链钱包追踪/交互工具已上线运营，属成熟基础设施，非极早期打新项目。）, @CCPiggy_（中文链上 KOL 个人号，以线下饭局、直播和解说内容为主，非项目官号。）, @Duderichy（英文个人评论号，讨论科技与公司议题，与加密打新无关。）, @agora_（日文个人生活账号，0 关注、阅读为 0，与加密无关。）, @etherfuse（老牌 RWA/稳定债公司，2016 年建号、产品已上线并落地墨西哥虚拟账户，非早期打新。）, @gmharryyy（个人KOL号，近期只在发X Layer黑客松维权长文，非项目官号、无任何打新或早期可参与动作）, @ALGO_BRO（Algorand 喊单/行情KOL号，非项目官号，无任何极早期可参与发行）, @0xINFRA（Raydium 团队成员号，成熟DEX项目，非早期、无新发行）, @AstraCoreGlobal（已上线的钱包基础设施产品（2023年建号、562推），只在推广第三方代币销售，非极早期新打新）
- 404/失效 (1): @giwa
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3704)：ufNext=2345, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
