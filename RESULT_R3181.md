# RESULT R3181

- 时间：2026-12-19 09:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 74（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 1、Mentions 0 + 候选复核 32）
- GetXAPI: balance_total 130.501 -> 130.426 | spendUsdEst≈0.0720
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1131 -> 1181 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=8 nonNft=8 | keywordSentToDs=6 | nonKwSentToDs=10 (probed=27)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=425, bytes=2944632)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @usevelta（官号极新且为AI代理支付项目，但$VELTA已在DEX上线并烧币，无打新/早期参与窗口。）, @ArgyroTools（官号极早日更自建工具，但$ARGYRO已发币，且为链上数据工具属基建非打新。）
- reject (14): @_bankr0bb3r（个人KOL号，非项目方官号，内容为个人打新分享。）, @just_zazi（个人NFT收藏者号，仅晒自己抢到的白名单，无项目官方信息。）, @MisterMilard（个人NFT玩家号，内容为晒单与玩梗，非任何项目官号。）, @KurtG（Ink 生态内部人士个人号，Ink 已上线成熟非极早期打新。）, @nft_mint_speed（自动播报 NFT mint 数据的工具/机器人号，属基础设施非打新项目。）, @kus_inaa（个人 NFT 收藏者/主持号，转发 Nylum 免费领取，非项目官号。）, @cruelhandeth（Ink 基金会成员个人号；所提 $TENEO 为 Kraken Launch 公开销售，非极早期。）, @blitzkrieg1999（个人 NFT/加密玩家号，多为转推与参与他人白名单。）, @pandorfsol（个人开发者/KOL账号，推文是 GIWA 测试网挖矿打卡与自推，非项目官号也无新收录标的。）, @ohalo（农业生物科技公司，与加密打新无关，且内容为杏仁/草莓育种新闻。）, @nairaprop（尼日利亚 CFD/合成品自营交易商（prop firm）推广号，非代币发射或打新项目。）, @SoftSyncAI（SaaS 产品（AI CRM）官方账号，Product Hunt 上线，与加密打新无关。）, @speeddialtv（科技新闻播客/媒体号（YouTube、Spotify 节目），非项目官号也非打新。）, @celinehaverstad（SoftSync AI 联创个人号，内容为 SaaS 产品推广，非加密打新项目官号。）
- 404/失效 (1): @Grid_Compute
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3182)：ufNext=1181, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
