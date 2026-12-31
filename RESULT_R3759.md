# RESULT R3759

- 时间：2026-12-31 16:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.6 -> 108.594 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1978 -> 2028 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=3005978)

## 新收录 (1 张)

- aeron-network｜AERON｜@aeron_network｜打新｜focus:false｜links.x=https://x.com/aeron_network｜极早期项目官号（6 条推、21 粉、昨日建号）：AI agent 支付层 $AERON 已在 Xeno 发射台刚上线并附 CA，仍可参与。

## 观察 / 拒绝

- watch (6): @seenaNFT（像素艺术家个人号为 @OtherkingdomNFT 做白名单推广，非项目官号，属第三方提及只列观察。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上的极早期代币发射台/交易终端官号（tw=23、fwing=6、2026-11-30 建号），平台仍可创建与交易代币，属早期发射台收录范围。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自证处于 pre-TGE：Season 1 空投进行中、closed beta 开放加入、TGE 定于 2027 Q1，属官号预告且仍可参与的早期项目。）, @syntral_（2026-12 新建官号、有官网并多次更新，为 AI agent 目录产品，但无代币/铸造信号，列入观察。）, @ZeroScanNet（Zero(LayerZero)链第三方社区浏览器，工具型无代币/铸造，先观察。）, @TheAntAcademy（2022 年老 NFT 教育号，运营 $TAA 且将开主系列 NFT mint(GTD)，非极早期且无明确钟点，暂观察。）
- reject (27): @RAIZ_75（时间线 19 条全为转推零原创，仅挂 GMGN 返佣链接，非项目官号也无发射线索。）, @thenrthfox（20 条全为转推零原创，个人像素艺术家 KOL 号，无项目官号预告。）, @0xnag1（个人 KOL 吐槽/交易观点号（Creative Director @Chibbywrld），无项目官号属性与发射预告。）, @spark888（中文 KOL 打土狗复盘与行情评论为主，个人号非项目官号，无自身 mint/预售预告。）, @Franky7（个人交易/生活杂谈号（自称在 @polymarket 交易波动率），内容为赛事与活动转推，无项目预告。）, @MMMusol（AI/美股宏观个人观点号（Founder of @SWUFEBA 个人身份），内容为 AI 技巧与随笔，无加密项目发射。）, @bibisister0508（社区个人号/钱包大使，内容为日常与行情、他人代币讨论，无自身官方 mint/白名单预告。）, @sr_faucet（Solana pump.fun meme 代币已发币上线且已近 6 万持仓，非极早期未开盘项目。）, @Treggs6（个人 KOL 号（@Seedplex_io 成员），推文是投资观点与 Launch to Seed 评论，非项目官号，也无自身可参与的早期发行。）, @saturn_credit（已上线运行的链上结构化信贷/收益产品，官号只发周度分配与 Pendle/Morpho 部署公告，无早期发行或参与窗口。）, @ZimbabweReview（津巴布韦经济/矿业政策新闻媒体号，非加密项目官号，无任何加密打新或挖矿参与入口。）, @newgodev（Web3 安全研究员个人号，内容为开源工具与审计讨论，无项目官方发行或可参与窗口。）, @deltaausd（已上线运行逾月的收益型稳定币产品（TVL 长期 $34 万），推文只有 APR/TVL 播报与进行中的小额空投，无早期发行预告。）, @zksecurityXYZ（密码学审计与安全研究公司官号，属基础设施/服务方，无任何代币发行或早期参与窗口。）, @0xTugg（工程师个人号，内容是个人项目 @pairdotfund 的日常与玩梗，无官方发行、白名单或可参与入口。）, @noir_wallet（隐私钱包已上线运行（v2.3.2 可安装）、属基础设施类，官号只做版本更新与量子/黑客松话题，无代币发行或早期参与预告。）, @chulunyang1（个人 AI 羊毛/返佣号，晒各类推荐链接，非项目官号且无打新机制。）, @xariaskye（个人返佣/推荐链接号，非项目官号，无打新内容。）, @AnubisLayer1（EVM L1 主网已于 2026-04 上线、9 个月运营且链上 DEX 量排名前列，属成熟老项目非极早期。）, @mfanyu17（个人行情/宏观分析 KOL，非项目官号，无打新内容。）, @daishiping1166（TapeOut 生态个人/KOL 号，非项目官号，无独立打新事件。）, @Fantoumi（Doge/Shibu 主题个人艺术家，$SHIBU 为老 meme 项目，非极早期打新。）, @EMPEROR158519（TapeOut 社区成员/分析师个人号，非项目官号，无独立打新事件。）, @redemptionarcc（个人号，频繁喊单 Solana pump.fun 已上线 meme（$GRIFFAIN 类比），并不是项目官方账号，也没有新盘或参与入口。）, @Chinedux8ia（属于尼日利亚本地社会话题个人号，内容与加密打新完全没有关系。）, @xing8047（这是 TapeOut/BEM 的社区个人号或散户观点号，不是项目官号，也没有可参与的新盘。）, @0xvietnguyen（属于加密资讯或数据类 KOL 的整理号，讲的是已上线项目、空投复盘和黑客事件，没有官方项目。）
- 404/失效 (3): @https, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3760)：ufNext=2028, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
