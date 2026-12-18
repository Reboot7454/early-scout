# RESULT R3167

- 时间：2026-12-19 02:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 73（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 0、Mentions 0 + 候选复核 34）
- GetXAPI: balance_total 131.439 -> 131.364 | spendUsdEst≈0.0710
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 431 -> 481 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=10 nonNft=10 | keywordSentToDs=7 | nonKwSentToDs=10 (probed=31)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=445, bytes=2968049)

## 新收录 (1 张)

- packrollgg｜PackRoll｜@Packrollgg｜打新｜focus:false｜links.x=https://x.com/Packrollgg｜官号自己发布上线预告（“上线日就在明天”、开放 waitlist），项目仍处极早期且可参与，符合新收录两条门槛。

## 观察 / 拒绝

- watch (1): @ecdlpio（AI研究实验室，非打新/发射台，无代币或参与入口）
- reject (15): @andrasimely（个人创始人号，非项目官号，且CyberThrone已上线老项目）, @Nnewi_City（尼日利亚地方新闻媒体号，与加密无关）, @Letta_AI（成熟AI agent框架项目，非极早期打新）, @scufffd（个人号，为pulse项目站台，非项目官号）, @pulselpsolana（已发币上线（pump.fun代币已live），非极早期）, @NoirStarkHQ（已发币上线（$NOIRSTARK已burn多次），非极早期）, @GirntAI（已发币上线（$GRNT已上Dexscreener），非极早期）, @KarmaWallet_Eco（市场信号/研究KOL号，非项目官号）, @Rivaly_fun（已发币上线（$RIVALY已live on Montra），非极早期）, @tydrohq（Tydro 已是 Aave 生态的成熟借贷市场（TVL $1B、接入 Kraken Pro），并非极早期项目，也没有打新参与入口，因此不收录。）, @ultramint_xyz（预测市场产品 Beta 主网已上线、MCP 已开放并接入合作方，属于已上线的运行中产品，并非极早期打新项目。）, @naimulislam（个人 KOL/内容创作者账号，并非项目官方推特，推文内容为 TapeOut 生态宣传。）, @mefta_（个人创作者账号，自建 TapeMind/RelayWatch 原型只是个人产出，并非项目官方推特，因此不符合官号收录门槛。）, @gmharryyy（个人 KOL 账号（自称 AlephTape 成员）以社区讨论和直播为主，并非独立项目官方推特。）, @0xweb3_ti（该账号是个人宣传号，TapeStream 官方推特为 @TapeStreamX，且 $BEM 已流通，因此不符合极早期官号门槛。）
- 404/失效 (1): @MaskHood_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3168)：ufNext=481, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
