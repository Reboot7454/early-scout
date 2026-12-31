# RESULT R3770

- 时间：2026-12-31 21:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.439 -> 108.431 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2528 -> 2578 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=76 nonNft=68 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=398, bytes=3004907)

## 新收录 (6 张)

- stoicinkwallet｜Stoic Wallet｜@Stoicinkwallet｜打新｜focus:false｜links.x=https://x.com/Stoicinkwallet｜Ink 链极早期官方项目（0-12-30 建号、228 粉），官号自宣 Stoic Pass Genesis 免费 mint 且白名单已开放，仍可参与
- pixagent｜pixagent｜@pixagent｜打新｜focus:false｜links.x=https://x.com/pixagent｜建号 12-26、80 粉、时间线 0 推的极早期官号，其官方简介自宣 Ink 链 FREE MINT（CRT TV 里的像素 AI agent），日期 TBA 但仍可参与，第三方抽奖号佐证 1,777 枚供给
- cipcoin-network｜Cipcoin (CIP)｜@cipcoin_network｜挖矿｜focus:false｜links.x=https://x.com/cipcoin_network｜官号极早期（44粉、2026-11建档），自称独立 PoW L1 且早期挖矿开放，仍可参与。
- wurus-app｜Wurus Mining｜@Wurus_app｜挖矿｜focus:false｜links.x=https://x.com/Wurus_app｜极早期 Telegram 挖矿项目，官号宣布 Mining Airdrop 已 live 且免费参与
- useblindrail｜Blindrail｜@useblindrail｜打新｜focus:false｜links.x=https://x.com/useblindrail｜极早期 X Layer 隐私支付项目，官号持续发布产品更新，仍处早期可参与
- metagentshq｜Metagents.AI｜@MetagentsHQ｜打新｜focus:false｜links.x=https://x.com/MetagentsHQ｜官号自行预告重建 Web3 原生 agent 平台并开放首批 100 用户试用与 X Layer 研究挑战赛，极早期且仍可参与

## 观察 / 拒绝

- watch (3): @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 2026-12 新建官号极早期，控制台/SDK/运行时已可无钱包试跑，官号明确部署在 Elysium 链 99901。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号，预 TGE（2027Q1）且空投 Season 1 与封闭 beta 均在开放中，仍可参与。）, @useanydoor（官号 0 推文、无官网无简介，无任何可核实内容，仅列观察等首批预告）
- reject (25): @backbone（手机游戏手柄硬件厂商官号，非加密/打新项目，无任何 mint 或预售）, @vikthorityy（个人号且以转推为主，仅在推文中转发 BlockBondETH 的白名单邀请，非项目官号）, @blingblinglolaa（GMGN 法区增长团队成员个人号，内容为交易推广与日常，非项目官号）, @Iv_ITIA（ITIA 创始人个人号而非项目官号，且 ITIA Genesis 已于 12-29 正式上线，不再处于可参与极早期）, @Pe_ITIA（同为 ITIA 创始人个人号，仅发布节日祝福与 Genesis 已公布消息，非官号且已过申请期）, @zerotorich（印尼语个人抽奖/KOL 号，靠代发他人 GTD 抽奖引流，非项目官号（其提及的 @pixagent 已由官号单独判定））, @bibisister0508（中文 KOL/大使个人号（Bitget Wallet、River、Kamino 推广），非项目官方推特）, @sr_faucet（Solana 代币已在 pump.fun 上线并在拉盘传播（自称接近 20 万持有人），属已发币上线项目，不在极早期未开盘范围）, @treggs6（个人号（创始人个人观点/评论），非项目官号，无任何可参与打新或挖矿动作。）, @amiasmg（个人 VC 账号（QED 合伙人），内容为行业转发与个人观点，非项目官号。）, @StarknetBro（社区/表情包聚合号，仅发图与短句，无自身项目、无 mint 或开盘信息。）, @tripledotfamily（$TRIPLE 已发币并在 X Layer 上线运营，属已上线项目而非极早期。）, @QEDInvestors（风险投资机构官号，非打新项目，无参与入口。）, @bestinslotxyz（BRC2.0/#BRC20 维护方及 BISDEX 已上线运营多年，属已上线老项目。）, @StarkMoustache（$STACHE 已在 Pumpfun/Starknet 上线交易 82 天并公布 CA，属已发币项目。）, @thequancat（X Layer 生态 meme/社区号，已与 VECT 合作发奖，非极早期新项目官号）, @MynerBtcMine（代币已在 Solana/Raydium 上线，属已发币老项目，非极早期）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号）, @DohmFinance（Bonding 窗口已于 10 月关闭，主网未开，当前无可参与入口）, @kadrocash（$KADRO 已上线 4 天并有回购销毁，属已发币项目）, @LayerZero_Labs（LayerZero Labs 官方号，已发币 ZRO，属老项目）, @Ducatstable（主网已于 12-16 上线，属已上线项目）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @decentrek（个人号：ethlabs 建设者、ZeroDev 创始人，推文是 Ethereum PQAI/Frame 交易技术讨论，非项目打新）, @LoopScale（老项目：Solana 出借贷协议已上线多金库与市场并接入多家发行方，非极早期打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3771)：ufNext=2578, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
