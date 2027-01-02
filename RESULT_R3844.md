# RESULT R3844

- 时间：2027-01-02 10:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 104.103 -> 104.092 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3111 -> 44 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=376, bytes=2991604)

## 新收录 (2 张)

- blotspireink｜Blot Spire｜@blotspireink｜打新｜focus:false｜links.x=https://x.com/blotspireink｜极早期官号（tw=6）已官宣 Ink 上免费 mint 并开放注册，仍可参与
- shortfuntrade｜ShortFun｜@shortfuntrade｜台子/Meme｜focus:false｜links.x=https://x.com/shortfuntrade｜极早期 Solana meme 发射台/交易终端（tw=6），官号已发布产品与 CA，仍可参与

## 观察 / 拒绝

- watch (3): @AgentDrop（近空壳账号：0 条时间线内容、无 bio、无官网、无项目定位，仅能从名字推测与空投相关，暂无法确认为极早期项目官号。）, @pinkpillco（媒体/内容品牌号（markets/culture/newsletter），仅发「pinkpill 2027」口号式表态，未出现 mint、预售、waitlist 等官方预告，暂列观察。）, @tardotfun（极早期官号但定位为跨链数据存储基础设施，非打新/发射台，暂列观察）
- reject (29): @kus_inaa（个人 NFT 收藏/主持号，仅替他人 mint（@hey_its_doodoo）做推广，非项目官号，无自身可参与动作。）, @NPC_68（链上 alpha/空投分析 KOL，推文为已上线项目（@metricxyz 积分、$STRC 等）观点解读，非自身项目官号。）, @lone13z（自述币圈退坑、记录 AI 副业与抖音小游戏的自媒体个人号，与加密打新无关。）, @oslopraiz（NFT 收藏/代言类个人 KOL 号（自述 I REP @FROGLINGS），推文为他人项目（@hoojafun、@keepitKrocco）吹水，非官方项目号。）, @Twinspalace（白名单搬运/alpha 分发个人号，连续推广 @whalesonink、@Wizart_INK、@Wooblz_rh 等他人项目 WL 活动，非这些项目官方账号。）, @ATLASDegens（Ink 上 NFT 项目，已于 10-25/26 完成 mint 并官宣售罄（Sold out），已上线非极早期。）, @KazzYuzaNFT（个人 alpha/喊单号（founder @Lurk_Labs，挂 ref 链接），推文为他人项目开盘攻略与风险提示，非项目官号。）, @RemyBlaireNews（NYSE 相关新闻主播个人媒体号，内容为宏观行情与节日问候，与加密打新无关。）, @Treggs6（个人号，仅泛谈支持建设者，无项目官号预告或可参与入口）, @DogiDrc20（已发币上线多年的 DRC20 老项目，非极早期）, @luciaprotocol（已发币并开启 Season 1 空投与 TGE 计划，非极早期）, @amiasmg（QED 投资人个人号，无项目官号预告）, @kaleidoswap（已上线主网产品并开源扩展，属成熟项目非极早期）, @QEDInvestors（传统 fintech VC 机构号，非打新项目）, @LiquidiumFi（已上线运营的比特币借贷协议，非极早期）, @Bakxys（LayerZero 高管个人号，仅评论已上线业务，非独立极早期项目官号。）, @sonsofsatoshi0（比特币 Ordinals 老项目，2024 年旧推为主，无当前可参与早期 mint 预告。）, @LayerZero_Labs（LayerZero 相关成熟协议官号，ZRO 已发行，非极早期打新项目。）, @blakecduncan（Alchemy 工程师个人号，讨论技术与行业，非项目官号。）, @LoopScale（已上线运行的 Solana 借贷协议官号，3.6 万关注，非极早期项目。）, @HalseyHuth（PayBox 团队成员个人号，非项目官号，且 PayBox 已正式上线。）, @PayBox（AI 钱包产品已上线 iOS/Android/Web，4.5 万关注，非极早期。）, @kleffew94（个人 KOL/工程师账号（x402 作者、前 Coinbase），非项目官号。）, @caleb_banister（LayerZero 联合创始人个人号，非独立项目官号。）, @arilitan（个人号（前 LayerZero COO），非项目官号，无早期项目预告。）, @omniriskio（AI 风控情报内容号，无代币分发、无 mint/预售或任何参与入口，属基础设施/媒体解读类非打新。）, @mboilyETH（个人比特币生成艺术家号，DMT-CENT 拍卖已于 11/23 结束，无新的可参与 mint。）, @Arietoshi（个人 Ordinals 艺术家号，仅进度型画稿更新，无官号确认的 mint/名单入口。）, @ryanzarick（LayerZero 联创兼 CTO 个人号，ATLAS/Zero 均已上线，非极早期无打新窗口。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3845)：ufNext=44, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
