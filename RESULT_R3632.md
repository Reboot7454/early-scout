# RESULT R3632

- 时间：2026-12-28 22:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.371 -> 111.363 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1862 -> 1912 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=441, bytes=3042244)

## 新收录 (3 张)

- inkcasterr｜InkCaster｜@Inkcasterr｜台子/Meme｜focus:false｜links.x=https://x.com/Inkcasterr｜Ink链Farcaster铭文NFT与代币协议，官号仅1推且宣布即将上线、征集早期钱包，仍可参与
- inkhoppers｜InkHoppers｜@Inkhoppers｜打新｜focus:false｜links.x=https://x.com/Inkhoppers｜Ink链750个NFT免费mint项目，官号宣布申请正式开放，极早期且仍可参与
- polaris-pad｜Polaris Pad｜@Polaris_Pad｜GIWA｜focus:false｜links.x=https://x.com/Polaris_Pad｜GIWA上代币发射台，官方号宣布已上线Sepolia测试网，极早期仍可参与

## 观察 / 拒绝

- watch (2): @HumanBehindArt（官号0条推文、未见任何官方预告或mint/参与入口，仅官网与Discord线索，先列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态模块化代币发射台，官方号宣布测试网全面开放可创建并交易代币，极早期可参与）
- reject (29): @ianzinn081（个人NFT推广/KOL号，非项目官方，内容为allowlist推广和体育预测）, @CrazyMines_（BNB Chain P2E挖矿游戏，虽有waitlist/白名单预告但属游戏类，按规则不收）, @scexofficial（越南持牌加密交易所，已正式运营并做过模拟交易赛，非极早期未上线项目）, @theGeekyMidget（个人号，内容为音乐、文化与创业随感，与加密打新无关）, @QuanpegArt（$QPEG已在Ethereum开盘并发币上线，合约与流动性已部署，按规则已上线项目不收）, @MantaCatonInk（$MTCAT已在Ink链上线交易并公布CA，属已发币上线Meme项目）, @hashclave（Ink链后量子金库/钱包安全基础设施，合约已部署上线，属基础设施类排除）, @Oringold_（中文MEME叙事KOL，仅解读CAS20与概念角度，非项目官方号）, @amiasmg（QED Investors合伙人个人号，VC人士观点，非项目官方推特）, @ethnimbus（老牌以太坊客户端基础设施项目，已成熟运行，非极早期打新）, @QEDInvestors（老牌风投机构官方号，内容为金融科技研究，非打新项目）, @Bakxys（LayerZero Labs CBO个人号，转推为主，非新项目官方号）, @RatSOL_dev（Lean 4验证工具属开发基础设施，且社区代币$RATSOL已上线发币，不符合极早期可参与条件）, @LayerZero_Labs（LayerZero官方机构号，ZRO早已发币上线，属成熟老项目）, @blakecduncan（Alchemy工程师个人号，讨论AI代理与智能账户观点，非项目官方推特）, @LoopScale（Loopscale 是已上线的订单簿借贷协议，发币运行多年，非极早期可参与打新。）, @HalseyHuth（个人号（MoonPay/PayBox 开发者、Superteam ranger），非项目官方打新账号。）, @PayBox（PayBox 产品已全平台上线（iOS/Android/桌面/Web），属成熟钱包基础设施，无首发窗口。）, @kleffew94（个人号（x402 合著者），内容为 AI/Agent 观点，非项目官方打新账号。）, @HODLonAnubis（$HODL 已在 OFTFUN 发行并登陆 CoinGecko，属已发币上线项目。）, @AstraCoreGlobal（AstraCore Wallet 是已运营的成熟钱包产品，推文多为他人代币推广，自身无首发。）, @Anubis_Labs（Anubis 生态孵化与资本机构官方号，非可参与的打新/首发项目。）, @caleb_banister（LayerZero 联合创始人个人号，发推极少且无任何早期打新预告。）, @Rocket_Swap_（RocketSwap 是已在运行的多链 DEX，产品完善且无首发/认购窗口。）, @arilitan（前 LayerZero COO 个人号，仅转发与闲聊，非项目官号。）, @omniriskio（已上线运营的AI风险数据/分析工具（2026-03起、3500+推），非极早期可参与打新，属基础设施类。）, @CronosNetwork（Cronos公链官方号，CRO已流通上市的老项目，仅发网络升级/浏览器迁移公告。）, @ryanzarick（LayerZero Labs联合创始人兼CTO个人号，非项目官号，且主项目已上线。）, @SteakhouseFi（机构级DeFi金库与咨询业务，已成熟运营多年，无mint/预售等早期参与机制。）
- 404/失效 (3): @https, @marygooneratne, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3633)：ufNext=1912, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
