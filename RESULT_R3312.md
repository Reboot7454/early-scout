# RESULT R3312

- 时间：2026-12-22 03:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 50（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 1 + 候选复核 24）
- GetXAPI: balance_total 120.404 -> 120.347 | spendUsdEst≈0.0480
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1447 -> 1497 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=16)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=12 | dsFallback=false
- docsSynced: true (candidates=364, bytes=2890725)

## 新收录 (1 张)

- santaonink｜Ink Santa｜@Santaonink｜打新｜focus:false｜links.x=https://x.com/Santaonink｜官号仅 1 条推文极早期，Ink 链上 1225 张 Santa NFT 通过点赞、转发并留下 EVM 地址进“好孩子名单”，属于可参与的官方 NFT 发行预告。

## 观察 / 拒绝

- watch (4): @hesxbett（极早期赌博/博彩站官号（2 推、领取 50 次免费旋转），无代币发行或 mint 计划，不属于打新可参与项目，暂列观察。）, @twilightlabs（项目官号极早期（1 推、140 粉、有官网）但内容仅为观点引用，没有发行、白名单或任何可参与动作，暂列观察。）, @milo_labs（账号极早期（0 推、4 粉、有 milolabs.com）但无 bio、无推文、无任何项目定位或发行信号，暂列观察。）, @milo_labs（极早期但 tw=0、无简介与任何预告，仅有官网，无法确认有可参与发行，列观察待官号发声。）
- reject (16): @pgaff_digital（O2O Capital 联创的个人观点号（近 4,000 推），不是项目方，没有新发行或参与窗口。）, @SuperAppInc（旧金山 AI 协作聊天产品（0 推文、2026-07 建号），属 AI 应用/基础设施方向，无加密打新或 mint 路径。）, @BlockScholes（2020 年老号（3,350 推）的加密衍生品数据/研究机构，只做研报与数据订阅，非极早期可参与打新项目。）, @natal1e_c（个人账号（VC+开源硬件项目日志），不是项目官方推特，也无任何打新或 mint 参与方式。）, @LevelsCommunity（以 Discord 交易群为主的社区/喊单号（0 推文），不是项目方也没有发行预案。）, @eliasmufa（Collide Capital 投资人的个人号（2009 年老号、2,000+ 推），只发 AI 观点，非项目官号。）, @hesxbett（赌场/博彩拉新号（免费旋转促销码），无代币发行或参与入口，非打新。）, @pgaff_digital（VC 合伙人个人号，长期 RWA/DeFi 观点输出，无项目发射线索。）, @SuperAppInc（AI 协作产品公司号，零推文、无任何代币或发射公告，非加密打新。）, @BlockScholes（2020 年成立的加密衍生品数据研究机构，属老项目媒体型内容，非极早期打新。）, @twilightlabs（跨链隐私现金/抵押基础设施公司号，仅一句引用推文，无发行或参与入口，基础设施类不收。）, @natal1e_c（个人号（LinkedIn 主页、硬件 DIY 日志），13x 黑客松个人动态，非项目官号。）, @LevelsCommunity（交易社群 Discord 引流号，零推文，无发行或一级市场参与入口。）, @eliasmufa（Collide Capital 投资人个人号，长期 AI/创投观点与招聘，非项目官号。）, @The_ant_miner（Solana 上 Zcash 主题挖矿项目，已上线约 95 天并运行 10 个 epoch、代币流通 7.7 亿枚，属已发币存量项目不满足极早期。）, @PonasAteivis（个人号，内容为对 $QUBIC/Proxima 的链上质疑与转发，属 KOL 评论，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3313)：ufNext=1497, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
