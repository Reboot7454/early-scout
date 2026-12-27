# RESULT R3584

- 时间：2026-12-27 22:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.596 -> 112.59 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2579 -> 2629 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=68 nonNft=66 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=397, bytes=2974710)

## 新收录 (4 张)

- arcanusnetwork｜Arcanus Network｜@ArcanusNetwork｜打新｜focus:false｜links.x=https://x.com/ArcanusNetwork｜官方推特、极早期仍可参与：Arcanus 隐私套件已进入 Arc/Circle grant 下一阶段，并预告隐私通讯+内置 USDC 钱包即将发布。
- oursperp｜OURS｜@OursPerp｜打新｜focus:false｜links.x=https://x.com/OursPerp｜BNB Chain 早期 perp 发射台，testnet 已开放且 Genesis 与 Loss Mining 可参与
- tapecrewapp｜TapeCrew · 拼好矿｜@TapeCrewApp｜Tape/电路｜focus:false｜links.x=https://x.com/TapeCrewApp｜TapeOut 生态极早期项目，已上 FabX 榜单 #6791，首轮 FAB 投票与结算测试仍可参与。
- eaglyfi｜Eagly｜@EaglyFi｜挖矿｜focus:false｜links.x=https://x.com/EaglyFi｜Hyperliquid 生态的 prop firm，12/24 新版上线、12/27 启动 Season 1 积分（至 1/31），早期仍可参与。

## 观察 / 拒绝

- watch (4): @hyperbloomxyz（Ink/Hyperliquid 流动性产品已上线（WHYPE 金库），无代币、积分或开盘预告，暂列观察待重新判断。）, @Transformer_gg（2026-10 新建的早期项目（Shutterstock 创始人新作）已有产品与 offer 编辑器，但无代币/空投/白名单预告，先列观察不建卡。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态的模块化发币台，测试网已全面开放，可用 $DOGE 创建代币，仍可参与。）, @voutwallet（比特币 RGB 钱包并自建 RGB 代币发行/Launchpad（1000 sats 起发行、绑定曲线、毕业后锁流动性），可参与但产品已运行多年、无自身 mint/预售或积分钟点，暂列观察。）
- reject (26): @Eliteonchain（研究/教育类 KOL，内容为行情与项目点评，无自有项目或可参与打新动作。）, @Whisper__7（内容创作者号，推文为 Binance Dubai 活动与 Injective 推广，无自有项目。）, @JPGRHOUISSA（个人交易员号，仅做 Ink 社区互动并带交易平台邀请链接。）, @the_alpha_dgn（BAYC 收藏者个人号，近期推文为政治言论与闲聊，无项目主体。）, @zkpawky（Doodles 社区个人账号，发日常与直播互动，无项目方身份。）, @frostdio（个人账号，仅 1 条原创推文且带 fomo.trade 推荐链接，无项目主体。）, @HopefulofNFTs（Ordinals/NFT KOL 喊单号（AOB、GM 类日常），非项目官方账号。）, @MARASlipstream（MARA 旗下 BTC 交易提交基础设施，非早期打新项目）, @OmegaVault_（已发币的隐私保险库基础设施，非打新且产品已上线）, @paskywallet（已发 pump 代币的 Passkey 自托管钱包，基础设施非打新）, @amiasmg（QED 合伙人个人号，无项目打新信息）, @satflow（成熟 Ordinals 交易借贷平台，已上线非早期打新）, @RaccooonForge（TapeCircle 开源开发者工具，个人号无代币或打新预告）, @Lexthehusky（已发币且运行多年的 $LEX 狗主题 meme/NFT，非早期打新）, @unseendotmoney（已在 Hyperliquid 与 Elysium 上线发币的隐私交易基础设施，非早期打新）, @QEDInvestors（Fintech VC 机构号，非加密打新项目）, @ord_net（Ordinals 全链上收藏和交易聚合平台，产品已上线，官号只晒收藏，无新币或 mint 预告。）, @Bakxys（LayerZero CBO 的个人号，并非项目官号，属于高管个人。）, @Ordinal_io（老牌 Ordinals 平台，最近推文停在 8 月，无任何新开盘或 mint 动作。）, @CROPRHQ（链上记账和跨链投资组合工具已上线，官号只推产品功能，无代币或 mint 预告。）, @epayelysium（$EPAY 已于 12-22 上线 Uniswap v4 并开放交易，属已发币项目。）, @LayerZero_Labs（LayerZero 官方已发 ZRO，该号仅 2 条推特谈资产负债表增持，非打新机会。）, @trygamma（Gamma.io 为 BTC 成熟铸造平台，4.4 万粉丝，最近更新停在 9 月，无新开盘预告。）, @procur3（智能合约审计撮合平台（BNB Chain 审计补贴 RFP），属已运营基础设施服务，非新代币/发射台打新，且非极早期。）, @blakecduncan（个人号（Alchemy 员工，前 ZeroDev/以太坊基金会），仅技术观点与转推，非项目官方账号。）, @DwellirOfficial（RPC 节点与数据服务商（170+链、Hyperliquid 流式接口），属基础设施，非打新/发射台。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3585)：ufNext=2629, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
