# RESULT R3436

- 时间：2026-12-24 19:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.212 -> 115.212 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1413 -> 1463 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=20 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2953461)

## 新收录 (1 张)

- stoinkonink｜Stoink｜@StoinkonInk｜打新｜focus:false｜links.x=https://x.com/StoinkonInk｜官号明确预告 $stoink 将“coming soon”并通过 @hookitfun 发射，游戏已经上线可玩，项目处于极早期且仍可参与。

## 观察 / 拒绝

- watch (1): @RetiumChain（L1 测试网已上线，但无代币/打新预告，暂列观察。）
- reject (41): @Dronset_（该项目为即时动作类 Roguelite 游戏，仅发布预热视频，没有代币、mint 或可参与线索，按规则不收录游戏。）, @ladderonX（$Ladder 已在 pumpfun 上线，并公布了成交与回购销毁数据，因此已不属于极早期可参与窗口。）, @TheRoyalHaus（社区或合作推广类账号，主要是转推其他 NFT 项目动态，没有自己的代币发行或 mint 计划。）, @tydrohq（Aave 支持的成熟借贷产品，已有 10 亿美元 TVL 并接入 Kraken Pro，属于基础设施，并非早期打新。）, @666xgems（这是中文 KOL 喊单或投研账号，主要发布行情观点和 pumpfun 推广链接，并非项目官方。）, @GetStake（迪拜持牌 RWA 平台，首个代币化房产产品已于 12-24 上线，属于合规证券类产品，并非加密打新。）, @Dkirtley（该账号是 Helion 能源 CEO 的个人账号，内容是聚变能源科技，与加密打新无关。）, @mastern0de3（个人交易者账号，多为日常闲聊，只提到正在做 AI 交易平台，没有官方发行或 mint。）, @hanghuang_（AI agent 云主机创业者个人账号，谈技术类问题，无代币或 mint。）, @Dronset_（游戏项目，按规则游戏类不收。）, @ladderonX（已发币上线并运行多日，非极早期。）, @TheRoyalHaus（社区/NFT 类老号，无打新预告。）, @tydrohq（已上线借贷协议，非极早期打新。）, @666xgems（KOL/投研喊单号，非项目官号。）, @GetStake（已上线代币化房产产品，非极早期。）, @Dkirtley（个人号，聚变能源公司 CEO，非加密打新。）, @mastern0de3（个人号，非项目官号。）, @hanghuang_（个人号，AI 云基础设施创始人，非打新。）, @launch（老牌加速器/VC 机构号，非加密打新。）, @amiasmg（个人号，QED 投资人，非项目官号。）, @zodl_app（已上线 Zcash 钱包产品，非极早期打新。）, @QEDInvestors（VC 机构号，非加密打新。）, @Bakxys（个人号，LayerZero CBO，非项目官号。）, @LayerZero_Labs（LayerZero 官方机构号，已成熟项目。）, @clanker_world（已成熟运行的代币发射平台，非极早期。）, @blakecduncan（个人号，Alchemy 工程师，非项目官号。）, @kaepora（个人号，密码学家，非项目官号。）, @commonwarexyz（基础设施/开发者工具类账号，非打新项目，且无官号预告。）, @LoopScale（已上线运营的借贷协议，非极早期打新。）, @HalseyHuth（个人号，非项目官方账号。）, @PayBox（已上线产品（AI Agent 钱包），非极早期打新。）, @kleffew94（个人号，非项目官方账号。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官方。）, @arilitan（个人号，前 LayerZero COO，非项目官方。）, @omniriskio（AI 风险情报分析工具，非打新项目，无发行预告。）, @RGBMap_（RGB 资产注册协议，属基础设施，非打新发行。）, @kaleidoswap（已上线开源产品（RGB 跨层兑换），非极早期打新。）, @tapexo_app（该项目是已上线运营的 X/Twitter 抽奖工具，推文全为抽奖活动与活动公示，没有代币发行、mint 或公售线索，不符合极早期打新定义。）, @spongemochi（这是 TapeOut 生态内个人 Builder 账号，主要发个人观点与项目进展，不是项目官方发行号，也没有代币或 mint 计划，且个人账号不予收录。）, @dotstoreio（该账号是 AI/应用 目录型商店，趋势榜为 Claude、Grok 等软件应用，并非加密代币发射台，也没有 mint 或预售线索，属于非打新基础设施。）, @conduitxyz（Conduit 是成熟的企业级 Rollup 和 L1 基础设施服务商（已服务 Plume、Polygon、Ronin 等），不属于极早期，也没有打新或代币发行的可能，属于基础设施排除项。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3437)：ufNext=1463, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
