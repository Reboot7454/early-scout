# RESULT R3861

- 时间：2027-01-02 19:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 114（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 5、Mentions 3 + 候选复核 48）
- GetXAPI: balance_total 98.775 -> 98.095 | spendUsdEst≈0.1100
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 844 -> 894 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "XLayer": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=18 nonNft=16 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=34)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=380, bytes=3001303)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (24): @Spawneth（AI 游戏项目，按规则游戏类不收。）, @bigmeekkk_（个人 KOL/合作号，非项目官号。）, @IdleDotFun（DePIN 带宽共享已上 Solana 主网，属基础设施且已上线。）, @staywithneo_（个人号，仅转发合作项目抽奖。）, @the_circlehq（私人社区/合作抽奖号，非项目官号。）, @tatsu_nyc（老项目（2023 年创建）NFT/漫画，非极早期。）, @LM_S1R（已发币 meme（183K 持有人），非极早期。）, @DiabloGrok5sol（AI 游戏项目，按规则游戏类不收。）, @pronouncenectar（已发币 meme（Opium Bird 系列），非极早期。）, @RONIN_MASTERLES（已上线 DEX/swap 平台，非极早期。）, @DogiDrc20（2023年已发币的DRC20老项目，非极早期新盘）, @Klarheitfi（已发币$KLAR且产品已上线运行，属已上线DeFi基础设施）, @Mango_protocol（$MANGO已在Memeko上线交易，属已发币项目）, @luciaprotocol（已发$LCI并开启Season1空投，TGE在Q1 2027，属已发币营销基础设施）, @caissonone（X Layer发射台已上线运行并已发$ONE，属已上线基础设施）, @im_mining（矿业行业媒体，非加密打新项目）, @LiuGongGlobal（工程机械制造商官号，非加密项目）, @0x_in4nn（个人KOL号，转发TapeOut内容，非项目官号）, @xing8047（个人号，仅转推TapeOut内容，非项目官号）, @chainquiry（加密研究/项目收录媒体号，非打新项目官号）, @scout_sensei（非加密的产品免费收录的 SEO 目录站，账号没有任何推文、只有 2 个粉丝，既无代币也没有任何 mint 或可参与动作。）, @EMPEROR158519（这是个人内容与社群 KOL 账号（简介为 Crypto Analysts），只发布 TapeOut 生态的解说视频，并非项目官号，也没有任何新发行或可参与的窗口。）, @xlayer（这是一个空的蹭名账号：没有任何推文和粉丝，简介为空，只与 @XLayerOfficial 建立了关联，并非项目官方账号。）, @learn（这是科普知识类视觉内容账号，根据 NathanLands 旗下简介发布 NASA、胡佛水坝、Voyager 等内容，并非加密项目，也没有任何发行或打新动作。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3862)：ufNext=894, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
