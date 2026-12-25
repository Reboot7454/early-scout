# RESULT R3501

- 时间：2026-12-26 05:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 114.261 -> 114.258 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1546 -> 1596 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=26 nonNft=24 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2988786)

## 新收录 (1 张)

- handleslink｜Handles Link｜@HandlesLink｜打新｜focus:false｜links.x=https://x.com/HandlesLink｜项目官号极早期：只有30条推文、关注6，产品12月刚上线且现在就能接入使用；可用 X、Google、GitHub、Telegram 的 @ 直接多链收款，符合「官号+极早期仍可参与」。

## 观察 / 拒绝

- watch (2): @ioksapp（极早期项目官号但无可见推文与发售预告，先列观察。）, @luckygirlwtf（极早期有官网但官号未发发售预告，列观察。）
- reject (26): @Dev_Astral_（个人KOL/研究员账号，非项目官方，无自身发售。）, @sammyofweb0（个人NFT玩家号，转发他人抽奖与免费mint，非官号。）, @banger_city567（个人NFT猎手/KOL，记录买入挑战，非项目官号。）, @mykofly416（个人NFT收藏者，推广 JPEG Frens 抽奖，非项目官号。）, @MichMast（个人NFT收藏家账号，非项目官方，无发售信息。）, @Gathi32（个人NFT收藏家账号，非项目官号，无自身发售。）, @moonsandhues（个人艺术家/思想类账号，非加密打新项目官号。）, @anya_trofimova7（创始人个人号，项目为 compute 市场基础设施，非打新。）, @TheCryptoPills（2021年老NFT项目，已上线销售，非极早期可参与打新）, @deadpouule（个人号，推广已上线平台hookitfun，非极早期新项目官号）, @SubnetRadar（Bittensor数据分析工具号，非打新项目，属基础设施/媒体）, @Zibitechfun（Solana后量子安全基础设施，属基础设施类，非打新）, @AnubisLayer1（2026年4月已主网上线的老L1，非极早期）, @Rafacampos271（$DOG社区个人号，非项目官号，无新发行）, @Multisea_io（跨链NFT聚合/托管协议已上线运行，非极早期新发行）, @MichaKlein1（艺术家个人号，CryptoPills老项目，非极早期）, @Jova_Beta（$DOG社区个人号，非项目官号，无新发行）, @ThaCryptoSaiyan（加密说唱音乐人个人号，$DOG社区内容，非打新项目）, @ganjathang（这是创始人个人号，内容多为闲聊和零散开发进度；perpupfun 属于永续合约基础设施，没有 mint、白名单或代币参与入口。）, @Avimanyutwt（自称 stealth 创始人，但未披露项目名；内容为分享 AI 工具和免费算力额度，没有可验证项目与参与入口。）, @3d_punk（这是个人 NFT 艺术家账号；唯一有白名单的帖子是 10-11 的 Phase2 公售旧帖，近期只发行情，无新进度和可参与入口。）, @xing8047（这是中文个人 KOL，谈 TapeOut 感想，并为网页游戏「烈日王城」招募充值玩家，既不是项目官号，也不属于打新。）, @EMPEROR158519（个人分析师号，转发并评论 TapeOut、vperp、BestChange 等；没有自己的项目，也没有可参与入口。）, @Jiajia_OKX（OKX 官方社区大使和品牌经理的个人号，内容为交易所直播抽奖与科普宣传，非项目官号且无打新。）, @dogdatabtc（面向已上线 $DOG 的数据终端、DOG CITY 推广号；标的已上线属老项目，无新 mint 或参与入口。）, @J72MeDia（这是足球集锦剪辑和 TikTok 媒体号，全部内容为足球比赛与球员，与加密打新无关。）
- 404/失效 (1): @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3502)：ufNext=1596, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
