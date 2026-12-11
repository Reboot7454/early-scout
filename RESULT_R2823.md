# RESULT R2823

- 时间：2026-12-11 22:14 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 99（SmartFollow 18、UF 批量 0 次覆盖 50 号、Must 0、ThinWatch 批量 0、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 68）
- GetXAPI: balance_total 11.531 -> 11.427 | spendUsdEst≈0.0970
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1933 -> 1983 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=3181413)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @Frogtoshi_（bitcoinfrogs创作者，发视频但无明确新项目预告）, @ZeroKnownHQ（代币安全检测工具，提及$ZKN v2但无明确官号mint/预售预告，暂观察。）
- reject (32): @Kikispams（个人KOL号，无自有项目预告，仅转发他人GTD）, @AustineChu26295（个人alpha号，仅转发他人项目申请，无自有项目）, @Fatcatpluss（零推文空号，无任何信息）, @michlimlim（Flint CEO个人号，营销SaaS非加密打新）, @flowdesk_co（成熟做市商机构号，非极早期打新）, @Sonar_Trade（已上线交易平台，非极早期）, @iltenahmet（个人AI观点号，无加密打新内容）, @WassieBara（主播个人娱乐号，无项目预告）, @krevotrader（个人交易观点号，无自有项目）, @ozav_io（企业级法币和加密 API 基础设施，产品已商用并完成融资，没有 mint、白名单或代币首发。）, @BreathOfEstova（像素 MMORPG 游戏已在 Monad 上公测，属于游戏类且已上线，没有打新动作。）, @FireblocksHQ（2019 年成立的托管与钱包基础设施龙头，非极早期项目，与打新无关。）, @longwoodlabs（GameFi 工作室，时间线全部是转推、没有原创内容，属于游戏类不收录。）, @crypto_ninjas（新闻媒体号，内容包括 CAS20 等纯科普解读，本身不是项目方，不收录。）, @ZOOClawAgency（Memecoin 尽调分析工具，X-ray 终端与评级报告已上线，没有代币首发或白名单等可参与环节。）, @DuneFennec（零推文、1 个关注者、无简介与官网，空壳账号，无法判断。）, @QMSNetwork（抗量子 L1 公链，Testnet 2 已上线，属于基础设施；Builder Program 是开发者招募，不构成打新。）, @realfi_co（USDrf/sUSDrf 稳定币已上线运行并有市值与 APY，EVM 部署也已完成，不是极早期首发。）, @VelvetAfrica（Velvet 非洲区官方号，$VELVET 已发币并持续进行 Epoch 奖励，属已上线老项目。）, @RennFinance（链上借贷协议已上线并有媒体报道，非极早期打新，且无官号预告。）, @lakzonevn（第三方日历/资讯聚合号，非项目官号，不建卡。）, @shinzonetwork（数据验证基础设施，testnet已上线，非打新项目。）, @Dogepay_DRC20（已发币上线运行的DRC-20代币及市场，老项目，非极早期。）, @usepropium（Elysium上perp vault，代码已部署主网，非打新发行，且perp类硬排除。）, @flarememecoins（Flare链meme币检测资讯号，非项目官号，不建卡。）, @UseArbiperp（Robinhood Chain股票代币套利工具，已上线运行，非打新发行。）, @newonpolsia（平台新用户公告聚合号，非加密打新项目。）, @93bitmap（个人KOL号，讨论TapeOut生态，非项目官号。）, @NoosProtocol（NOOS 已发币上线并持续运行代币排放、DEX 流动性池与销毁机制，不属于极早期新盘。）, @Qsantabald（$QSANTA 合约地址已在推文中公开并持续推广，代币已发行，不属极早期可参与新盘。）, @medialane_io（Medialane 是已上线的 Starknet NFT 市场与创作者发行工具，属基础设施类产品，无新盘 mint 或预售预告。）, @spongemochi（这是 TapeOut 生态中的个人开发者账号，不是项目官方号，也没有新盘发行预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2824)：ufNext=1983, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
