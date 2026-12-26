# RESULT R3523

- 时间：2026-12-26 16:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 116（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 42）
- GetXAPI: balance_total 114.007 -> 114.005 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2646 -> 2696 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=15 nonNft=12 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=29)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2998275)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @arbarbhype（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（关注 24、推文 8、建号 2026-12-24），简介明确称在 @Enter_Elysium 上构建套利基础设施，并已发「soon」预告；按新收录门槛，早期官号预告照收）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的模块化代币发射台，官号称 testnet 已全面开放，可建币、交易；处于极早期且仍可参与，归入「台子/Meme」）, @Deoksangi（GIWA 链官方吉祥物号，发布内容为 GM、活动图与品牌宣传，没有 mint、白名单或预售入口，暂不做新卡）, @FukuchanETH（Kabosumama 救助犬梗 Meme 号，$FUKU 代币已在传播交易，无 mint、白名单或新参与窗口，列为 Meme 观察，不作新卡）
- reject (17): @karnsaroya（个人号，是已成型的再保险/RWA 公司 Re 的 CEO，发推内容多为行业观点，没有极早期 mint 或可参与窗口）, @didi_xbt（个人 KOL 号（推文 15 万条），主要分享 AI 提示词、漏洞赏金工具和交易所邀请链接，并非项目官号）, @PlotsOnSolana（Solana 第一人称农场游戏（游戏类不收），官号明确声明无 mint、无代币、不连接钱包，无参与入口）, @liquidity4yew（无简介个人号，内容为生活吐槽与空投闲聊，没有项目发行或参与线索）, @safishamsii（AI 代码上下文公司 Graphify 的创始人个人号，面向开发者 SaaS，与加密打新无关）, @icelakka（个人号，发推多为填写邀请码、申请 alpha 白名单和注册撸毛活动，并非项目官号）, @Tokenized99（Pi 社区推广号，批量发多个手机挖矿 App 邀请码，非项目官号，无自有打新。）, @LibertySwapFi（PulseChain 上已上线 DEX/Launchpad 且 $PCOCK 已流通，属已发币老项目，非极早期。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新完全无关。）, @Avimanyutwt（个人号，bio 仅自称 stealth 创业，帖文为 AI 工具福利推广，无具体项目官号与开盘线索。）, @3d_punk（NFT 艺术家个人号，唯一销售帖为 10 月旧白名单活动，非极早期新项目官号。）, @deanhollis99（低质个人水号，发 bounty 平台返利链接并顺带提及 Nara/RocX，非项目官号。）, @weichixuyan（中文 TapeOut 日报 KOL/媒体号，附交易所返佣链接，非项目官方推特。）, @Jiajia_OKX（OKX 官方社区大使个人品牌号，内容为直播抽奖与科普，非新项目。）, @BitGoldKnight（中文 TapeOut 生态 KOL/长文创作者，$BEM 已流通，属解读媒体号不收录。）, @EMPEROR158519（TapeOut 社区成员/KOL 个人号，转述 Chipet 等第三方内容，本身非项目官号。）, @xing8047（该账号是个人 KOL 观点号（仅一条原创且为短链，其余为转推），并非项目官方账号；其谈及的 TapeOut/$BEM 早已上线交易，因此没有新建资产或新开盘信息可供参与。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3524)：ufNext=2696, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
