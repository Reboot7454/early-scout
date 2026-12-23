# RESULT R3386

- 时间：2026-12-23 16:42 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.038 -> 116.038 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2030 -> 2080 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=80 nonNft=79 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=362, bytes=2885985)

## 新收录 (1 张)

- qlockdotfun｜qLock｜@qLockdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/qLockdotfun｜极早期抗量子发射台官号，已宣布 QLOCK live 且仍可参与

## 观察 / 拒绝

- watch (3): @MatheonAI（项目官号（matheon.ai）极早期且定位清晰，但尚无任何代币/mint/白名单预告，暂列观察并本轮重判）, @Qavvixyz（Solana 后量子基础设施+Launchpad 官号，但 $QAVVI 已在 pump.fun 流通、产品已上线，非新建打新入口，列观察）, @openhagenai（极早期小号(关注36)，仅发论文解读线程，官号未见 mint、waitlist 等任何参与动作）
- reject (30): @Chinasuck（个人账号在刷 $shhhhh 空投/量子铭文领取链接，非项目官方推特）, @PatkaBK（仅重复发布 $shhhhh BRC-20 空投领取链接，属个人刷量号，非项目官号）, @Taoniovo（个人 KOL 交易复盘号，提及 Elysium Machines 白名单但非项目官方）, @0xruning_wiz（0 推文、无官网与项目定位，仅个人 .eth 账号，无法确认为项目官号）, @Machiz（Lightspeed VC 高管个人号，内容为官网营销与行业评论，非打新项目）, @PlayAstrocade（AI 游戏创作平台官号（游戏类不收），已成熟运营且无打新动作）, @haimian_8（个人链上探索者账号，刷 $shhhhh 空投与零散项目互动，非项目官号）, @MetaBaz7（生态 KOL 个人号（20 万推文），内容为行业点评与他人 mint 转述，非项目官方）, @amiasmg（QED 合伙人个人号，仅转推/评论金融科技，非项目官号）, @Uni_Hexa（已上线运营的 BTC 资产流动性市场，非极早期新项目）, @repponet（已发币并上线推理产品，属成熟项目）, @ZKGraph（已发币上线（含合约地址），属已上线项目）, @halmoslabs（AI 科研基础设施公司，非加密打新项目）, @tudum（无推文、无项目信息的空账号）, @QEDInvestors（传统 fintech VC 机构号，非加密打新项目）, @mamo（已上线个人理财/股票产品，非早期打新）, @blankbio_（生物医药 AI 公司，非加密打新项目）, @Bakxys（LayerZero CBO 的个人号，不是项目官号，且 LayerZero 已上线成熟）, @Testnetly（做测试网任务教程聚合的工具号，不是自身项目官号，也没有自身可参与的打新事件）, @LayerZero_Labs（LayerZero 官方号但项目已成熟上线，仅发 ZRO 财库增持公告，非早期打新）, @ethy_agent（AI 交易终端 V3 已上线，可付费开通，属已上线产品而非早期打新事件）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @HI_0001_（官号简介已挂出代币 CA，属已发币上线，非仍可参与的早期打新）, @0xhyperbet（已上线的加密赌场平台，只有优惠和抽奖活动，无早期打新事件）, @Peplord（PulseChain 内容与行情 KOL 个人号，非项目官号）, @xmaquina（已是成熟 DAO，仅开放 RCM 证券化产品申购，不属极早期打新）, @CrusherHODL（PulseChain 生态个人 KOL 号，推文为代币长串标签与喊单，非项目官方号，无任何可参与的新发行。）, @LoopScale（Solana 上已长期上线的订单簿信贷协议，多资产金库在运行并发布过事故公告，属成熟 DeFi 而非极早期打新。）, @KrwqCash（韩元稳定币 KRWQ 官号，已发币并在 GIWA 测试网运行，属 RWA 稳定币基础设施，非极早期打新或发射台。）, @QRLedger（2017 年即已上线的抗量子老牌公链，当前内容为圣诞抽奖与科普，非极早期项目，也无 mint/预售。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3387)：ufNext=2080, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
