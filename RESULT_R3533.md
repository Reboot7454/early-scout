# RESULT R3533

- 时间：2026-12-26 21:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.761 -> 113.754 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 29 -> 79 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=29 nonNft=24 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=428, bytes=3012102)

## 新收录 (8 张)

- askoozer｜Oozer｜@askOozer｜台子/Meme｜focus:false｜links.x=https://x.com/askOozer｜极早期项目官号（关注14、推文6），有独立官网 ooze.ink，Discord alpha-1 捕获，贴名+$TICKER 即可在 Ink 上发币，仍在运行、可参与。
- yieldy-io｜Yieldy｜@Yieldy_io｜挖矿｜focus:false｜links.x=https://x.com/Yieldy_io｜极早期稳定币收益项目，官号发布 early access 邀请，仍可参与。
- ai2humanlabs｜AI2Human Network｜@AI2HumanLabs｜打新｜focus:false｜links.x=https://x.com/AI2HumanLabs｜极早期新官号，已发代币链接并参与 hackathon，仍可参与。
- coldseal-xyz｜Coldseal｜@coldseal_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/coldseal_xyz｜极早期 Solana 密封订单永续 DEX，devnet 已跑通，仍可参与。
- iknoxyz｜IKNO｜@IKNOxyz｜挖矿｜focus:false｜links.x=https://x.com/IKNOxyz｜极早期永续市场数据聚合，官号确认 Private Beta 12-28 开放。
- mkiantt｜MKI.AnTT｜@MKIAnTT｜台子/Meme｜focus:false｜links.x=https://x.com/MKIAnTT｜极早期 Solana 形式化验证 IDE，v1.0 已发布，仍可参与。
- dexdoai｜DEX.DO｜@dexdoai｜挖矿｜focus:false｜links.x=https://x.com/dexdoai｜极早期 AI 推理市场，官号确认 v2 即将上线并开放测试。
- seedforgesol｜seedforge｜@seedforgesol｜台子/Meme｜focus:false｜links.x=https://x.com/seedforgesol｜极早期 Solana 官号，官号发 planting soon 预告，免费参与

## 观察 / 拒绝

- watch (1): @normiesART（项目官方号无误，但 Normies/Arena/Agent NFT 已上线运营近一年、有持续奖池与二级市场，非极早期仍可参与的未开盘新盘；仅 Agent NFT 新玩法有「Set your reminders」预告，先列观察，等其新一期 mint 或明确参与入口再判断。）
- reject (25): @maciekmikula（个人 AI 研究/工程师号（前 DeepMind、现 SpaceX/xAI），与加密项目、打新无关。）, @zhuifei008（个人 KOL/交易分享号（币安钱包返佣、TG 打狗频道），不是项目官方号。）, @liamihorne（创始人个人号，@tempo 已是成熟支付链并上钱包功能，非极早期打新入口。）, @Sanity（Ian Clarke 个人号，Freenet 为 27 年老项目，仅谈捐赠/软件开发，无打新。）, @UnderDogXmm（个人叙事/土狗 KOL 号，非项目官号，仅转述热点并在文末自认偶尔开盘。）, @0xPerth_（个人号，服务于已上线的 @fomo 产品，非极早期新项目，也无参与入口。）, @AdamKnees（个人 AI 数据基础设施销售/播客号，与加密打新无关。）, @mynameisyahia（context.dev 创始人个人号，公开声明不会发币，完全排除加密参与。）, @wenhaocha1（普林斯顿 PhD 个人研究号，讨论 AI 交易机器人与基准评测，不是加密项目官号。）, @tenoninfra（支付基础设施公司，非打新/发射台，且已与 GMGN 等合作上线。）, @ZKoreHQ（PrivacyNote 已在 BSC 主网上线，属已上线项目，非极早期。）, @lakzonevn（NFT mint 日历聚合号，非项目官号，且为第三方日历。）, @clanker_world（已成熟代币发射平台，粉丝 3.7 万，非极早期。）, @OTZdesk（Zcash 隐私 OTC 台子，已上线运营，非极早期打新）, @ThalerFinance（Solana 中性收益金库，已私募 beta 运行，非打新）, @myrenfinance（Ren 支付产品已上线 Tempo，非极早期打新）, @MynerBtcMine（已在 Raydium 上线发币，非极早期）, @Sirius_SRT（贡献挖矿项目已运行，1 月 12 日生态升级非新打新）, @J72MeDia（足球视频剪辑号，与加密无关）, @andrealopezuria（个人号，仅转发他人代币链接，非项目官号）, @doginaldogs（老项目 Doginal Dogs 已发币上线，非极早期）, @EMPEROR158519（个人 KOL 号，转发 TapeOut 内容，非项目官号）, @iruletrenches（个人交易员/KOL 账号（自述 ex 投行转链上交易），内容为喊单与链间机会评论，非项目官方号，不符合新收录门槛。）, @3d_punk（个人 NFT 艺术家账号（自述已售 2000+ NFT，挂 OpenSea 个人合集），非项目官方号；10-11 的 Phase 2 白名单为本人作品旧销售，且已过期，不符合新收录门槛。）, @xing8047（个人信仰/观点号（自述「B 神信徒、tapeout 改变世界」），转发为主、无项目方身份与可参与入口，非项目官方号，不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3534)：ufNext=79, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
