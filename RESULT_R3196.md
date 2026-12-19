# RESULT R3196

- 时间：2026-12-19 17:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 96（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 1 + 候选复核 50）
- GetXAPI: balance_total 128.963 -> 128.865 | spendUsdEst≈0.0940
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1881 -> 1931 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=20 nonNft=20 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2951334)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @mysterymeat（0x4Mica 团队成员个人号，宣布 x402 按次 RPC 内测开放注册并预告即将上线新东西，非项目官号，先列观察。）, @xlayer（空号 0 推文、无官网无简介，仅被第三方 WatchLink 提及，无法确认官方项目身份，先列观察。）
- reject (23): @blitzkrieg1999（土耳其 NFT 玩家个人号，仅转推第三方 mint/allowlist 与推荐链接，非项目官号。）, @MazeOfGains（Ink 链迷宫游戏 MoG 官号，游戏已上线并有历史玩家，属规则排除的游戏类。）, @saprmarks（Anthropic 可扩展监督负责人个人号，AI 安全政策讨论，与加密打新无关。）, @EminAhmadov14（土耳其加密 KOL 个人号，多项目推广并带返佣/推荐码，非项目官号。）, @alecwilcock（ElevenLabs 社媒员工个人号，AI 语音产品内容，无加密打新要素。）, @srijitiyer（斯坦福 AI 研究学生个人号，分享 AI 实验与活动，非加密项目。）, @harborframework（AI Agent 评测开源框架官号，无代币与打新要素，属基础设施类不收。）, @skynetinusol（Solana meme $SKYNETINU 相关号，代币已在 pump 发行（bio 附合约），非极早期未开盘项目。）, @p0kadevil86（个人号喊单已上线的 Solana $Donut 代币，非项目官号、无仍可参与的早期发行。）, @LayerZero_Labs（LayerZero Labs 已上线并发行 $ZRO 的成熟项目官号，最近一条是购买 ZRO 的财务公告，并非新首发，不能算极早期可参与。）, @caleb_banister（LayerZero 联合创始人个人号，发帖内容是日常闲聊，属于个人号，也不涉及可参与首发。）, @arilitan（前 LayerZero COO 个人号，仅 2 条原创，转推为主，无任何新项目或参与入口。）, @amiasmg（QED Investors 合伙人个人号，推文多为金融科技评论与 Linkedin 外链，不属于项目官方号。）, @QEDInvestors（QED 是成熟金融科技风投机构官号，发帖内容是行业报告与播客，不涉及项目首发。）, @Bakxys（LayerZero CBO 个人号，宣布 ATLAS 已经 live，属于已上线产品，不算新建卡机会。）, @blakecduncan（Alchemy 工程师个人号，发言集中在以太坊升级、后量子等话题，属于个人号，且不属于新项目首发。）, @LoopScale（Loopscale 是已在 Solana 主网上线，并运行多款金库的借贷协议，属于成熟老项目，且是基础设施，不收录。）, @HalseyHuth（PayBox 相关个人号，推文多为对其他项目与验证码项目的推荐，属于个人号，且不是官号首发。）, @PayBox（PayBox 的 App 已上架 App Store、Google Play、桌面与网页，属于成熟产品，不是极早期可参与的打新项目。）, @omniriskio（AI 行情分析工具号，推文为泛行情观点，无任何 mint/预售/白名单等可参与入口，非可打新项目。）, @ryanzarick（LayerZero Labs 联合创始人个人号，LayerZero/Zero 均已上线发币，属个人号与老项目，不收。）, @SteakhouseFi（成熟 DeFi 金库策展机构，产品早已上线运行，属老项目/基础设施，无早期参与入口。）, @reservoir_xyz（收益金库产品已上线运行多月、TVL 上千万，属老项目，无早期铸造/参与机会。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3197)：ufNext=1931, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
