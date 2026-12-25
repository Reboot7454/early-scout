# RESULT R3503

- 时间：2026-12-26 06:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.235 -> 114.235 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1646 -> 1696 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2987909)

## 新收录 (2 张)

- monkeysyndnft｜Monkey Syndicate｜@MonkeySyndNFT｜打新｜focus:false｜links.x=https://x.com/MonkeySyndNFT｜官号宣布Robinhood Chain免费mint，白名单申请已开放，极早期可参与
- wardelxyz｜Wardel｜@wardelxyz｜台子/Meme｜focus:false｜links.x=https://x.com/wardelxyz｜官号仅 1 条推文、极早期，产品已在 Robinhood Chain 上线且官号自曝 Wardel 代币 coming soon，符合极早期仍可参与。

## 观察 / 拒绝

- watch (1): @whispayxyz（该官号极早期（12-24 新建、fwing 2），隐私支付基础设施已上线，但无代币、mint 或 whitelist 参与入口，因此暂列观察，等官号公布代币信息后本轮重判。）
- reject (31): @PumpDotFunGuy（个人号，内容为NASA/火箭与Kalshi闲聊，非项目官号。）, @use_tapp（已发币上线并运营中（Solana pumpfun 代币），非极早期未开盘项目。）, @banger_city567（NFT 猎手/KOL 个人号，无自有项目或预告。）, @mykofly416（个人号，仅转发 JPEG Frens 抽奖，非项目官号。）, @MichMast（个人号，NFT 收藏与抽奖转发，非项目官号。）, @Gathi32（个人号，NFT 收藏与转发，非项目官号。）, @Joseadeoye（个人号，日常闲聊与转发，非项目官号。）, @Merynlo（个人号，仅转发他人 mint 链接，非项目官号。）, @FINZY_X（个人/KOL 号，内容为行情闲聊与推广，非项目官号。）, @0xAvii1（个人号/社区经理，无自有项目或预告。）, @CanaryFunds（已发行多只ETF的机构资管号，非极早期打新项目）, @TheCryptoPills（老NFT项目，持续展示已发行藏品，非极早期）, @deadpouule（个人号，推广已上线平台hookitfun，非极早期新项目）, @OmegaVault_（已发币$OMEGA且产品已上线，属老项目/基础设施）, @Zibitechfun（Solana后量子安全基础设施，已发币上线，非打新）, @hashdex（老牌ETF发行机构，非极早期打新项目）, @LitmusScan（已发币$LITMUS且产品已上线，属基础设施/工具号）, @Rafacampos271（个人号推广已发币$DOG，非极早期新项目）, @EverworldPQ（Robinhood Chain隐私层基础设施，产品已上线，非打新）, @DiscoveryAlert（这是澳股 ASX 矿业、能源股票资讯订阅号，Stock Alerts 只是财经产品预告，并非加密打新项目，因此不收。）, @veilmere（这是 Robinhood Chain 隐私工具，$MERE 已发币并提交 GeckoTerminal，属已上线基础设施，因此不收。）, @clanker_world（该账号是成熟发币平台（37k 粉丝、57k 推文、2024 年建号），属老项目且无新参与窗口，因此不收。）, @stubreadcloud（这是 Robinhood Chain 代币权限检查工具，$STUB 已发币上线，属基础设施且已发币，因此不收。）, @Neodank_xyz（这是钱包应用，$WANK 代币已上线，空投已发至第 2/5 批，属 2024 年老项目，因此不收。）, @prismprotocolhq（PRISM 主网已上线，代币已在 Robinhood Chain 交易并提交 CMC、CoinGecko，属已发币上线阶段，因此不收。）, @Vestflowapp（$VEST 已于 12-21 在 Robinhood Chain 上线，属已发币的薪资流产品，因此不收。）, @getHoodChat（这是 Robinhood Chain 加密聊天工具，个人简介已公布代币 CA 且代币在交易，属已发币基础设施，因此不收。）, @Kazvorobin（$KAZVO 已上线交易，该项目为 AI agent API 市场（基础设施），因此不收。）, @morvoxyz（$MORVO 已发币上线并公布 CA 与买法，打新窗口已过，属 AI 工具类项目，按已发币上线不收。）, @grovelyai（$GROVE 已发币上线并有 61 个持币地址、CA 已公布，属上线后 AI 工具项目，按已发币上线不收。）, @coinlotto_xyz（2026-08 创建、已发 1465 条推文的运营中抽奖发射台，非极早期且无新代币发行，按老项目/已上线平台不收。）
- 404/失效 (1): @Kizui_fun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3504)：ufNext=1696, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
