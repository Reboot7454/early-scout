# RESULT R3835

- 时间：2027-01-02 06:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 104.649 -> 104.64 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2661 -> 2711 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=29 nonNft=26 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2998649)

## 新收录 (1 张)

- lobby-ws｜Lobby｜@lobby_ws｜打新｜focus:false｜links.x=https://x.com/lobby_ws｜极早期虚拟城市项目官号（fwing=1），已开放 onboarding 可 claim avatar/block/mount，符合官号预告收录。

## 观察 / 拒绝

- watch (3): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期X Layer发射台官号，已上线主网且仍可创建/交易代币，符合发射台收录。）, @unlinkd_xyz（极早期X Layer支付应用官号，但仅2条推文、无明确mint/参与或上线预告，暂列观察。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: GIWA（Upbit 官方 L2）唯一官号，主网尚未上线仍处极早期，测试网/Dojang 可参与。）
- reject (29): @Mcpee_xr（个人生活/创作杂谈账号，无项目、无 mint 或预售线索。）, @kus_inaa（个人 NFT 收藏者/主持人，仅转述 @hey_its_doodoo 的 mint，非项目官号。）, @0xNakita（Social Mining 内容型个人号，无自有项目或发行预告。）, @MKrupper13630（AI Agent 办公工具开源项目，非加密资产/打新项目，且无官网与发行线索。）, @nftpricefloor（2021 年成立的老牌 NFT 数据/聚合平台，非极早期项目。）, @jicapal（个人号，内容为闲聊/模型/市场吐槽，无项目发行信息。）, @pinkpillco（市场文化媒体/品牌号，粉丝近 2 万且无早期发行或参与入口。）, @RemyBlaireNews（财经新闻主播个人号，非加密项目官号。）, @jzl86（Google DeepMind 研究员个人号，非加密打新项目。）, @Q512coin（已上线并出块2万，属已发币老项目，非极早期可参与打新。）, @Treggs6（个人KOL号，讨论代币与投资观点，非项目官号。）, @ZKProofport（隐私ZK基础设施项目，非打新/发射台，且无参与窗口。）, @DogiDrc20（2023年已发币的DRC20老项目，非极早期。）, @luciaprotocol（已发$LCI并开启空投、TGE在Q1 2027，属已发币项目。）, @kaleidoswap（已上线主网扩展与开源产品的成熟BTC基础设施，非极早期打新。）, @LiquidiumFi（已上线运营的BTC借贷协议，有真实业务量，非极早期打新。）, @sonsofsatoshi0（2024年已发币的Ordinals/BTC老项目，非极早期。）, @iruletrenches（交易员个人KOL号，内容为喊单与挖矿梗，非项目官方推特，无可参与的极早期发行。）, @HQuarterma43504（个人历史/人类学话题号，推文与加密无关，非项目官方推特。）, @Keya_9x（Web3 内容创作者/大使个人号，仅科普宣传 TapeOut，非项目官方推特。）, @WeirdW3Nerd（个人KOL号，发第三方 NFT 的 GTD/FCFS 抽奖，非项目官方推特。）, @scout_sensei（0 推文、2 关注的站点账号，定位为被 Google/AI 收录的投票榜单，非加密打新项目。）, @MatthewChang（机器人与先进制造公司创始人个人号，推文为商业与信仰，与加密打新无关。）, @0xbrys（个人投资人/KOL 号，GIWA 指南属第三方内容，非项目官方推特。）, @EMPEROR158519（TapeOut 生态个人/大使号，宣发 TapeTape、Fusebox 等已上线产品，非极早期新发项目官号。）, @xing8047（个人KOL号，以转推为主推广 tapeout，非项目官方推特，无早期可参与机会。）, @uncommongoods_（DMT-NAT 已在运行并由矿池分发，官号只是社区宣发和比特币安全预算科普，没有可参与的早期 mint/预售。）, @0x_in4nn（个人 KOL 号，原创仅 2 条、19 条为转推，只做 TapeOut/$BEM 生态转发造势，非项目官号和可参与早期发射。）, @cryptolution101（链上数据分析师/YouTuber 个人号，只做 $DOG 行情与 BTC 新闻播报，非项目官号也无任何早期发行。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3836)：ufNext=2711, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
