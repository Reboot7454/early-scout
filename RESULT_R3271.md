# RESULT R3271

- 时间：2026-12-21 06:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 72（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 2、Mentions 2 + 候选复核 30）
- GetXAPI: balance_total 123.47 -> 123.398 | spendUsdEst≈0.0700
- smartFollow: {"calls": 17, "newHits": 4, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2514 -> 2564 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=12 nonNft=12 | keywordSentToDs=5 | nonKwSentToDs=10 (probed=33)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=386, bytes=2912860)

## 新收录 (2 张)

- joltedjeremy｜EverForm NFT｜@JoltedJeremy｜打新｜focus:false｜links.x=https://x.com/JoltedJeremy｜官号明确发布 EverForm NFT FREE MINT COMING SOON 及 allowlist 参与方式，属极早期可参与项目。
- nadochain｜NADO｜@nadochain｜挖矿｜focus:false｜links.x=https://x.com/nadochain｜后量子PoW挖矿链官号，无VC无预挖，支持一键挖矿，仍可参与，符合极早期挖矿收录。

## 观察 / 拒绝

- watch (1): @gmi_fun（官号零推文，仅有官网与 Solana 抽卡游戏定位，无任何官号预告，暂列观察。）
- reject (12): @sightxyz（$SIGHT 已发币上线并 Dex Paid，属已上线项目，非极早期可参与打新。）, @CryptoClash_ink（已发 $CLASH 并完成多轮奖励发放与锦标赛，属已上线老项目。）, @0xDamah（个人 KOL/推广号，内容为代币喊单与邀请码，非项目官方号。）, @charge_（Prest 已运营产品与卡片业务，属成熟项目/创始人个人号，非极早期打新。）, @L0GURT（无项目定位与预告内容，仅零散图片/视频，无法确认官方项目。）, @kobler_official（Bitget EU COO 个人号，内容为行业新闻转发，非项目官方。）, @imagineagi（YC 公司 AI 内容代理产品已 Launch，属成熟 SaaS，非加密打新。）, @DamianoNotes（AI 内容创作 KOL 个人号，无项目官方定位与打新预告。）, @baltexio（已上线的跨链隐私兑换基础设施，非极早期打新项目，不收。）, @Boca_Bill_R（SpaceX工程师个人号，非加密项目官方，不收。）, @cryptomedics01（Web3 KOL推广号，以转推和社区内容为主，非项目官方，不收。）, @briandibriz（肯尼亚个人账号，几乎无原创项目内容，非加密项目，不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3272)：ufNext=2564, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
