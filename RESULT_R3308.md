# RESULT R3308

- 时间：2026-12-22 01:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 51（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 120.622 -> 120.562 | spendUsdEst≈0.0490
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1247 -> 1297 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=370, bytes=2898438)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @0xcmpunk（仅 1 条转推、0 条原创，无官网与项目说明，官号未自己发声，暂列观察）, @qshift_ink（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Ink 链极早期发射台，官号定位「在 Ink 上一键发币+DeFi 基建」，仍可参与）, @twilightlabs（隐私跨链支付项目官号仅有 1 条观点推文，无代币/mint 预告，先观察）, @Oinkonink（仅有 bio 自称 $OINK 在 Ink 链，0 条推文、无官网与合约，无法参与，列观察）
- reject (9): @Hesappylsim1（土耳其语账号批量分享盗版 Steam 账号密码，与加密打新无关）, @pgaff_digital（O2O Capital 联创个人号，只输出 RWA/借贷观点，无打新或发币事项）, @SuperAppInc（AI 多人协作聊天产品，无代币、无发币预告，非加密打新项目）, @BlockScholes（2020 年成立的期权/波动率数据研究机构，属老项目+基础设施/研究媒体）, @PONSCATS（已上线的 Solana 小游戏，主打 USDT/日化 2% 挖矿收益，属游戏+高风险典型非打新）, @funabyss（$ABYSS 已于 12-21 上线 Ink 并公布合约，属已发币上线；产品为永续杠杆衍生品）, @energy_0x（个人创作者/摄影师账号，内容为婚礼拍摄与AI工作流接单，非项目官号，无任何代币/发射预告。）, @cryptomedics01（Web3 KOL/社区建设者个人号，推文为求职、心态与行情闲聊，无项目官宣。）, @briandibriz（肯尼亚个人账号，原创仅 1 条转发贴，无项目定位与任何发射预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3309)：ufNext=1297, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
