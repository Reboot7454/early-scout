# RESULT R3744

- 时间：2026-12-31 08:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.742 -> 108.742 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1228 -> 1278 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=417, bytes=3023990)

## 新收录 (1 张)

- promptfi-app｜Prompt｜@Promptfi_app_｜打新｜focus:false｜links.x=https://x.com/Promptfi_app_｜官号仅 2 条推文、fol=5，官号自宣 $PROMPT 刚在 X Layer 上线，极早期仍可参与

## 观察 / 拒绝

- watch (4): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上基于 Uniswap v4 的官方代币发射台，官号 2026-11-30 新建仅 20 条推文，平台功能已上线仍可参与发币）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号明确 Pre-TGE、闭测可加入、Season1 空投进行中，代币未发仍可参与）, @syntral_（AI 代理目录产品，账号 12-24 新建成、非常早期，但没有代币、mint 或白名单等任何可参与机制，暂列观察）, @ZeroScanNet（Zero 链第三方社区浏览器，12-04 新建成且更新频繁，但没有代币、mint 或白名单等参与机制，暂列观察）
- reject (29): @123_capital（该账号是数字资产做市商兼量化交易机构，推文仅为订单簿深度研究，没有代币、铸造或预售预告，不属打新。）, @Bullishboyx（该账号是个人 NFT 与社区 KOL，推文只是白名单名额抽奖和转发，不是项目官方账号。）, @farmingdotfun（该账号是 farming MMO 游戏官号，自述无 token、无空投；游戏类仍不收录。）, @airdropfamer_（该账号是空投与协议研究类内容创作者（KOL），不是项目官方账号。）, @TheBlackZedef（该账号是个人 NFT 收藏与晒图号，只讨论他人 NFT 和 meme 比赛，不是项目官方账号。）, @Theendin_（该账号是个人交易与研究博主，内容为替 @prophubpro 做推广抽奖及代币机制解读，不是项目官方账号。）, @prophubpro（该账号是预测市场自营交易（prop firm）服务，已上线运营并发放百万美元级挑战活动，不属于极早期仍可参与的打新。）, @degenscenes（该账号是 NFT alpha 聚合与个人 KOL 号，只是转述他人项目（如 Ink 上 ALAN）信息；非项目官方账号，不宜建卡。）, @zacodil（该账号是 NEAR 生态安全研究者个人号，内容为 Bittensor 被黑事件技术复盘，不是打新项目。）, @arminbuilds（该账号是 OpenAI 员工个人号，内容为行业见闻与个人人情致谢，没有项目预告，也不是打新项目。）, @Treggs6（个人账号（Seedplex 相关），非项目官号，无官号打新/预售预告）, @0xmehmeth（个人账号，仅转推并晒 flipmoney 等待名单排名，无项目官号行为）, @amiasmg（QED 合伙人个人账号，仅转推观点，无项目打新预告）, @QEDInvestors（老牌风投机构官号，内容为金融科技行业研究，与打新无关）, @interlinkAg（官方大使个人号而非项目官号，$ITLG 挖矿/质押已运行且已上交易所，非极早期新盘）, @Bakxys（LayerZero CBO 个人账号，ATLAS/ZRO 已上线成熟，无新打新预告）, @LayerZero_Labs（LayerZero Labs 官方号，但 ZRO 早已发币上线属老项目，仅 2 条推文无新发行）, @blakecduncan（Alchemy 工程师个人号，讨论智能账户与 EIP，无任何打新或代币预告）, @LoopScale（已上线的 Solana 订单簿借贷协议，成熟产品非早期打新）, @HalseyHuth（Paybox/Moonpay 团队成员个人号，谈 AI 与 x402，无打新信号）, @PayBox（AI agent 钱包产品多端已上线（45K 关注），成熟产品非早期打新）, @newgodev（代币安全研究员个人号，开源工具分享，无打新信号）, @kleffew94（个人号，x402 联合作者，分享 agent 界面观点，无打新信号）, @caleb_banister（LayerZero 联创个人号，零散推文，无打新或发币预告）, @arilitan（前 LayerZero COO 个人号，官方原创极少，无项目或代币预告）, @zksecurityXYZ（审计研究公司官号，发布技术研究，无任何打新或发币预告）, @0xTugg（pair.fund 工程师个人号，提到在 GIWA/LitecoinVM 上建 infra，无具体打新预告）, @AnubisLayer1（L1 主网 4 月已上线，运行 9 个月并有 DEX 交易量，不是早期项目，也没有新一轮发行或 mint 可参与）, @omniriskio（AI 风险情报内容号，没有代币或 mint 预告，且自 6 月起停更半年，无可参与窗口）
- 404/失效 (3): @marygooneratne, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3745)：ufNext=1278, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
