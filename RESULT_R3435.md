# RESULT R3435

- 时间：2026-12-24 19:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 115.222 -> 115.217 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1363 -> 1413 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=33 nonNft=33 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=402, bytes=2954616)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @FuzzyBull（个人 builder 在 Ink 上预热「在做的功能」，但尚无项目官号、官网、代币或任何 mint/白名单预告，暂列观察。）, @RetiumChain（L1链测试网已上线并推进支付/验证节点，但无代币发行或可参与打新窗口，暂列观察。）, @dotstoreio（应用商店/发射台定位，官号有提交截止预告，但无代币或具体开盘，暂列观察。）
- reject (29): @wh7nft（个人 NFT 铸造/翻卖 KOL 号，非项目官号，也无自营发行或参与入口。）, @mcquonalds（项目已发币上线（$MCQ 在 sentrylauncher 上线满 100 天并已完成空投），非极早期仍可参与阶段。）, @luke__2020（个人号为 NFT/头像类日常发帖，无项目主体与任何发行或参与信息。）, @Dronset_（项目定位为 roguelite 游戏，按门槛游戏类仍不收录。）, @ladderonX（代币已在 pumpfun 上线并完成首日交易（成交 88.5 万美元），非仍可参与的极早期发行。）, @tydrohq（Tydro 已是 Ink 上十亿美元级借贷市场并接入 Kraken Pro，属已上线成熟 DeFi 项目。）, @666xgems（中文投研/喊单 KOL 与交易平台推广号，非项目方官号。）, @GetStake（首个代币化房产产品已正式上线，属受监管房地产 RWA 平台，非极早期打新。）, @Dkirtley（Helion CEO 个人号，内容为核聚变能源，与加密打新无关。）, @launch（2010年老牌孵化器/天使投资机构，非加密打新项目，无代币或发射活动。）, @zodl_app（Zcash官方钱包已上线运营，属成熟基础设施，非极早期打新。）, @clanker_world（已上线成熟代币发射平台，累计发射超150万代币，非极早期项目。）, @kaepora（个人号（密码学研究者），非项目官方账号，不收。）, @commonwarexyz（基础设施/密码学库项目，非打新标的，且推文仅短链无预告。）, @nodemonkes（2023年已发行的Ordinals老项目，非极早期。）, @conduitxyz（企业级区块链基础设施服务商，非打新项目。）, @_real_AZ（电影解说个人号，非加密项目，不收。）, @Cokobar（伦敦线下活动票务主办方，2009 年老号，与加密打新无关，非极早期项目。）, @nodemonkesbot（NodeMonkes 二级成交推送机器人，非项目官号且项目 2023 年已上线，不可参与。）, @EMPEROR158519（个人号，内容为 TapeOut 生态转推与社区感言，非项目官号且无新发行。）, @runeworldfun（游戏项目且 $RUNES 已上线并产生真实交易量，属已发币+游戏，按规则不收。）, @Avimanyutwt（个人号自称 stealth 建设中，推文为 AI/设计分享与 @dotstoreio 提及，非项目官号。）, @surfcardano（Cardano 借贷协议已上线运营（TVL 第一），仅为 V2 开发更新，属已上线老项目。）, @xing8047（个人 KOL 号，内容为 TapeOut 布道与链游推广，无项目官方身份与发行。）, @misaENFP（OKX 品牌经理个人 KOL 号，宣传既有产品与活动，非极早期项目官方号。）, @EShoreSpaceflt（航天爱好者个人号，发布自制浏览器小游戏，与加密打新无关。）, @zakk_okx（OKX 钱包/X Layer 团队个人号，发布大厂产品路线更新，非极早期独立项目。）, @HandlesLink（官号确为项目自有，但 Handles 是已上线多链支付基础设施，没有代币、预售、mint 或早期参与入口，属于已上线的基础设施项目，因此不收录。）, @sendmoodz（这是 Ekubo 团队成员的个人号，内容为个人观点、产品讨论和截图，不是独立项目的官方账号，也没有任何首发或可参与的入口；前轮「coming soon」那条是个人观点，并非项目官号发售预告，因此不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3436)：ufNext=1413, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
