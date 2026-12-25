# RESULT R3505

- 时间：2026-12-26 07:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 114.218 -> 114.217 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1746 -> 1796 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=25 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2989265)

## 新收录 (3 张)

- tactix-fun｜TACTIX｜@tactix_fun｜台子/Meme｜focus:false｜links.x=https://x.com/tactix_fun｜官号确认 TACTIX 于 12-25 刚上线（Core 链发币/交易台子），仍处极早期可参与，已跑出首个社区币 CORDOVA。
- zecterminalfun｜ZecTerminal｜@zecterminalfun｜台子/Meme｜focus:false｜links.x=https://x.com/zecterminalfun｜官号 12-24 新建，Zcash 生态一体化终端/发币台子已上线 API 与自有币，社区币 $HUSH 刚迁移，极早期仍可参与。
- floodalertpf｜FLOOD｜@FloodAlertPF｜台子/Meme｜focus:false｜links.x=https://x.com/FloodAlertPF｜官号 12-26 刚建，FLOOD 发币台子已开始把 creator fee 注入流动性池，极早期仍可参与发射。

## 观察 / 拒绝

- watch (2): @kerlve（个人 web3 内容创作者（@0xMiden 贡献者），非 itia 官号；其发布 itia genesis 12/29 13:00 UTC 细节属第三方转述，仅列观察不建卡。）, @Multisea_io（跨链NFT聚合器，官号有coming soon但定位为基础设施/工具，暂列观察）
- reject (28): @Gathi32（个人 NFT 收藏号，非项目官方账号；推文为收图、抽奖与晒持仓，无自身发射或参与窗口。）, @Joseadeoye（个人生活/吐槽号，仅转发他人 mint 链接，非项目自身官号。）, @Merynlo（个人参与号，反复发各种 free mint 打卡（BLOCKBOND、Plump、Genera 等），不是这些项目的官号。）, @yugenioo（个人数据研究/评论号（自建聪明钱 radar），无自身项目或可参与入口。）, @Mahoragapolymat（个人开发者/活跃号，只有一条 OpenSea 移动端体验贴，无项目官宣。）, @wslhca（个人打卡号，转发/发布 BLOCKBOND、ink20 推广链接，非项目官方。）, @FINZY_X（个人 KOL/主播号，推文为八卦与 @CleanWireINR 推广，无自身项目发行。）, @0xAvii1（个人社区管理员号（SeizeCTRL/ovolsnft），无自身项目或新发行。）, @dilgsy（个人 NFT 收藏家号（BAYC 持有者），内容为买图晒照，无项目官号身份。）, @CanaryFunds（已上市ETF发行商，非极早期打新项目）, @TheCryptoPills（老NFT项目，已发币上线，非极早期）, @deadpouule（个人号，非项目官方账号）, @Zibitechfun（Solana后量子安全基础设施，属基础设施类不收）, @hashdex（老牌ETF发行商，非极早期项目）, @AnubisLayer1（主网已上线老项目，非极早期）, @Rafacampos271（个人号，$DOG社区粉丝，非项目官号）, @DiscoveryAlert（股票/矿业行情资讯类，非加密打新）, @MichaKlein1（个人艺术家号，非项目官方）, @Jova_Beta（$DOG 社区内容号，仅转发音乐视频/祝福，非新项目也无 mint 或预售线索，属已上线老 meme。）, @ThaCryptoSaiyan（加密说唱歌手个人号，围绕 $DOG 做音乐内容，无独立项目或打新线索。）, @J72MeDia（足球集锦剪辑媒体号，与加密无关。）, @Avimanyutwt（个人号自称 stealth 建设中，推文为 AI 工具折扣与随机吐槽，无项目实体、地址或 mint 线索。）, @3d_punk（老 NFT 艺术家号，最近白名单/公开发售帖为 10 月旧帖，近期仅行情闲聊，无新预告。）, @xing8047（中文个人号，内容为 TapeOut 观点与游戏拉人充值，无官方项目或可参与的新发行。）, @EMPEROR158519（个人号，转发 TapeOut 月报与交易所推广，无自身项目或 mint 信息。）, @Jiajia_OKX（这是OKX社区大使的个人品牌号，内容为直播和抽奖活动，既不是新项目的官方账号，自身也没有官方推特，因此不符合新收录的两条要求。）, @dogdatabtc（该账号是已上线$DOG生态的比特币数据终端和DOG CITY游戏号，不是本轮新发行资产，而且没有新的mint或预售。）, @Strive（Strive是纳斯达克上市的比特币储备公司，$ASST、$SATA、$SATS已公开交易，属于成熟的上市公司，并非早期打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3506)：ufNext=1796, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
