# RESULT R3161

- 时间：2026-12-19 00:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 46（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 131.789 -> 131.741 | spendUsdEst≈0.0440
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 131 -> 181 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=428, bytes=2932961)

## 新收录 (2 张)

- playwarband｜Warband｜@playwarband｜打新｜focus:false｜links.x=https://x.com/playwarband｜官号当日新建、游戏与 $WARBAND 同步上线且尚未起量，符合「官号自有+极早期仍可参与」。
- duskland-sol｜Duskland｜@Duskland_sol｜打新｜focus:false｜links.x=https://x.com/Duskland_sol｜12 月新建官号、免费可玩的 BTC 结算 P2E，代币刚上线仍可参与，属极早期打新。

## 观察 / 拒绝

- watch (1): @MazeOfGains（老游戏迁移至 Ink 重开、只说「next week/soon」，无新代币或打新入口，暂列观察。）
- reject (7): @Cayden970207（个人 KOL/开发者账号，发 AI 工具与自研小游戏，非项目官号。）, @Too_Much_Tuna69（个人喊单号，仅在推 $gSPEED/goblintown 等旧盘，非项目官号。）, @madebychase（sendfun 联创的个人号，内容为评论他人项目，非项目官号。）, @_emmahinchliffe（Fortune 记者个人号，与加密打新无关。）, @mavenclinic（女性与家庭健康医疗公司，与加密打新无关。）, @adlinzainal（个人号，内容为生活与播客运营动态，非项目官号。）, @getshepherdAI（稳定币/加密记账财务工具，属基础设施，按规则不收。）
- 404/失效 (4): @ScrapCage, @oonacompany, @BARRIERest2026, @roboclawbot
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3162)：ufNext=181, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
