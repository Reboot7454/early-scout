# RESULT R3807

- 时间：2027-01-01 16:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 119（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 46）
- GetXAPI: balance_total 107.254 -> 107.23 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1261 -> 1311 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=18 nonNft=16 | keywordSentToDs=13 | nonKwSentToDs=10 (probed=30)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2997771)

## 新收录 (1 张)

- x0100-xyz｜X0100｜@X0100_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/X0100_xyz｜官号明确Coming soon，X Layer上后量子launchpad，极早期可参与

## 观察 / 拒绝

- watch (2): @conesdotfun（官号零推文无任何预告，仅 Discord alpha-1 捕获，暂列观察。）, @InkBoundsNft（零推文零关注，仅有简介，无官号预告或参与入口）
- reject (20): @UseDewar（已发币并上线产品，属老项目非极早期打新。）, @Digtownxyz（游戏类项目，按规则游戏不收。）, @CryptoProwess（个人号，内容为 NFT/CC0 观点讨论，非项目打新。）, @CryptoRunnersGG（游戏类项目（像素放置 RPG），按规则游戏不收。）, @drylinemix（个人艺术家号，非项目官号打新。）, @WildLands__（浏览器游戏项目，按规则游戏不收。）, @nft_brewer（个人 KOL 号，内容为代币观点评论，非项目官号。）, @liangsays（个人号（MTS 联合创始人），非项目打新官号。）, @bettertiffany11（个人号，内容为生活/行业随笔，非项目打新。）, @BitcoinMinerPak（巴基斯坦矿机经销商/教育号，非项目方，无代币或打新动作）, @Treggs6（个人KOL号，讨论Launch to Seed生态，非项目官号）, @sonsofsatoshi0（老项目Ordinals系列，已上线，无新打新动作）, @luciaprotocol（已有TGE计划与空投季，属已发币/成熟项目，非极早期）, @TheAntAcademy（NFT教育KOL号，非项目官号，无打新动作）, @DennisFurrer（个人builder号，Arena为perpme类永续产品，按规则硬排除）, @EMPEROR158519（TapeOut生态KOL/内容号，非项目官号，无打新动作）, @misaENFP（OKX品牌经理/KOL号，非项目官号，无打新动作）, @xing8047（个人 KOL/粉丝号，原创仅生活碎碎念、其余全为转发，无项目发射或可参与入口）, @0x_in4nn（个人 KOL/建设者号，推文以转发和既有 $BEM、Ryan King 内容为主，无新项目发射或可参与打新）, @HausHoppe（比特币 Ordinals 艺术家个人号，@OrdpoolSpace 与 #CAT21 为老项目，近半年无新动作或可参与入口）
- 404/失效 (1): @https
- 软债探测：{"canton": "err", "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3808)：ufNext=1311, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
