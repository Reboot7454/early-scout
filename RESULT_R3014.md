# RESULT R3014

- 时间：2026-12-15 21:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 89（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 2 + 候选复核 12）
- GetXAPI: balance_total 14.458 -> 14.362 | spendUsdEst≈0.0870
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2132 -> 2182 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=20 nonNft=20 | keywordSentToDs=1 | nonKwSentToDs=5 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=398, bytes=2838447)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (6): @doohambba（账号简介为韩国角色 IP，推文以周边与插画为主，并刚发公告明确声明从未发行相关 NFT 或代币，与打新无关。）, @MattFiebach（属于个人分析师账号，主要发布 Arbitrum、Entropy Advisors 等话题的行情评论，并非项目官方账号。）, @UTUUUUTUUUUTUUU（该账号无简介、无官网，仅有一条「Hello」原创，其余全为转推，看不出项目定位或任何预告线索。）, @explabsai（该账号是 AI 网关与模型托管基础设施项目（YC S26），推文均围绕模型上线与额度赠送，未见代币发行或打新动作；按规则基础设施类不收录。）, @0xpips_（该账号为个人账号，原创推文为 0 条，全部内容都是转发，没有项目主体与任何发售预告。）, @LayerZero_Labs（这是 LayerZero 官方实体账号，ZRO 早已发行并上线，这条内容只是宣布财库从市场增持 1000 万枚 ZRO 的公告，不属于极早期可参与的标的。）
- 404/失效 (28): @wolfxzen, @ohansay, @PeterRizun, @0xZerah, @salamorXBT, @justdeeds26, @Mal0www, @moonlandershq, @QBITradar, @valuedotmarket, @abitzamines, @caleb_banister, @arilitan, @amiasmg, @QEDInvestors, @Bakxys, @blakecduncan, @marygooneratne, @LoopScale, @HalseyHuth, @PayBox, @omniriskio, @ryanzarick, @SteakhouseFi, @reservoir_xyz, @vi, @xlayer, @zh
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3015)：ufNext=2182, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
