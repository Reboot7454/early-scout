# RESULT R3750

- 时间：2026-12-31 11:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.683 -> 108.682 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1528 -> 1578 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=56 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=409, bytes=3015373)

## 新收录 (2 张)

- get-revuto｜Revuto｜@get_revuto｜挖矿｜focus:false｜links.x=https://x.com/get_revuto｜官号确认 R 代币挖矿将于 2027-01-01 在 Solana 上线，仍可邀请制参与，属极早期可参与，收录。
- scrignohq｜Scrigno｜@ScrignoHQ｜打新｜focus:false｜links.x=https://x.com/ScrignoHQ｜X Layer 抗量子 AI 金库项目官号，12-28 起官号自行预告「testnet 已跑、coming soon」，12-30 代币上线极早期、主网 1 月才有，仍可参与。

## 观察 / 拒绝

- watch (1): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 PRE-TGE 空投 Season 1 与封闭测试进行中，仍可参与，收录。）
- reject (31): @farmingdotfun（游戏MMO，非打新项目，且官号自称无代币无空投）, @airdropfamer_（内容创作者/KOL号，非项目官号）, @TheBlackZedef（NFT收藏/晒图个人号，无项目预告）, @Theendin_（个人KOL号，内容为推广与评论，非项目官号）, @prophubpro（预测市场prop firm，已上线运营，非极早期打新）, @degenscenes（NFT资讯/聚合KOL号，非项目官号）, @zacodil（NEAR生态研究者个人号，非项目官号）, @arminbuilds（OpenAI员工个人号，非加密打新项目）, @UdyHighs（个人号，推广已发币$EMU/$STONK，非极早期）, @hiiinternet（个人号，内容为日常闲聊，非加密项目）, @232（个人号，内容为 AI/日常闲聊，非项目官号，不收。）, @Treggs6（个人号以观点评论为主，非项目官方账号，不收。）, @caissonone（X Layer 发射台官方 $ONE 已发币上线并运营中，非极早期仍可参与的新开盘，不收。）, @Kascade_Network（区块链基础设施项目，仅 1 条原创预告，基础设施类按规则不收。）, @amiasmg（QED Investors 合伙人个人 VC 号，非项目官号，不收。）, @0xjerrrry（个人 KOL 交易讨论号，非项目官方账号，不收。）, @CocoroShibaCoin（BNB Chain 迷因币已公平发射上线并公布合约地址，非极早期可参与新开盘，不收。）, @QEDInvestors（风投机构官号，非加密打新项目，不收。）, @hashdex（Hashdex 是 2018 年成立的加密指数 ETF 资管公司官号，发的是巴西市场基金营销与年度展望，非极早期打新项目。）, @Bakxys（LayerZero Labs CBO 的个人号，发布的是公司/合作伙伴观点，非项目官方号也不属于极早期新标的。）, @LayerZero_Labs（LayerZero Labs 公司官号，ZRO 早已上线并在二级市场增持，仅 2 条公告，无早期参与空间。）, @AtlasPool_io（AtlasPool 是已上线运营的 BTC 独立矿池（基础设施），无代币首发/空投/白名单等极早期参与入口。）, @blakecduncan（Alchemy 工程师个人号，内容是技术评论与以太坊升级观察，非项目官方号。）, @wangjunjieGG（中文 Web3 投研 KOL 个人号，转发/参与 GIWA、Ronin 等他人项目 mint，非任何项目官方号。）, @LoopScale（Loopscale 是 Solana 上已成熟运营的订单簿借贷协议（36K 粉），推文为新金库上线与风控，非极早期打新。）, @HalseyHuth（个人号（MoonPay/PayBox 团队成员、Superteam Ranger），发的是行业观察与个人推荐，非项目官方号。）, @PayBox（PayBox 是已上线的多端 AI 代理钱包产品（45K 粉、iOS/Android/桌面全上线），无代币首发或早期白名单窗口。）, @newgodev（个人安全研究员账号，发的是自研开源工具（渲染/Chrome 调试），非项目官号也无任何代币/开盘/空投预告。）, @kleffew94（个人投资/研究号，讨论 agent 界面与 x402，无项目官号、无代币发行或早期参与入口。）, @caleb_banister（LayerZero Labs 联创个人号，LayerZero 与 ZRO 早已上线，属老项目且本人是个人号。）, @arilitan（前 LayerZero COO 个人号，近半年仅两条原创，无项目官号、无早期可参与机会。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": "err"}
- 下一轮轮换 (R3751)：ufNext=1578, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
