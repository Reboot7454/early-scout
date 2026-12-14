# RESULT R2982

- 时间：2026-12-15 05:55 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 22.767 -> 22.575 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 532 -> 582 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=80 nonNft=72 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=20 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=374, bytes=2826519)

## 新收录 (1 张)

- terrazzo｜Terrazzo｜@_terrazzo｜打新｜focus:false｜links.x=https://x.com/_terrazzo｜官号 12-14 新建、fwing=9、tw=10 极早期，自有官网与 Solana 篮子公司金库机制，代币刚上线 DEX 仍可参与，符合新收录两条件。

## 观察 / 拒绝

- watch (2): @useodall（本轮重看：官号 12-14 新建、官网 useodall.com 与「intelligence 市场」定位在，但 0 条推文、无任何预告或参与入口，暂列 watch 待发预告。）, @useodall（极早期但零推文、无任何官号预告，仅第三方追踪捕获，暂列观察）
- reject (36): @kokos_p0v（个人生活向推文号（TikTok 链接），无项目、无代币或预售线索。）, @tsha444（个人号（thetasoftware 联创），仅一条 UI 闲聊推文，无项目预告或链上资产。）, @shiv_arcanist（个人号，做 AI 代码信任层创业（tryarcanist），非链上打新或代币首发。）, @richxphan（个人号，AI 视频创业创始人（takeover），无代币、mint 或链上参与入口。）, @SchoenfeldTeddy（个人员工号（The Sentience Company 幕僚长），推的是数字分身 AI 产品，无代币或预售。）, @0xcoconutt（RelayProtocol 商务个人号，推文为生活与观点随笔，无新盘或极早期项目线索。）, @Topj33t（ThePitApp 创始人个人号，产品（跟单评分/SL-TP）已上线数月且无代币或预售，不属极早期可参与打新。）, @Gkas23（MoonPay 产品负责人个人号，多为转发与行业评论，无项目官方预告或参与入口。）, @kokos_p0v（个人生活号，无任何加密项目或打新内容）, @tsha444（个人创始人号，非项目官号，无打新预告）, @shiv_arcanist（个人号，讨论AI与加密话题，无项目官号打新预告）, @richxphan（个人创始人号，内容为创业与AI视频观点，无打新预告）, @SchoenfeldTeddy（个人号，讨论数字孪生公司，非加密打新项目官号）, @0xcoconutt（个人号，内容为生活与观点，无项目打新预告）, @Topj33t（个人号，推广已上线产品ThePitApp，非极早期打新）, @Gkas23（个人号，MoonPay产品负责人，无打新预告）, @bitflow（已上线成熟DEX，非极早期项目）, @itl_brazil（已发币项目社区号，TGE临近但属老项目，非极早期）, @crypto_ninjas（加密新闻媒体号，非项目官号，无打新预告）, @neutronium_xyz（链上射击游戏项目，游戏类按规则不收）, @TryQuantire（已发币上线pumpfun，属已上线项目非极早期）, @GraniteBTC（已上线成熟BTC借贷协议，非极早期）, @CoinIntelOrg（行情分析媒体号，非项目官号，无打新预告）, @LayerZero_Labs（LayerZero Labs官方号，已发币成熟项目，非极早期）, @caleb_banister（个人号，LayerZero联合创始人，无打新预告）, @VelarBTC（已上线成熟BTC DeFi项目，且曾遭漏洞事件，非极早期）, @arilitan（LayerZero 前高管个人号，非项目官方号，无任何打新/预售预告。）, @one_bns（2023 年即在运营的 Stacks 比特币身份层老项目，非极早期、无新预售。）, @amiasmg（QED 合伙人个人号，讨论金融科技/宏观，与打新无关。）, @QEDInvestors（风投机构官方号，发布行业研报与播客，无任何新项目 mint/预售。）, @ArkadikoFinance（2021 年即上线的 Stacks 稳定币老项目，仅日常科普，非极早期。）, @Bakxys（LayerZero CBO 个人号，转发公司合作动态，非极早期项目官推。）, @blakecduncan（Alchemy 工程师个人号，讨论后量子签名等基础设施话题，非项目官号。）, @LoopScale（Solana 链上信用市场成熟项目，且近期受攻击暂停，非极早期新标的。）, @HalseyHuth（PayBox 创始人个人号，讨论 AI agent 工具，非项目官推也无新开盘。）, @PayBox（PayBox 已上线多端产品且粉丝 4.5 万，非极早期、无预售或 mint 预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2983)：ufNext=582, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
