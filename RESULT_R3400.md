# RESULT R3400

- 时间：2026-12-23 23:42 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.82 -> 115.815 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2730 -> 2780 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=83 nonNft=83 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=380, bytes=2915539)

## 新收录 (2 张)

- caulitrade｜Cauli｜@caulitrade｜打新｜focus:false｜links.x=https://x.com/caulitrade｜官号仅 1 条推文即宣布 Solana 开放测试即将上线并招募早期用户，极早期可参与。
- calamaridex｜Calamari｜@CalamariDEX｜台子/Meme｜focus:false｜links.x=https://x.com/CalamariDEX｜官号仅 1 条推文、极早期，官网 calamari.trade 定位 INK 链 DEX，属极早期发射台/交易台。

## 观察 / 拒绝

- watch (1): @redactpad（bio 自称 private token launchpad 且极早期，但官号 0 推文、无任何预告或参与入口，暂列观察。）
- reject (31): @uncensoredlab（AI 聊天/研究工具，非加密打新或发射台，无代币或 mint 线索。）, @autobrik（个人号，内容为机器人研究，非加密打新项目。）, @snappai_（体育赛事模拟/博彩类 AI 产品，非加密打新，无代币或 mint。）, @WhaleFinance（行情新闻聚合号，非打新项目，无代币或 mint。）, @rybinfx（个人系统艺术家账号，作品为生成艺术，非加密打新项目。）, @KazzYuzaNFT（个人 KOL/交易员账号，内容为交易心得与项目点评，非项目官号。）, @Bheem_Lounge（交易信号/社区群组账号，非打新项目，无代币发行。）, @squidpunk_nft（2019年的老 Polygon NFT 集合号，近期仅群发参与他人 mint 验证与转发，不是新项目官号。）, @DAMM_Capital（量化 DeFi 资管已上线运营（ARGt 上 Morpho、企业债 RWA），无 mint/预售或早期参与入口。）, @amiasmg（QED Investors 合伙人个人号，内容为金融科技/风投观点，非项目官号亦无打新。）, @ZKGraph（跨链发射协议但已上线 Solana/Starknet 并已发币（锁仓至 2028），属已发币上线项目。）, @mdtoukib34567（TapeOut 生态内容创作者/大使个人号，连发推广贴，非项目官方账号。）, @QEDInvestors（老牌 Fintech 风投基金官号，仅行业报告与活动，无代币或发射计划。）, @Testnetly（2021 年起运营的测试网聚合/教程站，每日推荐他人测试网，自身无新发行。）, @Peplord（PulseChain/HEX 生态分析型 KOL，纯行情与观点内容，非项目官号。）, @SIMANLABS（加密孵化/营销服务公司号，内容为合作公告与线下活动，无自身代币发行。）, @DenariaFinance（Arbitrum 上的永续合约 DEX 已上线运营，当前为交易赛事营销，无 mint/预售。）, @Bakxys（LayerZero Labs CBO 的个人号，仅 4 条原创多为转推/公司口径发言，非独立极早期项目官号，ZRO 早已发币。）, @CrusherHODL（PulseChain 生态个人 KOL，原创内容为喊单与链上分析，非项目方官号，也无任何可参与的早期发行。）, @LayerZero_Labs（LayerZero Labs 官方号但 ZRO 早已上线流通、公司体量成熟，非极早期可参与项目，且仅 2 条原创为公司增持公告。）, @dr_pegger（PulseChain 生态个人分析师/博主，内容为宏观与叙事喊单，非项目官号，无早期发行信息。）, @guac_gg（GUACamole 为已上线运营的 Solana DeFi 应用且 $GUAC 早已发币流通（1.8 万粉、万条推文），新推的 $CHIPS 也官方明确为已发实验 showcase 代币，非极早期机会。）, @VexicanHexican（HEX/PulseChain 社区个人党争型 KOL，内容为口号与社群动员，非项目官号，无可参与早期发行。）, @blakecduncan（Alchemy 工程师个人号，讲智能账户/量子抗性与行业观察，属个人开发者账号，非极早期项目官号。）, @DeFiTriggs（PulseChain 个人喊单号（多为转推），内容为 $pDai/$PCOCK 等既有资产口号，非项目方官号，无早期发行。）, @yourfriendSOMMI（头部加密 YouTube KOL 个人号，内容为行情与情绪评论，非项目官号，也不存在可参与的早期发行。）, @LoopScale（Loopscale 为 Solana 上已上线运营的订单簿借贷协议（3.6 万粉、多产品与安全事件公告），非极早期项目，无 mint/预售/白名单机会。）, @HalseyHuth（这是个人号（PayBox 创始人/前投资人），不是项目官方号；推文多为行业评论和转发，不属于打新收录范围。）, @PayBox（PayBox 作为 AI Agent 钱包产品已上线 iOS、Android 和桌面端，不是极早期；官方账号没有 mint、预售或代币预告。）, @kleffew94（这是个人号（x402 合著者、前 Coinbase 人员），主页以转推和个人生活内容为主，不是项目官方号。）, @Auto_Router（AutoRouter 是 AI 模型路由与订阅复用工具，产品已上线，不是打新项目；官方账号也没有代币或 mint 预告。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3401)：ufNext=2780, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
