# RESULT R3499

- 时间：2026-12-26 04:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 114.281 -> 114.275 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1446 -> 1496 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=25 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2988193)

## 新收录 (1 张)

- orxyne｜Orxyne｜@orxyne｜打新｜focus:false｜links.x=https://x.com/orxyne｜极早期官号（tw=12、fwing=4），官号自宣 $ORX 即将 launch 并已上线多链索引基础设施，仍可参与

## 观察 / 拒绝

- watch (2): @Multisea_io（跨链NFT聚合/托管桥协议，有官网与预告，但偏基础设施且无明确mint/预售钟点，列观察。）, @ganjathang（创始人个人号，自述正构建 perpupfun，项目早期但无官方 mint 或参与入口。）
- reject (30): @0xAvii1（社区经理/KOL个人号，无自有项目或打新预告）, @Marvolo（垃圾/色情内容账号，无任何项目信息）, @squinkfun（$SQUINK 已发币上线并完成生态收购，属已上线老项目）, @sammyofweb0（NFT 资讯/转推型个人号，非项目官号）, @a_g_e_n_c（AgenC 已在 Solana 主网上线并有交易量，属已上线基础设施）, @carlwheezor（个人号，Pons 团队成员，无自有打新预告）, @moonsandhues（艺术家个人号，内容为哲学/艺术，无加密项目）, @luckygirlwtf（个人创意/魔法主题账号，无具体打新或 mint 预告）, @anya_trofimova7（Princeps 联合创始人个人号，算力市场属基础设施且无打新预告）, @rachael__nelson（Brandy 创始人个人号，内容为生活日常，无打新预告）, @TheCryptoPills（老NFT项目（2021年），非极早期新盘，无新mint/预售可参与。）, @DogiDrc20（2023年已发币的DRC20老项目，非极早期。）, @SubnetRadar（Bittensor数据分析工具/媒体号，非打新项目。）, @deadpouule（个人号，推广已上线的hookitfun平台，非极早期新盘。）, @CallitdotBuzz（$CALL已发币上线，非极早期新盘。）, @AnubisLayer1（2026年4月已主网上线的Layer1老项目，非极早期。）, @Zibitechfun（Solana后量子安全基础设施项目，属基础设施类，非打新。）, @clanker_world（已成熟运营的token发射平台，非极早期。）, @Rafacampos271（个人号，推广已上线$DOG社区，非项目官号。）, @MichaKlein1（个人艺术家号，非项目官号，且无新打新动作）, @Jova_Beta（$DOG 社区 KOL 号，已上线老币，非新项目官号）, @ThaCryptoSaiyan（个人音乐人/KOL 号，$DOG 内容宣传，非项目官号）, @J72MeDia（足球视频剪辑媒体号，与加密打新无关）, @Avimanyutwt（个人号，内容为 AI 工具推广与闲聊，无项目官号打新线索）, @3d_punk（NFT 艺术家个人号，旧白名单活动，非新项目官号）, @xing8047（个人 KOL 号，内容为游戏推广与闲聊，非项目官号）, @HandlesLink（已上线产品（@handle 收款），非极早期打新项目，无 mint/预售）, @Jiajia_OKX（OKX 官方社区大使/品牌经理个人号，非项目官号，无打新线索）, @EMPEROR158519（个人加密分析师号，仅转述 TapeOut 月度回顾，非项目官方账号也无新项目发布。）, @dogdatabtc（Bitcoin 上 $DOG 的数据终端与 DOG CITY 运营号，属基础设施/既有生态，非打新。）
- 404/失效 (1): @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3500)：ufNext=1496, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
