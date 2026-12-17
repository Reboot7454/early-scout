# RESULT R3114

- 时间：2026-12-18 00:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 138.615 -> 138.446 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 898 -> 948 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=81 nonNft=75 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=34 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2925018)

## 新收录 (4 张)

- slidedms-xyz｜SlideDMs｜@slidedms_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/slidedms_xyz｜官号仅有 2 条推文、fwing 关注者 0，已有独立官网和演示视频，12-17 宣布匿名付费私信 App 上线；按极早期官号发布预告的强制收录规则，收录。
- vexiprotocol｜Vexi-Protocol｜@VexiProtocol｜打新｜focus:false｜links.x=https://x.com/VexiProtocol｜Robinhood Chain 上单池全额抵押期权协议的官方账号，白名单 beta 已开放申请、仍可参与，处于极早期。
- asset20fun｜Asset20｜@Asset20fun｜台子/Meme｜focus:false｜links.x=https://x.com/Asset20fun｜BNB Chain CAS20 发射台官号极早期，已发 $ASSET20 并预告 $CA coming soon，仍可参与
- stonkfolio-fi｜Stonkfolio｜@Stonkfolio_fi｜Elysium 生态｜focus:false｜links.x=https://x.com/Stonkfolio_fi｜Elysium 生态跨链资产组合平台，官号极早期，beta 已上线并预告 Elysium beta coming soon，$STFL planned

## 观察 / 拒绝

- watch (6): @staycloakedxyz（隐私收发钱包和应用均已上线运营，但官号未提代币发售或参与入口，先列观察。）, @supadex_（官方账号称其刚获 Hyperliquid 生态奖项，并表示后续仍有内容，但产品未上线且无代币发行或参与入口，列观察。）, @whalynxyz（Robinhood Chain 链上分析工具，官号 0 推文无任何预告，仅 bio 描述，暂列观察）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 生态 AI agent swarm 基础设施，官号极早期且已部署 Elysium 测试网可参与）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 首个后量子 NFT 市场，官号确认 Genesis 免费 mint 12-18 13:30 UTC，极早期可参与）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain首个后量子NFT发射台，官号确认Genesis免费mint时间，极早期可参与）
- reject (50): @DROPALPHAA（20 条时间线全部为转推、零官号原创，属信息搬运 KOL 号，非项目官方推特。）, @RiolaAdri58499（个人生活号（中文感慨+红包视频），非项目官方账号，无任何打新要素。）, @ReemarhRee（NFT 领域个人 KOL/社区版主号，日常整理他人 mint 清单，非项目官号。）, @moonsonglabs_（面向机构金融的区块链/AI 工程开发服务商，属成熟基础设施团队（2023 年至今），非打新或可参与发行。）, @miracleinvxker（HyperOrganic 创始人的个人号，推文多为个人吐槽与日常，不是项目官方账号，也不符合打新范围。）, @freesystemslab（该账号是斯坦福的 AI 与政治经济学研究及资助机构，并非加密打新项目，也与打新赛道无关。）, @perptools（已上线成熟 perp DEX，DEXTools 官方产品，非极早期打新）, @firstholder_eth（免费 NFT 收集机器人/捐赠号，非项目方打新，属个人运营号）, @crypto_ninjas（加密新闻媒体号，非项目方，CAS20 仅新闻解读）, @Hansaonelysium（空账号，0 推文无 bio 无官网，无任何项目信息）, @extendedapp（已上线成熟 perp DEX，已发 $XTEN 并回购，非极早期）, @pacifica_fi（老项目已上线：永续 DEX 已在 Arbitrum 主网运行，35k 关注，无新 mint、预售或早期参与机会。）, @Dog_Planet_ERC（老项目已发行：NFT、铭文与五个效用代币均已上线运行，非早期。）, @OndoPerps（已上线成熟永续平台：Season 2 已开始、交易量巨大，非极早期。）, @dYdX（知名老项目：dYdX Chain 成熟运行并推进治理升级，非早期或打新对象。）, @edgeX_exchange（已上线大所：永续交易与 $EDGE 空投均已分发，50k 关注，非早期。）, @tradeparagon（已上线运行：在 Hyperliquid 上交易多种市场，无新 mint 或早期参与。）, @popdex_（已上线成熟平台：运行三个月、$2M 已返还用户，交易赛进行中，非早期。）, @risextrade（已上线运行：由 risechain 支持的永续/现货平台，38k 关注，非早期。）, @PhoenixTrade（已上线成熟平台：Solana 永续交易所，100+ 资产品种上线，36k 关注，非早期。）, @bulktrade（已上线成熟平台：多市场永续交易所，40k 关注，非极早期。）, @DROPALPHAA（纯转推无原创内容，无项目定位与官网，非官号）, @RiolaAdri58499（个人生活号，无项目定位与官网，非打新官号）, @ReemarhRee（NFT KOL/个人号，仅转发他人mint信息，非项目官号）, @moonsonglabs_（区块链/AI工程服务商，基础设施类，非打新项目）, @miracleinvxker（个人号，内容为个人吐槽与客服投诉，非项目官号）, @staycloakedxyz（隐私钱包/扩展已上线，属基础设施，非打新）, @supadex_（聚合交易/MCP基础设施，非打新项目，无发行信息）, @freesystemslab（斯坦福研究实验室，非加密打新项目）, @whalynxyz（链上分析工具，基础设施类，且官号0推文无预告）, @perptools（已上线perp DEX（DEXTools官方），老项目非极早期）, @firstholder_eth（免费NFT代领服务号，非项目官号，无打新发行）, @crypto_ninjas（加密新闻媒体号，非项目官号，CAS20仅科普解读）, @swarmiumio（AI agent swarm基础设施，非打新项目，无发行信息）, @Hansaonelysium（空号，0推文无官网无项目信息）, @extendedapp（已上线perp DEX并已发$XTEN，老项目非极早期）, @pacifica_fi（已上线perp DEX，老项目非极早期）, @Dog_Planet_ERC（老NFT/游戏项目，已发多代币，非极早期打新）, @OndoPerps（已上线perp DEX（Ondo技术），老项目非极早期）, @dYdX（知名老项目dYdX，已发币上线，非极早期）, @edgeX_exchange（已上线perp DEX并已发$EDGE，老项目非极早期）, @tradeparagon（已上线Hyperliquid永续产品，老项目非极早期）, @popdex_（已上线perp DEX，运营三个月，非极早期）, @risextrade（已上线perp DEX（RISE），老项目非极早期）, @PhoenixTrade（已上线Solana perp DEX，老项目非极早期）, @bulktrade（已上线perp DEX，老项目非极早期）, @DecibelTrade（已上线Aptos perp DEX，累计$10B交易量，老项目非极早期）, @Poly_Perps（Polymarket Perps已上线运营，老项目非极早期）, @QFEX（已上线perp DEX，老项目非极早期）, @Canborsa_DEX（已上线perp DEX，累计$100M交易量，老项目非极早期）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3115)：ufNext=948, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
