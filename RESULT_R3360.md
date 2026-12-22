# RESULT R3360

- 时间：2026-12-23 03:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.498 -> 116.492 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 730 -> 780 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=60 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=363, bytes=2885555)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上无需许可的 NFT 发射台项目，官号 12 月新建、极早期，Genesis 系列正以 STRK 公开铸造，仍可参与。）
- reject (33): @IamSonnyPhiri（个人社区账号，仅在讨论 LitVM 生态并部署测试代币；没有以自己名义发起的项目，也没有 mint 或上线预告，因此不是项目官号。）, @RicpBkk（个人号公开开发 RustMine，这是智能体驱动的项目管理 SaaS，属于非加密软件，没有代币或 mint 计划。）, @moonxfi（$MNX 已在 Base 通过 bankrbot 上线并开始交易；该项目已发币，不属于仍可参与的极早期打新项目。）, @nevershamimg（这是万粉个人日常号，内容为早安打卡和转发推荐第三方 Vistara Labs，没有以自己名义发布的项目或打新信息。）, @mino_147（这是 4000 粉的 Web3 教育与交易日更 KOL 个人号，只做项目讲解与生活分享，没有以自己名义发布的项目。）, @maude1x（个人账号推广自制 goDiverge 网站，用于奖励发散性想法，属于非加密 AI 产品，没有代币或 mint。）, @kestreltrade（$KESTREL 已在多个渠道上线并开始交易，已有 Binance 和 OKX 钱包支持及 CoinGecko 页面，并完成回购销毁；打新窗口已过，不能按仍在募集的新项目收录。）, @floxdevelopment（这是 2021 年成立的企业级 Nix 与软件供应链 DevTools 公司，非加密项目，没有代币或 mint。）, @BenFutor（这是个人职业信息账号，最新动态是加入 OpenAI Startups 团队，没有以自己名义发布的项目或代币。）, @userzeroagent（$USERZERO 已在 pump.fun 上线并交易，配套的 Launch a Coin 也已上线，不是未开盘、仍可早期参与的标的；按已发币上线规则不收录。）, @SigilCatZec（已发币 $ZEC 生态 meme 游戏，非极早期打新）, @amiasmg（QED 投资人个人号，非项目官号）, @100（营销/内容号，无加密打新项目）, @xyz_pingan（中文 KOL 闲聊号，非项目官号）, @CubaneSpace（企业级加密区块链基础设施，非打新）, @Sextus_Sensus（已发币 $SENSE 的机器人数据项目，非极早期）, @QEDInvestors（风投机构号，非打新项目）, @RollAMate（EVVM 基础设施项目，非打新）, @jimrisner（SaaS 创始人个人号，非加密打新）, @Bakxys（LayerZero 高管个人号，非项目官号）, @Testnetly（第三方测试网攻略聚合号，非项目方官号，无自有可参与发射标的。）, @Pallnetwork（模板化的 Web3 教育营销号，只有空泛的“coming soon”口号，没有链、产品或可核验的参与入口。）, @LayerZero_Labs（LayerZero Labs 的官方财库号，ZRO 早已上线，属于成熟项目，并非极早期打新。）, @blakecduncan（Alchemy 工程师的个人账号，谈资和吐槽为主，不是项目官方账号，也没有打新标的。）, @hackhackai（面向 Solana 的 AI 审计 B2B 工具公司，属于基础设施服务，没有代币或可参与的铸造入口。）, @usebido（这是面向企业的采购流程软件，已获得投资并跑通客户，但没有代币或铸造，属于非打新项目。）, @LoopScale（已上线的 Solana 借贷协议，TVL 与多市场运行成熟，36k 粉丝，非极早期打新机会。）, @HalseyHuth（个人账号，讨论 x402 与研发进展，不是项目官方账号，也没有打新入口。）, @PayBox（给 AI Agent 提供钱包的应用已上线多个平台，拥有 45k 粉丝和成熟产品，并非极早期项目，也没有可打新的发行。）, @Peplord（成熟的 PulseChain/HEX 行情自媒体与 KOL，只做链上数据解读和新闻搬运，不是项目官号，也没有 mint/预售或早期参与入口。）, @kleffew94（个人 KOL/投资人账号（x402 联合作者、前 Coinbase/Replit），以转推和零散观点为主，无项目官号定位与早期参与入口。）, @CrusherHODL（个人区块链分析师/YouTube 博主，内容为 PulseChain 喊单与情绪化短视频，不是项目官号，也没有可参与的早期发行。）, @QRLedger（2017 年上线、2.5 万粉的老项目主网账号（QRL 已长期运行并发币），不属于极早期，也没有新一轮 mint/预售或可参与的早期额度。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3361)：ufNext=780, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
