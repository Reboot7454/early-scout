# RESULT R3827

- 时间：2027-01-02 02:03 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.139 -> 105.117 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2261 -> 2311 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=30 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=379, bytes=2991838)

## 新收录 (3 张)

- nullsaintsxyz｜Null Protocol｜@NullSaintsxyz｜打新｜focus:false｜links.x=https://x.com/NullSaintsxyz｜官号自述代币/NFT 均未上线，公开召集 NULL Saints 白名单并预告 Coming soon to Robinhood Chain，符合极早期、仍可参与两条。
- xlendcash｜xlend｜@xlendcash｜打新｜focus:false｜links.x=https://x.com/xlendcash｜X Layer 上极早期借贷协议官号，tw=15、fwing=1，已上线可参与，属早期DeFi打新。
- uselayeros｜LayerOS｜@UseLayerOS｜打新｜focus:false｜links.x=https://x.com/UseLayerOS｜X Layer 链上桌面极早期项目，tw=40、fwing=3，已上线永续/DEX并做$LOS回购，仍处早期可参与。

## 观察 / 拒绝

- watch (6): @whatthehookv4（官号仅公布套利回收量等运行数据，无任何 mint/预售/白名单预告，暂无可参与窗口）, @etheravoid（官号零推文、无任何预告内容，仅凭新号与官网无法判断可参与性，暂列观察）, @inkrouters（极早期产品（上线 9 天）但官号只讲技术进展，无 mint/代币/白名单预告）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自宣 Pre-TGE 空投进行中、封闭测试可加入、TGE 定于 Q1 2027，仍可参与）, @turretobelisk（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期发射台/代币项目，tw=12、fwing=1，已发币并开放新代币发射，属早期可参与。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期代币发射基础设施，tw=37、fwing=7，已上线可参与，属发射台类早期项目。）
- reject (25): @galileowilson（创始人/机构高管个人 KOL 号，推文为个人观点与产品推广，无项目官号或打新预告。）, @Rushpickio（选块小游戏 $PICK/$RUSH 已上线链上交易并已发放首轮奖金，属已发币游戏，不收。）, @stockstreet（美股低价股行情播报机器人式账号��与加密打新无关。）, @StockStreetInk（$STREET 已发币上线且已跑 170+ rolls、开启周赛分奖，属已发币游戏，不收。）, @PlayProjectSPCX（定位为太空基地游戏，属游戏类项目，按新收录门槛不收。）, @MrRayInk（$MRAY 已在 Manta 上线并公开合约地址，属已发币 meme，不收。）, @CallOfTheStarsX（NakedArmy 旗下 NFT 品牌号，内容为艺术征集与抽奖，非新项目打新，且已存在 NFT 系列。）, @perkinscr97（Franklin Crypto 高管个人观点号，内容为宏观与预测，非项目官号。）, @139141853j（个人情感类账号，无任何项目、合约或 mint 信息。）, @Treggs6（个人账号，非项目官方推特，按规则不收）, @ZKProofport（隐私 ZK 基础设施项目，无代币或发行预告，按基础设施不收）, @DogiDrc20（2023 年已发币上线老项目，仅提新市场，按规则不收）, @orbiodotso（已上线运营的私密 AI 推理产品，属基础设施/已运行产品，无发行预告）, @kaleidoswap（2024 年老项目，浏览器扩展已主网开源上线，无代币或发行预告）, @Leanboysol（代币已在 pump.fun 发币上线且硬件已主网运行，按已发币不收）, @LiquidiumFi（已上线运营的跨链借贷协议，有真实借贷量，非极早期打新。）, @sonsofsatoshi0（Bitcoin Ordinals 老项目，2024年创建，无新发行或参与窗口。）, @TheAntAcademy（NFT教育/社区老号，2022年创建，非打新项目。）, @YessahBlessahCC（Canton 生态社区/个人KOL号，非项目官号，无新发行。）, @EMPEROR158519（TapeOut 生态个人KOL/内容号，非项目官号，无新发行。）, @parano1d_chain（已上线主网四个月、有交易所与黑客松的PoW L1，非极早期打新。）, @scout_sensei（SEO/产品发现板，0 条推文、无任何链上打新或 mint 预告，非加密打新项目。）, @xing8047（个人 KOL 号（TapeOut 信徒/个人观点声明），原创仅 2 条纯短链，非项目官号且无任何首发预告。）, @Id_virtual01（个人 Alpha 策展/创作者号，推文以转推 Canton 与 $YESSAH 生态为主，不是项目官方号，也无新项目或 mint 预告。）, @0x_in4nn（个人 builder/KOL 号，仅 2 条原创且为 $BEM/TapeOut 叙事内容，非项目官号，无 mint 或首发预告。）
- 404/失效 (2): @https, @Rocky_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3828)：ufNext=2311, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
