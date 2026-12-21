# RESULT R3273

- 时间：2026-12-21 07:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 45（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 123.321 -> 123.271 | spendUsdEst≈0.0430
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2614 -> 2664 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2910264)

## 新收录 (1 张)

- squidsonink｜Squid Swap｜@SquidsOnInk｜台子/Meme｜focus:false｜links.x=https://x.com/SquidsOnInk｜Ink 链上 Squid Swap 官号，官宣 888 Kraked Captains ERC-404 预售与 Squid Swap 上线，仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (9): @0xDamah（个人KOL号，内容为转发他人项目与喊单，非项目官号）, @charge_（Prest 创始人个人号，内容为产品日常与观点，非新项目官号）, @L0GURT（无项目定位的个人号，仅发图片视频与闲聊）, @migo5468（个人号，内容为转发他人项目 Pixelateids，非项目官号）, @kobler_official（Bitget EU COO 个人号，内容为行业新闻转发，非项目官号）, @imagineagi（YC 孵化的 AI 内容营销工具，已上线非加密打新项目）, @DamianoNotes（AI 内容创作个人号，分享工具玩法，非项目官号）, @sightxyz（$SIGHT 已发币上线（Dex Paid 15k），属已上线项目，非极早期）, @gmi_fun（Solana 上抽卡游戏项目，属游戏类，按规则不收）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3274)：ufNext=2664, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
