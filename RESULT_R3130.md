# RESULT R3130

- 时间：2026-12-18 08:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 135.751 -> 135.598 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1698 -> 1748 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=433, bytes=2929696)

## 新收录 (2 张)

- wizgamepass｜Wiz Game Pass｜@wizgamepass｜打新｜focus:false｜links.x=https://x.com/wizgamepass｜极早期官方账号（17 条推、3 个粉丝）宣布已上线，可预约创始会员用户名，仍有参与入口；官网独立。
- drvnlabo｜DRVN｜@DRVNlabo｜打新｜focus:false｜links.x=https://x.com/DRVNlabo｜项目官方账号今天宣布 DRVN City Keijento 公共 mint 已开放（$5，OpenSea），仍可参与，属于新系列发行。

## 观察 / 拒绝

- watch (2): @Yucagg（官方账号极早期且确实在建设（Solana MEV 数据看板），但没有 mint、waitlist 或白名单等参与入口，因此列入观察。）, @OrdDropz（Ordinals 发射台官号，但 21 条推文中仅 1 条原创，且内容是在转发他人 BTC LAND 拍卖，没有自述 mint、白名单或可参与窗口，暂列观察。）
- reject (30): @RealCashpig（个人艺术家账号，最新内容都是抽奖和白名单福利；没有新的 mint 或可参与的开盘窗口，因此不收录新卡。）, @Logan_Onchain（这是个人产品测评 KOL 账号，逐条点评他人项目，不是项目官方账号。）, @clipsbyaditi（这是个人剪辑师账号，发布播客视频切片，与加密打新完全无关。）, @kboysen（这是个人公关顾问或播客主持账号，发布日常随笔，不是项目官号。）, @griffinjack（这是个人风险投资人账号，泛谈 AI agent 与市场观点，没有项目发行。）, @VieiraWarg（该账号 20 条时间线全部是转推，没有任何原创内容或预告信息。）, @jareddk（这是 Anthropic 高管的个人账号，发布 AI 科研内容，与加密打新无关。）, @DEFADE_（已上线约两周的代币扫描/信号工具，成品服务，无自有 mint 或预售，不属极早期可参与打新项目。）, @perptools（DEXTools 官方永续 DEX，已长期上线并处于 Season 2 积分活动，仅接入 LayerZero ATLAS 而非生态新部署，非极早期。）, @pandorfsol（个人开发者账号（LP 工具及发射台开发者），当前内容以 GIWA 测试网刷任务为主，非项目官方账号且无新发射。）, @MynerBtcMining（MBTC 已在 Solana/Raydium 上线交易，非预售或未开盘的极早期项目，且主打买币+2027 年上所承诺的营销。）, @crypto_ninjas（加密新闻媒体号，仅发布行业资讯与链接，非项目方官号，也无极早期可参与内容。）, @influencebyYe（个人 KOL 号，内容为分享挖矿/白名单与邀请链接，非项目官方账号。）, @caleb_banister（LayerZero Labs 联创个人号，项目成熟已上线，非极早期可参与打新。）, @arilitan（前 LayerZero COO 个人号，现为生活类内容，无项目官方发布与早期参与机会。）, @DogiDrc20（DOGI 为 2023 年首发的 DRC-20 社区代币，已上线多年，非极早期项目，当前仅为社群维护与行情感慨。）, @amiasmg（QED Investors 合伙人个人号，仅发 fintech/VC 观点，无任何早期加密打新内容。）, @QEDInvestors（老牌 fintech VC 机构官方号，非加密项目，无任何发行或早期参与机会）, @Bakxys（LayerZero CBO 个人号，非项目官号，且 LayerZero 已成熟上线）, @LayerZero_Labs（LayerZero Labs 官方号但项目已成熟发币上线，无早期参与窗口）, @blakecduncan（Alchemy 员工个人号，非项目官方推特，无打新或参与机会）, @LoopScale（Solana 借贷协议已上线运营并经历暂停/恢复，非极早期项目）, @HalseyHuth（MoonPay/PayBox 员工个人号，非项目官方推特）, @PayBox（PayBox 产品已全面上线（iOS/Android/Desktop/Web），非极早期，无 mint/预售窗口）, @ApyPulsePro（DeFi 收益率数据/研究内容号，非项目官方发行，无 mint 或参与机会）, @omniriskio（AI 风险情报内容号，6 月以来无更新，无发行或可参与窗口）, @Icebergdotcash（已发币 $ICE 并持续回购、上线 RWA 账户的成熟 prop firm，非极早期）, @ryanzarick（LayerZero Labs 联合创始人兼 CTO 个人号，ZRO 早已发币上线，ATLAS 与 Zero 也都已上线，并非极早期可参与的打新标的。）, @MigrateFun（跨链代币迁移工具平台已上线并有 $EMBLEM 代币，本轮仅公布 PNUT 迁移的存入与领取流程，属已落地基础设施，非极早期打新。）, @yima2026（中文个人 KOL 兼开发者号，内容为 TapeOut/tapeRelay 科普、祈福庙玩法构想和给建设者做 NFT 手办，非项目官号，也没有任何早期 mint 或白名单预告。）
- 404/失效 (4): @proteustrade, @nftsupply, @WithPNL, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3131)：ufNext=1748, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
