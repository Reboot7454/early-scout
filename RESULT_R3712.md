# RESULT R3712

- 时间：2026-12-30 16:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.271 -> 109.268 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2745 -> 2795 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=455, bytes=3071975)

## 新收录 (3 张)

- qntm-sol｜QUANTUM｜@qntm_sol｜打新｜focus:false｜links.x=https://x.com/qntm_sol｜官号仅 6 推、2026-12 新建，定位 Solana 私密现货与 AI 代理交易，已开 Wave 1 早期访问任务且仍在 48h 参与窗口。
- onlineelves｜Chronically Online Elves｜@OnlineElves｜打新｜focus:false｜links.x=https://x.com/OnlineElves｜官号发布 FREE MINT 白名单开放预告，极早期仍可参与
- scionwallet｜Scion Wallet｜@ScionWallet｜打新｜focus:false｜links.x=https://x.com/ScionWallet｜极早期钱包项目官号，明确发布 waitlist coming soon 预告且仍可参与，符合新收录两条。

## 观察 / 拒绝

- watch (2): @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上发射台公测中，官号预告主网临近，极早期可参与）, @FX100Perp（perp 交易平台官号，公开测试网已运行 20 周、钱包超 12 万，非极早期，列观察不建卡。）
- reject (29): @singularity_bly（个人科普账号（数学与 AI 解读），无项目、无代币、无 mint，不是打新项目官号。）, @JLunglhofer（Coinbase 首席安全官个人号，发布安全与后量子新闻，非打新项目。）, @SpringFallGame（独立游戏开发日志（RPG 殖民地模拟），游戏类不收录，且无代币或 mint。）, @bombawayio（$BWAY 已于 12-29 在 Pumpfun 发币上线且游戏已开放，属已上线项目不收录。）, @LilCilu（漏洞赏金技巧类 KOL 号，仅做教程与赏金情报分享，非项目官号。）, @LQDmanzana（2024 年成立的 RWA 地产平台，平台代币 LQDM 已存在，当前只是合规科普帖，无新预售/早期发行。）, @vickkypure（加密货币大 V 个人号，转推为主，内容为行情、博彩与笑话，非项目官号。）, @bengrabiner（澳洲 VC Sidestage 投资人个人号，无项目代币或发行活动。）, @AlexJRank1n（January Capital 投资人个人号且全为转推、无原创，非项目官号。）, @Treggs6（个人号，讨论代币经济与项目推广，非项目官号）, @amiasmg（QED 投资人个人号，无项目官号预告）, @OnChainGm（已上线多链工具平台，非极早期打新）, @Karlsen_Labs（已发币上线老项目，PoW 挖矿生态）, @LibertySwapFi（已上线 DEX 老项目，非极早期）, @luciaprotocol（已发币并有 TGE 计划，非极早期）, @QEDInvestors（VC 机构号，非打新项目）, @mdadnankabir575（个人推广号，非项目官号）, @clanker_world（两年前已上线的成熟 Base 代币发射台，非极早期且无新发行参与窗口，按规则不收。）, @Bakxys（LayerZero 高管个人账号，非项目官方号，按个人号不收。）, @Tokenized99（Pi 与手机挖矿类推广 KOL 号，多项目返佣推广，非项目官方号，按个人/KOL 不收。）, @LayerZero_Labs（LayerZero 企业官号但品牌为老项目且 $ZRO 已上线，无极早期可参与机会，不收。）, @blakecduncan（Alchemy 员工个人技术账号，非项目官方账号，按个人号不收。）, @0xOBSlDlAN（加密行情与宏观新闻解读 KOL 号，非项目官方发行方，纯资讯号不收。）, @LoopScale（Solana 借贷协议官号，产品已长期运营并推收益金库，非极早期，不收。）, @HalseyHuth（MoonPay/PayBox 相关个人号，非项目官方发布，按个人号不收。）, @PayBox（PayBox 是已上线的多端 AI Agent 钱包和支付服务（iOS、Android、桌面端和 Web 均已可用），官号推文提到「warming up for 2027」，但没有 mint、预售或空投开放指引；这属于已上线的基础设施产品，并非极早期可参与的打新项目，因此不收录。）, @kleffew94（这是个人账号（已注明「kevin」，简介提及 @x402 合著者、前 Coinbase AI GTM，账号为 @kleffew94），推文都是个人技术观点和转发，没有项目官方预告或可参与的 mint、预售信息，因此不收录。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，推文只有「accurate」这类闲聊、表情图与表情符号，未发布任何 mint、预售或上线公告，因此不收录。）, @arilitan（这是个人账号（简介为「Nanny and Dogwalker」，提到曾任 @layerzero_labs COO 和 @theathletic CPO），原创推文仅两条旧帖，没有项目预告或可参与的 mint、预售信息，因此不收录。）
- 404/失效 (2): @berkemudi, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3713)：ufNext=2795, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
