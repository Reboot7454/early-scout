# RESULT R2805

- 时间：2026-12-11 12:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 14.716 -> 14.565 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1033 -> 1083 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=408, bytes=3232737)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @SashaOnHigher（新号仅 3 条推文，推广一枚已在 Solana 上线、手续费转给 Len Sassaman 遗孀的代币，无官网与项目定位，先列观察。）
- reject (33): @inletrun（$ILT 已发币并把开盘买入打入黑洞，金库与 Agent Cards 已上线运行，错过极早期参与窗口。）, @Tomooze_（时间线 848 条全为转推、无官号原创与项目定位，简介含糊，无官网与任何预告。）, @longwoodlabs（Game-Fi 游戏工作室，已上线多款游戏（The Heist、DeFi Dungeons 等），游戏类与老项目按规则不收。）, @YabThem（个人 KOL 号，简介为接广告推广，唯一原创是涨粉感言，无项目、无官网、无发行预告。）, @0xTheEye（个人交易/喊单号，内容为 GMGN 链接与低市值币截图，无自有项目与官网。）, @undrvalued（0 条推文、仅 42 粉丝，只剩 fomo.family 推荐链接与 @PalaceUnion，无任何官号预告。）, @jessicawu（Sola 联创个人号，企业级 AI Agent 已商用并有 20+ 客户，无代币发行或打新参与动作，且属基础设施/个人号。）, @zhygis（个人开发者号（Tempo），内容为 AI 工具链与工作流讨论，无自有项目发行与官网预告。）, @kellyjgreer（CrucibleCap 投资人个人号，内容是算力/电力市场观察与礼品闲聊，无项目官号预告。）, @Dogepay_DRC20（2023年老DRC-20代币，已上线多时，非极早期且不再首次可参与。）, @FireblocksHQ（机构级托管基础设施巨头，非极早期打新项目。）, @newonpolsia（展示平台新商户的AI业务播报号，非加密打新项目。）, @EtchytheAlpaca（Etchy发射台吉祥物，其Rune/代币已于10月上线，非仍可参与的极早期。）, @flarememecoins（Flare meme币数据核验/看板工具号，非发行方打新项目。）, @Qsantabald（$QSANTA meme已在Starknet发币并公布CA，非仍可参与的极早期。）, @medialane_io（2025年已运营的Starknet创作者发射台+NFT市场，已上线非极早期。）, @baltexio（2025年已运营的跨链隐私兑换基础设施，非打新项目。）, @wheretogow（个人交易者号，讨论Elysium二级币，非项目官方。）, @xmaquina（成熟机器人RWA协议DAO，非极早期打新，RCM为结构化产品。）, @artificiallyinu（$AI 已发币上线且运营5个月，非极早期，属老项目。）, @Etchy（香港视频娱乐创业者的个人账号，无加密项目。）, @Mrokoos（Acki Nacki 开发者个人号，推广挖矿科普，非官方新项目。）, @anakintrading94（业余交易者个人号，无项目主体。）, @SKY_UPz（游戏内容创作者，讨论 GTA6 等，非加密项目。）, @stabledash（加密访谈节目媒体号，非项目主体。）, @cryptolution101（YouTuber/链上调查员个人媒体号，非项目官方。）, @Clovely_X（社区成员个人号，仅推 TapeOut $BEM，非官方项目。）, @DX_VAI_（KOL/社群推广个人号，宣传 TapeOut $BEM，非官号。）, @RamsesExchange（2022 年老牌多链 DEX，已上线运营，非极早期。）, @EMPEROR158519（个人加密分析师号，仅做 TapeOut/$BEM 社区喊单，非项目官号且依附已发币老项目。）, @blmario669（中文加密/AI 资讯评论类 KOL 个人号，无自有极早期项目与官号预告。）, @perpltrade（Monad 上 perp DEX，已发币并分发 $MON 积分，12-11 官宣关停项目。）, @sisidev（个人开发者号，仅推 TapeOut 生态 Tapeseek 小游戏，依附已发币项目且无独立官号官网。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2806)：ufNext=1083, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
