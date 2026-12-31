# RESULT R3769

- 时间：2026-12-31 21:14 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.445 -> 108.44 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2478 -> 2528 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=395, bytes=3000547)

## 新收录 (4 张)

- handshareapp｜Handshare｜@handshareapp｜打新｜focus:false｜links.x=https://x.com/handshareapp｜X Layer 抗量子链接支付官号，今日上线、开发者份额已销毁，仍可链接领取参与
- maskhood｜Mask Hood｜@MaskHood_｜打新｜focus:false｜links.x=https://x.com/MaskHood_｜官号唯一推文即宣告 1,331 个 3D 面具 NFT 即将在 Robinhood Chain 上线，浏览 2204，属极早期官号预告
- inktumxyz｜Inktum｜@Inktumxyz｜打新｜focus:false｜links.x=https://x.com/Inktumxyz｜Ink 链上 1000 台 NFT 机器交易项目，官号白名单免费开放 2000 创始名额且 mint 未开，仍可参与
- hongpadch｜HongPad｜@hongpadch｜台子/Meme｜focus:false｜links.x=https://x.com/hongpadch｜X Layer发射台，每币配中国股票，官号极早期且MCP已上线、$HONGPAD交易对开放，仍可参与

## 观察 / 拒绝

- watch (5): @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium生态AI agent swarm基础设施，官号明确部署Elysium链99901并已上线控制台，极早期可参与）, @cipcoin_network（自称PoW L1但官号内容混杂$MCQK推广与pump链接，项目定位不清，暂列观察）, @thequancat（官号仅发社区互动与 VECT 合作，无自身 mint/预售或上线预告，暂列观察。）, @useblindrail（X Layer 隐私支付工具，官号仅发功能更新，无 mint/预售或上线预告，暂列观察。）, @useanydoor（2026-12-30 新建极早期，但官号零推文、无官网无简介，未发布任何预告或参与入口，暂无法建卡。）
- reject (25): @MichaelSpyder_（非洲49国旅行博主个人号，带众筹链接，与加密打新无关）, @morganstanley72（冒用摩根士丹利名号的刷量号，重复发同一0x地址与链游邀请码）, @Morkiexyz（一分钟内连刷数条同一0x地址，无预告无官网，纯刷量空壳）, @vikthorityy（个人撸空投号，转发 BlockBond 免费白名单邀请码，非项目官号）, @blingblinglolaa（GMGN 增长团队员工个人KOL号，推广而非项目官号）, @Franky7（交易员个人KOL号，内容为电竞、NBA 与活动抽奖转发，非项目官号）, @MMMusol（AI/美股方向个人博主，内容为账单盘点与年度随笔，非加密项目官号）, @Treggs6（个人KOL号，讨论Launch to Seed与行业观点，非项目官号，无自身打新可参与）, @StarknetBro（Starknet社区meme/内容号，无项目预告与可参与打新）, @luciaprotocol（营销基础设施项目，已发$LCI并开启空投与TGE计划，非极早期打新）, @bestinslotxyz（BRC20/BRC2.0老牌基础设施维护者，非极早期打新）, @StarkMoustache（已发$STACHE meme币并上线交易，非极早期打新）, @tripledotfamily（X Layer meme发射台，已发$TRIPLE并完成回购销毁，非极早期）, @MynerBtcMine（已发MBTC并在Raydium上线交易，非极早期打新）, @DohmFinance（主网已上线、债券周已结束，属已发币老项目，非极早期可参与。）, @Ducatstable（主网已上线并已发币（UNIT/DUCAT），属已上线老项目。）, @miju_xmr（个人 KOL/空投爱好者号，内容为 TapeOut 生态宣传，非项目官号。）, @kadrocash（$KADRO 已发币上线四天并有交易与回购销毁，属已上线项目。）, @DefinitiveFi（成熟跨链交易基础设施，已运行多年并有大量合作方，非极早期。）, @noir_wallet（已上线多链隐私钱包并有版本更新与黑客松，属成熟产品非极早期。）, @MetagentsHQ（X Layer 上 AI agent 平台，官号长期无更新且无 mint/预售预告，非极早期可参与。）, @repponet（已发币（$REPPO）并有 ARR 与回购销毁，属已上线成熟项目。）, @decentrek（ZeroDev 创始人 Derek Chiang 的个人号，内容全是以太坊 PQAI/Frame 交易协议讨论，不是打新项目官号。）, @Chrwisman（创始人个人号，推广自家 Spawnix AI Agent 沙箱工具，已开放试用且无代币/mint，属基础设施+个人号，不收。）, @echulshin（New Eden 联合创始人个人号，讨论 agent 社交网络与 agent DAO，无任何代币发行或参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3770)：ufNext=2528, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
