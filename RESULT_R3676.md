# RESULT R3676

- 时间：2026-12-29 22:17 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.861 -> 109.857 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 945 -> 995 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=461, bytes=3072352)

## 新收录 (4 张)

- inkbitsv4｜inkbits｜@inkbitsv4｜打新｜focus:false｜links.x=https://x.com/inkbitsv4｜官号极早期（tw=2, fwing=3），明确宣布在 Ink 上 launching soon 的交互终端收藏品铸造，仍可参与。
- jar-monk｜JAR MONK｜@jar_monk｜打新｜focus:false｜links.x=https://x.com/jar_monk｜官号极早期，宣布 Ink 上 Mint soon 且免费 mint、WL open，仍可参与。
- iamselfagent｜Kosmo Protocol (Self Agent)｜@iamselfagent｜台子/Meme｜focus:false｜links.x=https://x.com/iamselfagent｜Kosmo Protocol 官方AI代理号，多链代币发射台，仍处早期可参与，属发射台/打新。
- livermore-vault｜Bastion / $BAST｜@Livermore_vault｜挖矿｜focus:false｜links.x=https://x.com/Livermore_vault｜官号仅8条推文的极早期BNB Chain $BAST竞价挖矿新盘，升级后的48h拍卖轮已上线且仍可参与，0.1 BNB起。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上模块化代币发射台官号，官号自曝测试网已全面开放、可创建并以 $DOGE 交易代币，极早期且仍可参与。）, @luciaprotocol（AI 营销基础设施，闭测+Pre-TGE 空投进行中但非打新/发射项目，基础设施类先列观察。）
- reject (28): @Index_inds（房地产指数基础设施，USHP 产品已 live，无公开 mint/白名单参与入口，且属基础设施。）, @0zerocall（个人艺术家账号，主要转发 Ordinals 已上线合集，非项目官号且非早期可参与。）, @Abdulwasih01（个人账号，仅转推和零散项目互动，无项目官方公告或可参与 mint。）, @Ariitoryt（个人 AI 内容创作者账号，分享 Claude 教程/免费素材，与加密打新无关。）, @ibraweb3（Giveaway KOL 账号，推广第三方 NFT mint，非项目官方号。）, @OmegaXReview（个人账号，发布随机观点与 meme，无项目或 mint 信息。）, @MOSS_Create（AI 视频/图像创作平台官号，非加密打新或可参与 mint。）, @darshanraju（个人账号，讨论创作者生态与 X 产品，无项目 mint。）, @0xDaaa（个人打新KOL号，非项目官号，按规则不收。）, @amiasmg（QED Investors合伙人个人号，VC投资人，非项目官号。）, @OnChainGm（已上线多链水龙头/桥接工具平台，非极早期打新项目。）, @Mojito_cx（个人链上交易员KOL号，非项目官号。）, @Treggs6（个人号，Seedplex/Launch to Seed相关但为个人身份，非项目官号。）, @QEDInvestors（老牌VC机构号，非打新项目。）, @0xbai（个人打新/撸毛KOL号，非项目官号。）, @GemtoolsX（代币已在Xeris launchpad上线并公布CA，已发币上线，非极早期。）, @Bakxys（LayerZero Labs CBO个人号，非项目官号。）, @ForesealFi（$FSEAL 已于 12-28 在 Ink 上线发币，按规则已发币上线项目不收。）, @LayerZero_Labs（ZRO 已是成熟大市值资产，该号仅发回购公告，非极早期新项目。）, @Reboottttttt（个人打新 KOL 账号，非项目官方推特，无自有发行项目。）, @blakecduncan（个人号（Alchemy 工程师），非项目官方推特。）, @LoopScale（Solana 借贷协议已长期运营、3.6 万粉，属成熟项目非极早期。）, @HalseyHuth（个人号（MoonPay/PayBox 团队成员），非项目官方推特。）, @PayBox（AI Agent 钱包产品已在 iOS/Android/Web 上线，属成熟基础设施非早期打新。）, @kleffew94（个人号（x402 联合作者/投资人），无自有项目发行。）, @HODLonAnubis（已发行$HODL并上线CoinGecko，仅做logo更新、PFP投票与官网刷新，无新参与窗口。）, @AstraCoreGlobal（多链钱包与DEX基础设施，非新项目发行，推文主要是钱包功能宣传和第三方白名单导流。）, @Karlsen_Labs（已上线运行的PoW公链并流通$KLS，属老项目，推文仅发布节点/AI功能与2027路线图。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3677)：ufNext=995, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
