# RESULT R3489

- 时间：2026-12-25 23:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 114.487 -> 114.486 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 946 -> 996 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=33 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2983358)

## 新收录 (2 张)

- baekonfts｜Baeko NFT｜@BaekoNFTs｜GIWA｜focus:false｜links.x=https://x.com/BaekoNFTs｜GIWA 测试网 ARIWA 首发 NFT 合集，官方账号自宣 Coming Soon 并开放 WL（前 100 钱包 OG 名额），极早期且仍可参与。
- scenebam｜SceneBam (BAM Family Pass)｜@SceneBam｜打新｜focus:false｜links.x=https://x.com/SceneBam｜官号公布的 BAM Family Pass 免费 mint（2,222 份，12/29 4PM UTC）仍在接受白名单申请，极早期且可参与，按新收录规则中的两条标准收录。

## 观察 / 拒绝

- watch (3): @GiggleLearning（极早期账号（0 推文、无官网、无定位说明），无任何 mint/预售或产品线索，暂列观察待下轮复核）, @1XDEGENX（极早期小号（1 推文、有 Discord），但无官网、无 mint/预售预告，仅自称创始人，暂列观察）, @redactpad（12-23 新建账号自称 private token launchpad，但官号零推文、无任何预告与参与入口，暂列观察待其发声。）
- reject (28): @Super_Guyue（个人币圈 KOL/Flap 合作宣传号，推文为行情、抽奖与他人项目介绍，非项目官号自身发行预告）, @ayoolag60（个人内容创作者/KOL，发他人 NFT 项目的 GTD 抽奖与资格说明，非项目官号且自身无发行）, @jcspinell（CollabFund 投资人为个人 VC 号，推文为投资观点，非项目官号亦无打新线索）, @RyanMWexler（SignalFire 投资人个人号，内容为 AI/创投评论，与打新发行无关）, @arpanpunyani（GarudaVC 创始合伙人个人号，推文为被投公司融资动态，非发行项目官号）, @christine_tsai（500 Global CEO 个人生活/观点号，非项目官方，无任何发行预告）, @AtomusVentures（风投机构账号且 0 推文，无任何 mint/预售或代币发行线索，不属于打新标的）, @avhidotsol（ordrtrade 联合创始人个人号，产品已上线多平台，属已上线交易基础设施而非新发行项目）, @grokmetaverse（老项目且为典型预售/资金盘式宣传，非极早期可参与新盘）, @MaestroBots（已上线成熟交易机器人产品，非极早期打新项目）, @AnubisLayer1（主网已于4月上线，属已发币上线老项目）, @deadpouule（个人号，非项目官方账号）, @locked（个人生活吐槽号，与加密打新无关）, @mintmeproject（2018年起运营的成熟交易所平台，非极早期项目）, @Zibitechfun（基础设施类项目，按规则基础设施不收）, @clanker_world（已成熟运营的代币发射平台，非极早期）, @xploralx（已上线App的成熟挖矿游戏项目，非极早期）, @donordotcharity（已上线并已发币($DONOR)且完成多轮募资，非极早期）, @Hannah_juzi（中文 KOL 个人号，内容是 Meme/美股/行情随笔，不是项目官方账号，也没有打新预告。）, @RealFinOfficial（RWA Layer-1，$ASSET 已于 4 月上线并有 staking 池与 34 份合作，属已发币成熟项目非极早期打新。）, @GIWA_by_Upbit（Upbit 旗下 GIWA 公链官方号，属基础设施，测试网在跑、主网未发，无任何代币或白名单打新入口。）, @J72MeDia（足球赛事集锦剪辑自媒体，与加密打新完全无关。）, @Avimanyutwt（个人号，自述 stealth 建项目中但无项目名与官方账号，内容为 AI 工具与资讯，无 mint 或白名单预告。）, @EMPEROR158519（TapeOut 社区成员个人号，以点评、抽奖与祝福贴为主，既非项目官方账号也无打新预告。）, @Jiajia_OKX（OKX 社区大使/品牌经理个人号，内容为直播抽奖与 X Layer 品牌宣传，非极早期项目也无新 mint。）, @xing8047（个人号，内容为 TapeOut 感想、「深挖小孩哥」自述与链游引流，非官方账号且无打新预告。）, @2000Rocker（个人 Pi 社区大使/KOL 号，只是转述已有旧项目 Pi Network 的进度，并非官方账号；无新 mint、预售或空投，无法参与，因此不收录。）, @HandlesLink（这已经是上线的多链 @ 别名收款产品，属于基础设施；官号没有任何代币、mint、预售或白名单的发行计划，因此不收录。）
- 404/失效 (1): @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3490)：ufNext=996, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
