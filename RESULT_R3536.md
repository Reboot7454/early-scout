# RESULT R3536

- 时间：2026-12-26 22:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.682 -> 113.679 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 179 -> 229 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3009614)

## 新收录 (2 张)

- octocore-ink｜Octocore｜@octocore_ink｜挖矿｜focus:false｜links.x=https://x.com/octocore_ink｜Ink 链上 PoW 式挖矿项目，官方推特很早期（46 条推文、9 条 fwin），总量 11,111 仍余约 6,600 个可挖，仍可参与。
- opanauts｜OpaNauts｜@OpaNauts｜挖矿｜focus:false｜links.x=https://x.com/OpaNauts｜Base 链极早期项目官号，有独立官网，连续发布 coming soon 预热，并称手机挖矿模拟 App 仍在开发测试、尚未上线，仍可参与。

## 观察 / 拒绝

- watch (2): @coven_xx（疑似个人/搬运号，发布的是他人项目免费 mint 与 GTD 申请信息，未确认自有项目官号或官号确认的参与窗口。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，测试网已开放可创建代币，官号活跃预告。）
- reject (30): @0xRohitz（个人 alpha KOL 号，内容为推广他人已是成熟期的 NFT（Velcorians 质押已上线、地板 ATH），非项目官方极早期打新官号。）, @notkaifx_（个人 AI 实用技巧号（免费会员、开源工具、物理模拟器演示），无加密打新项目定位。）, @UnderDogXmm（中文个人 meme/叙事 KOL，内容为社会话题与动物 meme 搬运，无项目官号属性。）, @0xPerth_（个人号（服务 @fomo），内容为日常、行情段子，无官方项目或打新预告。）, @AdamKnees（AI 数据基础设施从业者个人号，内容为 AI 行业观点与播客，与加密打新无关。）, @mynameisyahia（Context.dev 创始人个人号，明确拒绝币圈（不打算发币），内容为网页抓取/搜索产品开发。）, @wenhaocha1（普林斯顿 PhD/AI 研究个人号，发布量化交易 bot 研究博客，非加密项目官号。）, @ArthurConmy（Anthropic 对齐研究员的个人号，内容为模型安全与对齐报告，与加密打新无关。）, @liamihorne（Liam Horne 个人号（Tempo/Optimism 联创），内容为稳定币支付与个人随笔，非极早期项目官号，无 mint/预售窗口。）, @polyester（DEX 已上线测试网并持续发功能更新，属成熟产品非极早期打新。）, @tenoninfra（稳定币支付基础设施，非打新/发射台，属基础设施类不收。）, @amiasmg（QED 投资人个人号，非项目官号。）, @lakzonevn（第三方 NFT mint 日历聚合号，非项目官号。）, @Android_user00（个人开发者/评论号，无项目发行或打新线索。）, @QEDInvestors（风投机构官号，非项目发行方。）, @Bakxys（LayerZero 高管个人号，非项目官号。）, @clanker_world（已成熟运行的 Base 代币发射平台，非极早期。）, @LayerZero_Labs（LayerZero 官方机构号，已发币成熟项目。）, @bulktrade（已上线的永续交易平台，有 $100K 交易量活动、排行榜和已完成赛季，属于成熟运营项目，不属于极早期打新。）, @risextrade（RISEx 已上线，并持续上架股票永续交易（$TSMC、$COIN），分红机制也已运行，属于成熟产品，不是早期打新。）, @blakecduncan（个人号，账号是 Alchemy 工程师，只发技术观点，没有项目官方打新。）, @QFEX（永续合约交易所已上线并正常运营，有推荐奖励和退款活动，不属于极早期项目。）, @popdex_（已成熟的 Perp DEX，有 1.29 亿 OI、交易杯赛和大使计划，属于成熟运营项目。）, @LoopScale（2021 年即创建的老项目，多个借贷和金库产品已上线运营，已不属于极早期。）, @quotrons404（Quotrons 是 Ink 链 ERC-404，已上线，二级市场成交活跃（单笔 2 ETH+），属于已发币上线项目。）, @HalseyHuth（个人号，Moonpay 和 PayBox 团队成员，发布行业评论，不是项目官方打新号。）, @PayBox（面向 AI Agent 的钱包、支付基础设施，iOS、Android 和 Web 多端已上线，属于成熟基础设施而非打新。）, @kleffew94（个人账号（x402 白皮书作者，曾任 Coinbase、Replit），内容以 AI、agent 观点和转发为主，没有项目打新或可参与的早期额度。）, @caleb_banister（LayerZero Labs 联合创始人个人账号，仅 168 条推文且近期多为简短闲聊、转推，没有新项目或打新可参与信息。）, @arilitan（LayerZero Labs 前 COO 的个人账号，仅有 2 条原创，且都是旧帖闲聊，没有新项目或可参与打新的信息。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3537)：ufNext=229, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
