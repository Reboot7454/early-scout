# RESULT R3293

- 时间：2026-12-21 17:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 47（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 121.646 -> 121.596 | spendUsdEst≈0.0450
- smartFollow: {"calls": 17, "newHits": 8, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 497 -> 547 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=11 | dsFallback=false
- docsSynced: true (candidates=372, bytes=2899739)

## 新收录 (4 张)

- pterovaultnft｜PTEROVAULT｜@PteroVaultNFT｜打新｜focus:false｜links.x=https://x.com/PteroVaultNFT｜极早期官号推文（tw=3/fwing=5）宣布 Robinhood Chain 上的 2,222 枚 NFT 项目 PTEROVAULT；有独立官网并发布预告图，仍可参与，按新门槛收录。
- hoodtarded｜HoodTarded｜@Hoodtarded｜打新｜focus:false｜links.x=https://x.com/Hoodtarded｜极早期官号（tw=60/fwing=4）明确预告 Robinhood Chain 上 3,333 个 1/1 Chibi Outlaws 的 Genesis mint，并公开 GTD、FCFS、Public 分层与 GTD 抽奖，仍可参与。
- playidleacres｜Idle Acres｜@PlayIdleAcres｜打新｜focus:false｜links.x=https://x.com/PlayIdleAcres｜Ink 上的极早期官号（tw=7/fwing=5）用多条视频公布 3,333 个手绘像素角色 NFT 的免费 mint，并称 WL applications open soon，仍可参与。
- redinixyz｜Redini｜@redinixyz｜打新｜focus:false｜links.x=https://x.com/redinixyz｜官号推文极少（tw2、fwing3）、有明确产品定位并发布 video 预告（AI agent 支出限额，Coming to Robinhood），按极早期纯视频预热铁律收录。

## 观察 / 拒绝

- watch (6): @redinixyz（Redini 是 AI 代理支出限额与手机审批工具，官号（tw=2）仅发视频预告“Coming to robinhood”；这是产品型工具，没有 mint 或代币发行动作，因此暂列观察。）, @pebblecityworld（官号 0 推文、无任何预告，仅 bio 提到 1515 个 Pebble on INK，等同无自述动向，先列观察。）, @Quark_ID（QuarkID 身份协议在 2025 年已被以太坊官网收录，属于已有老协议；这个新社区号只公布“首个链上发行 coming soon”，既没有 mint 机制，也没有参与方式，暂列观察。）, @pebblecityworld（官号零推文、无任何 mint/白名单预告与官网，仅有 Ink 链 1515 Pebble 定位，无法参与，列观察名单。）, @Quark_ID（去中心化身份协议社区号，称首次 onchain launch coming soon，但属基础设施类且无具体代币/mint 信息，暂列观察。）, @Therminkdotxyz（Ink 链防狙击发射台，机制新颖但自币 $THERMINK 已 live 并已开始回购销毁，过极早期，列观察不入新卡。）
- reject (9): @bloklakecom（该账号是链上数据按量付费 API/看板服务号，内容为 USDG/USDC 转账数据播报，属于基础设施类，没有打新或发行动作。）, @monketrade_（该账号创建于 2026 年 3 月且当前 0 推文，是新闻交易与预测市场终端，并非极早期打新项目。）, @Therminkdotxyz（Ink 上的发射台中 $THERMINK 已于 12 月 21 日 15:14 CST 开盘交易，且 dev 弹药已销毁，属于已发币上线，不符合极早期门槛。）, @SeizeEndowments（该账号是斯坦福教授的个人号（tw=1974，2024 年创建），内容为教学和技术吐槽，不是项目官方账号。）, @xlayer（该账号创建于 2014 年，当前 0 推文，bio 为空，没有任何项目定位或预告，只被第三方 watch 链接提及。）, @bloklakecom（链上数据分析/API 平台，内容为 USDC/USDG 数据解读，属基础设施与数据媒体，非打新或发射台。）, @monketrade_（新闻交易/预测市场/交易终端产品，官网已上线但无推文无代币或铸造动作，属交易基础设施而非打新。）, @SeizeEndowments（斯坦福教授个人号，内容为 AI/教学/技术讨论，非项目官号，无任何发射或挖矿动作。）, @xlayer（无头像描述、无 bio、零推文、fwing=0 的 2014 年旧号，仅疑似撞名 X Layer，无任何项目信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3294)：ufNext=547, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
