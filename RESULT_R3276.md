# RESULT R3276

- 时间：2026-12-21 09:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 87（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 4、Mentions 0 + 候选复核 48）
- GetXAPI: balance_total 123.137 -> 123.046 | spendUsdEst≈0.0850
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2764 -> 2814 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=15 nonNft=13 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2911079)

## 新收录 (2 张)

- munchiesxyz｜Munchies｜@Munchiesxyz｜打新｜focus:false｜links.x=https://x.com/Munchiesxyz｜官号仅 3 条推文的极早期 Solana NFT，已发预告视频并让用户留 SOL 钱包参与抽选。
- svag-bot｜SVAG｜@svag_bot｜台子/Meme｜focus:false｜links.x=https://x.com/svag_bot｜Base 上极早期『发射台中的发射台』刚上线，标记 @svag_bot 即可即时发币，仍可直接参与。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogEOS 支持的极早期模块化发射台，已开放邮箱/谷歌/X 登录发币，流动性毕业即锁入黑洞。）, @keepitKrocco（官号虽称尚未发行，但长期只发日常动图，无任何参与入口、时间或白名单线索。）
- reject (20): @maxhodak_（个人号，讨论AI政策与生物神经接口，非加密打新项目）, @GuillaumeAIinSF（个人号，推广AI数学证明平台，非加密打新）, @0xDamah（KOL/内容号，转发他人项目与CA喊单，非项目官号）, @charge_（个人号，推广Prest金融产品，非打新项目官号）, @L0GURT（个人号，meme与图片视频闲聊，无项目预告）, @migo5468（个人号，转发Pixelateids NFT内容，非项目官号）, @DamianoNotes（AI内容创作者个人号，推广AI工具教程，非加密打新）, @sightxyz（$SIGHT已发币上线（Dex Paid 15k），属已上线项目）, @austinellismohr（个人号，生物计算学术论文分享，非加密项目）, @gmi_fun（游戏类项目（Solana抽卡游戏），按规则游戏不收）, @MaestroBots（成立多年的成熟交易机器人，产品已上线并有真实用户，非极早期打新。）, @unseendotmoney（$UNSEEN 已发币流通并有 250 万美元交易量与治理投票，属已上线项目。）, @PROFIT_XRPL（$PROFIT 已在 XRPL 上线并建池，NFT 发售已结束，属已发币上线项目。）, @XRPLWalrus（$WALRUS 已是上线流通的 XRPL meme 币，官方号为喊单式日常更新。）, @XRPNOMICSRADIO（原创推文为 0、全部是转推的 meme 资讯与喊单号，无自有项目或发行。）, @Numpayapp（Elysium 上支付应用已上线运营，$NUM 已流通并有回购燃烧，非极早期。）, @VibeCoinOnAnon（DogeOS 上的 meme 币社区号，代币已上线、仅日常玩梗视频互动，无 mint/白名单等仍可参与的早期入口。）, @XRPnomicsXRPL（XRPL 生态号，NFT 合辑与 Lynx Run 游戏均已上线且自称近两年，非极早期、无可参与的发射。）, @spinor_（个人 KOL 观点号（bio 附 @montraXYZ/@cashcat_token），推文均为市场与 AI 评论，无自有项目发射或参与入口。）, @CrawlScan_（代币扫描工具基础设施，代币与持币等级、X bot、Elysium 深度扫描均已上线，非极早期且无 mint/预售入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3277)：ufNext=2814, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
