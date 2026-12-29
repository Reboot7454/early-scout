# RESULT R3665

- 时间：2026-12-29 16:54 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.113 -> 110.113 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 395 -> 445 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=35)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) err (HTTP Error 500: Internal Error) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) err ('NoneType' object is not subscriptable) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3048681)

## 新收录 (2 张)

- layerxpad｜LayerPadX｜@LayerXPad｜台子/Meme｜focus:false｜links.x=https://x.com/LayerXPad｜X Layer上独立发射台官号，极早期且已上线LXPAD与股票配对功能，仍可参与
- pulseink｜Pulse｜@Pulseink_｜打新｜focus:false｜links.x=https://x.com/Pulseink_｜Ink链上极早期项目官号，官号明确FREE MINT明日16:00 UTC，仍可参与

## 观察 / 拒绝

- watch (3): @fridaydotai（极早期AI公司官号但仅招募连接，无代币/mint/参与入口）, @haridotai（创始人个人号，宣传fridayAI但无代币/mint预告）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期可编程发射台官号，测试网已开放，仍可参与）
- reject (29): @TopPumpFun12（个人号，仅转发讨论他人meme，无自有项目或官号预告）, @LeveredVinny（个人KOL观点号，无项目或打新预告）, @aaronguan（个人研究员号，讨论AI数据与wash trading，无项目预告）, @michellebkwok（VC投资人个人号，无项目或打新预告）, @PlotopiaBuild（链游项目，规则明确游戏不收）, @ZonaSOL_（链游项目且已发币上线，规则不收）, @nearballfun（已发币上线（$NEARBALL live），非极早期）, @NoTomorrowLeft（独立游戏项目，规则明确游戏不收）, @Stephan27777（个人号，内容为AsePad挖矿与Asentum空投刷量，非项目官号）, @HODLonAnubis（$HODL已上线并达2000万美元市值，属已发币老项目）, @RGB_Pioneers（RGB生态资讯聚合媒体号，非项目官号，且内容为已上线项目回顾）, @leluyk85814（个人号，仅转推Asentum测试网任务，非项目官号）, @Oringold_（中文MEME KOL个人号，仅提供叙事角度，非项目官号）, @AstraCoreGlobal（已上线钱包基础设施产品，非极早期打新项目）, @sipalinglamis（个人号，仅零散转推Asentum空投内容，非项目官号）, @Anubis_Labs（Anubis 生态孵化器/资本机构号，2022 年建号且生态已成型，近期仅发声明与生态科普，没有新 mint 或可参与窗口。）, @bittensor（Bittensor 是已发币上线的成熟 AI 公链，1.8 万关注、官网成熟，官号本轮几乎只有转推，不是极早期可参与项目。）, @krypto_kratos（个人撸毛号（9 关注），仅两条 Asentum 空投任务模板文案，非项目官方推特。）, @Rocket_Swap_（RocketSwap 已是运行中的 DEX（V2/V3 池、TWAP/DCA 已上线），2023 年建号，非极早期打新。）, @T0P1O0（个人号（5 关注），只做 ASEPAD 挖矿打卡与榜单晒图，非项目官方，也不可参与新开。）, @GorillaWhale1（个人号（1 关注），内容是怪兽图与 ASEPAD/Asentum 挖矿打卡，不是项目官方推特。）, @satto_doomer（个人交易/链游打金号，推文多为链接与 Digger Bit 晒奖，无项目官方公告。）, @AuraLayer（$AURA 已通过 @Montra_agent 在 Montra 上线（“is live”），属已发币上线；且账号历史是旧 AI 收件箱/音频产品、浏览异常，风险高。）, @Phonggreenhome（越南农场主个人生活号，发咖啡种植与风景照，与加密打新无关。）, @MOJOAIWA（个人号（40 关注）做任务撸积分/抽奖（Conso Zaps、SUI 抽奖），非项目官方推特。）, @vantanfs01（个人撸毛号，原创仅 2 条均为第三方测试网 farming 与 Telegram 空投推广链接，无自有项目或官号预告）, @magictison（个人号（pexels 摄影主页），原创仅 2 条为个人作品与旧 Nackl 手机挖矿赠品活动，无项目官号属性）, @MetaSoul_Supra（官号 12-09 已宣布 Supra L1 上项目终止并全额退款，项目结束、不可参与）, @envyen8（个人测试网任务号，原创 6 条均为 Asentum/MMIX/Freerai 等第三方任务与吐槽，非项目官号、无自有发行）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3666)：ufNext=445, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
