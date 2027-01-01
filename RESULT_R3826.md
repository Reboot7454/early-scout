# RESULT R3826

- 时间：2027-01-02 01:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.215 -> 105.197 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 12, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2211 -> 2261 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2989723)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @etheravoid（极早期账号（0推文、0关注）有独立官网，但无任何官号预告内容，暂列观察。）
- reject (33): @JoyHald18（个人 KOL 号，内容为参与/点评他人 ITIA 免费 mint 与事故快讯，非项目官号，无自营首发。）, @BIGADA001（AI 视觉/艺术创作者个人号，推文仅每日问候图文，无项目定位与 mint/预售预告。）, @satheghishere（视频创作者/KOL，内容为 Slime Genesis 试玩与 TonMarket 活动推广，属第三方宣传，非官号。）, @MiaXonX（个人交易员/KOL，仅发表 Pumpfun、Elysium 交易观点与 PnL，非项目官号，无自营部署或首发。）, @DwellWeb3（行情分析型 KOL，内容为 $BTC/$ZEC/$WLFI 价格评论与宏观，无自身项目或发行预告。）, @0x_Rafnal（内容创作者个人号，仅推广第三方 @bulktrade 积分与交易所活动，非项目官号，无自身首发。）, @Ravondir（研究型个人号，转述 TxFlow 积分与 FlutonIO 社区动态，属第三方提及，无自营项目或官号预告。）, @P_hexx（动效设计师个人号，原创仅 1 条且为他人 @clipur 做素材，无项目官号或发行预告。）, @0xNakita（Social Mining 个人写手，内容为 DAO Labs 教程与生活随笔，非项目官号，无首发信息。）, @MKrupper13630（极小号（6 粉/4 推）发布开源 AI 工具 Agent Office，已上线开源、属基础设施，非加密首发或可参与 mint。）, @leftclickbuynft（老牌NFT艺术家/项目方（2009年建号），非极早期打新，且已发币/长期运营。）, @whatthehookv4（已上线运营的套利基础设施产品，非极早期打新，无mint/预售。）, @Treggs6（个人号（Seedplex团队成员），非项目官方账号。）, @DogiDrc20（2023年已发行的DRC20老项目，已上线交易，非极早期。）, @inkrouters（已上线运营的AI推理基础设施产品（800+下载），非打新/发射台，属基础设施。）, @orbiodotso（已上线运营的隐私AI聊天产品，非打新/发射台，属基础设施。）, @luciaprotocol（已进行Season 1空投、TGE定于2027 Q1，属已发币/临近TGE项目，非极早期。）, @amiasmg（QED Investors合伙人个人号，非项目官方，属投资机构个人。）, @kaleidoswap（2024年建号、已上线主网扩展与开源产品，属已上线基础设施，非极早期打新。）, @Leanboysol（已发币上线主网（ca 已公布），属已上线项目非极早期打新）, @QEDInvestors（传统 fintech 风投机构，非加密打新项目）, @LiquidiumFi（已上线运营的 BTC 借贷协议，非极早期）, @Bakxys（LayerZero 高管个人号，非项目官号）, @TheAntAcademy（NFT 教育/社区号，非打新项目）, @UseLayerOS（X Layer 链上桌面产品已上线并已发币 $LOS，非极早期）, @LayerZero_Labs（LayerZero 官方实体号，成熟基础设施，非极早期）, @turretobelisk（X Layer 发射台已发币 $TURRET 并已上线交易，非极早期）, @caissonone（X Layer 发射台已发币 $ONE 并已上线多日，非极早期）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @LoopScale（已上线运营的借贷协议，非极早期打新项目）, @HalseyHuth（个人号，非项目官方账号）, @PayBox（已上线成熟产品（AI 钱包），非极早期可参与项目）, @kleffew94（个人号，非项目官方账号）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3827)：ufNext=2261, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
