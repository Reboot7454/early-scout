# RESULT R3720

- 时间：2026-12-30 20:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.136 -> 109.133 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 28 -> 78 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=445, bytes=3060747)

## 新收录 (3 张)

- thecrownwrit｜Crownwrit｜@TheCrownwrit｜打新｜focus:false｜links.x=https://x.com/TheCrownwrit｜极早期官号仅1推，发布预告视频并称 Coming soon，符合官号预告收录。
- hookspacefun｜Hookspace｜@hookspacefun｜打新｜focus:false｜links.x=https://x.com/hookspacefun｜极早期官号，测试网已开、WL/GTD 开放，仍可参与，符合收录。
- saltycrew-ink｜Salty Crew｜@SaltyCrew_ink｜打新｜focus:false｜links.x=https://x.com/SaltyCrew_ink｜极早期官号仅2推，官号确认 MINT DAY 12月30日 22:00 UTC，仍可参与。

## 观察 / 拒绝

- watch (5): @interlinklabsas（官方挖矿项目，已有 ITLG 分发和节点排名，并非极早期新盘，列观察）, @HumanBehindArt（官号零推文，无任何 mint 或预售预告，只有创始人个人号提及，先观察）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号已开放 pre-TGE 空投第一季与封闭 beta，TGE 定于 2027 Q1，仍可参与）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发币发射台，测试网已开放，仍可参与创建和交易，官方账号活跃）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上的募资发射台官号，公开 beta 进行中、主网临近，仍可参与，属极早期发射台，予以收录。）
- reject (26): @justsaksss（NFT 抽奖/KOL 推广号，非项目官号，无自身可参与打新。）, @Qromerolauro（个人开发者谈 AI agent 工具，非加密打新项目官号。）, @Jeetius（Meme 交易喊单 KOL，非项目官号。）, @INKpawnFi（已上线运行的 NFT 借贷协议，非极早期未开盘项目。）, @bloodclientapp（Solana 客户端基础设施，非打新/发射台项目。）, @MrCampbell（Ink Foundation CMO 个人号，非项目官号。）, @Gabyyweb3（AI/链上数据 KOL 媒体号，非项目官号。）, @Treggs6（个人账号，仅发布项目和个人观点，并非项目官方推特）, @amiasmg（QED 投资人个人账号，与打新无关）, @OnChainGm（多链水龙头与跨链桥聚合平台，属成熟工具基础设施，并非极早期打新）, @QEDInvestors（风投机构官方账号，不涉及打新）, @Bakxys（个人账号，LayerZero CBO，非项目官方号）, @LayerZero_Labs（LayerZero 已发币上线多年，属老项目，且该号仅 2 条推文）, @blakecduncan（Alchemy 工程师个人号，非项目官方推特，也无发行/参与窗口。）, @LoopScale（已上线运营的 Solana 订单簿信贷协议，多市场与金库已在运行，非极早期打新。）, @HalseyHuth（Moonpay/PayBox 员工个人号，非项目官号，无早期参与窗口。）, @PayBox（AI Agent 钱包已全平台正式上线并商用，属已上线产品，无打新/早期参与窗口。）, @kleffew94（个人号（x402 作者、前 Coinbase），非项目官方推特。）, @0xOBSlDlAN（加密新闻与宏观日报搬运 KOL 号，无自有项目发行或参与路径。）, @caleb_banister（LayerZero 联合创始人个人号，非极早期项目官号。）, @arilitan（LayerZero 前 COO 个人号，仅转发为主，非项目官号也无参与窗口。）, @omniriskio（链上风险情报分析账号，推文为行情与巨鲸解读，无发行或早期参与窗口，且更新停在 6 月。）, @ZeroScanNet（LayerZero Zero 链的社区区块浏览器，属基础设施/工具类，无 mint、白名单或可参与空投入口，不符合新收录门槛。）, @DannyHongBlog（创始人个人博客号，仅发创作心得；对应项目 @HumanBehindArt 官号 0 推文、无 mint 或白名单预告，个人号不收。）, @bitcoin2themars（中文行情 KOL 个人号，内容为情绪互动与喊单，非项目官号也无任何 mint/参与信息。）, @xiaozhanya（0 关注、0 推文、空简介，无法验证为任何项目官号，也无任何可参与信息。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3721)：ufNext=78, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
