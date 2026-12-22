# RESULT R3348

- 时间：2026-12-22 21:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.904 -> 116.894 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 130 -> 180 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=67 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2870433)

## 新收录 (1 张)

- ampfinance-io｜AMP Finance｜@ampfinance_io｜打新｜focus:false｜links.x=https://x.com/ampfinance_io｜极早期官号，Midnight 测试网已上线并开放 Beta Quest 与 waitlist，仍可参与。

## 观察 / 拒绝

- watch (2): @Blockpaws88（今日新建的官方项目号，账号极早期但时间线无可见推文、无官网或 mint/白名单入口，先观察是否放出参与信息。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 12月新建极早期官方号，Starknet 免许可 NFT 发射台已主网上线，Genesis NFT 仍可 mint，属可参与打新。）
- reject (31): @jacob_wass（TMZ DC 记者个人账号，只发国会与娱乐采访，与加密打新无关。）, @fabletrun（Fablet 是 AI 模型 API 开发平台，官号虽极早期但属非加密基础设施，无代币或打新参与。）, @Olasub0mi（个人 KOL 号，只推 $Ainkonink/$inky 等内存币，非项目官方推特。）, @Big_Ohms_（物理学者个人号，转发他人免费 mint 与像素艺术品，非项目官方推特。）, @maimascotbsc（自称 Giggle Academy 粉丝号的 $MAI 内存币账号，代币已流通并做抽奖，属已发币上线。）, @tonyfcarter（尼日利亚流行文化与电影评论个人号，与加密打新无关。）, @fouadmatin（OpenAI 安全负责人个人号，讨论 AI 安全政策，无加密打新要素。）, @officenoun（已发行 $OFFICENOUN/$FLOOR13 两个 Solana 内存币，属已发币上线项目，免费艺术便签是长期活动。）, @CubaneSpace（企业级 FHE/机密执行基础设施，推文为技术科普与官网更新，无测试网或打新参与入口。）, @its_phobia（个人 KOL 号，只发 @fomo 推荐链接与交易推广，非项目官方推特。）, @packedcc（已上线运营的创作者终端产品，非极早期打新项目。）, @amiasmg（QED 投资人个人号，非项目官号。）, @shengzong3（零推文个人号，无任何项目信息。）, @Nodaltracesi（已上线运营的 agent 工具基础设施，非极早期打新。）, @MynerBtcMining（代币已在 Solana/Raydium 上线，属已发币老项目。）, @QEDInvestors（老牌风投机构官号，非打新项目。）, @voutwallet（已上线运营的 RGB 钱包产品，非极早期打新。）, @YikunChen1983（KOL 个人号，分享涨粉工具与生活内容，非项目官号。）, @RollAMate（EVVM 已上线运营的 EVM 虚拟链基础设施，非极早期打新。）, @TycoonsGo（Web3 社交游戏平台，白名单虽开放但属游戏类项目，按规则游戏不收。）, @Bakxys（LayerZero Labs CBO 的个人账号，非独立新项目官号，不收。）, @Testnetly（测试网任务聚合工具号，长期运营、非极早期项目，属工具/媒体类不收。）, @mezzanine_fi（DeFi 收益分档协议，TVL 已超 1500 万美元且长期运营，属成熟老项目不收。）, @LayerZero_Labs（LayerZero Labs 官方账号，ZRO 早已上线，属成熟老项目不收。）, @freedom_browser（去中心化浏览器项目，仅 TestFlight 公测与融资消息，属基础设施/产品而非打新资产，不收。）, @thomasmc（th0rgal 个人账号，内容为 AI、量子与生活分享，非项目官方打新号，不收。）, @wormwtf（Solana 上已上线运营的杠杆预测市场，账号 2024 年建立、2.3 万粉，属成熟老项目，仅新功能 waitlist 不收。）, @hackhackai（这是 Solana 的 AI 审计服务商，靠收费做 preaudit 接单，没有代币，也没有可参与的早期 mint、waitlist 或发射入口，属于基础设施类型。）, @JoshuaSWarren（这是个人技术号，内容多为自研开源本地 AI 模型的进展分享，并非项目官方号，也没有代币或打新入口。）, @frontier_fi（Frontier 协议已上线运行，是基于 Balancer V3 分叉的成熟 DeFi 协议，不属于仍可参与的极早期代币首发。）, @blakecduncan（这是 Alchemy 员工的个人号，主要讨论以太坊开发与 AI 话题，没有项目首发或可参与的打新机会。）
- 404/失效 (1): @solcmine
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3349)：ufNext=180, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
