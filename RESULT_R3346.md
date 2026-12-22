# RESULT R3346

- 时间：2026-12-22 20:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 124（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 117.244 -> 117.096 | spendUsdEst≈0.1220
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 30 -> 80 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=358, bytes=2878274)

## 新收录 (2 张)

- gitforkpad｜GitFork｜@GitForkPad｜打新｜focus:false｜links.x=https://x.com/GitForkPad｜极早期官号(14粉/6推)自述即将发布代币细节并已跑测试交易，仍可参与
- modelagentic｜Model Agentic Protocol｜@ModelAgentic｜打新｜focus:false｜links.x=https://x.com/ModelAgentic｜官号宣布在 Base 部署 $MAP 代币并介绍协议，极早期可参与，符合收录。

## 观察 / 拒绝

- watch (5): @Nodaltracesi（SI基础设施/agent工具，非打新发射或代币首发，仅列观察）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上无许可 NFT 发射台，官号已上线主网并开放 STRK 铸造，属极早期可参与项目。）, @freedom_browser（去中心化浏览器已融资并开放 TestFlight，但无代币或 mint 预告，暂列观察。）, @Rougeaiwork（官号仅 2 条推文，宣称多模型 AI 发射台与 $ROUGE，但无具体 mint 或参与入口，列观察。）, @r0computer（2026-12-18 新建的 Base 上 AI 隐私推理项目官号，SDK/MCP 刚放出但全文无代币、无 mint/whitelist/waitlist 等可参与预告，先列观察待其官号明确开盘或空投动作。）
- reject (27): @Washedupke3d（个人交易日记/YouTube博主，无项目、无官网、无任何打新预告）, @VickyQi17（Kraken/Ink 生态 KOL 与增长负责人个人号，非项目官号）, @fabletrun（AI API/沙箱基础设施产品，非打新项目，无代币或发射预告）, @maimascotbsc（Giggle Academy 粉丝号，自述非官方，已发 $MAI 代币，非极早期可参与）, @tonyfcarter（个人文学/影视评论号，与加密打新无关）, @OpenAlmondHQ（仅1条转推、无原创、无官网无定位，无法确认项目）, @hotdogbebrave（个人生活故事号，与加密打新无关）, @fouadmatin（OpenAI 安全负责人个人号，非加密项目）, @officenoun（已发 $OFFICENOUN/$FLOOR13 代币并上线 pump.fun，属已发币老项目）, @CubaneSpace（企业级加密执行基础设施，非打新/发射台，无代币或参与入口）, @packedcc（已上线运营的创作者终端/交易工具，非极早期打新项目）, @perptools（DEXTools官方永续DEX，已发币$TOOLS并申请CMC收录，属老项目）, @LayerZero_Labs（LayerZero Labs官方实体号，已发币ZRO，非极早期）, @voutwallet（已上线运营的比特币RGB钱包，非极早期打新）, @RollAMate（EVVM为2023年起建设的EVM基础设施，非打新项目）, @MynerBtcMining（已在Raydium发币上线的挖矿项目，非极早期）, @TycoonsGo（Web3社交游戏平台，游戏类按规则不收）, @Testnetly（测试网任务聚合媒体/工具号，非项目方打新）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，无打新预告。）, @arilitan（LayerZero 前高管个人号，非项目官号，无打新预告。）, @hackhackai（Solana AI 审计工具，已获 Colosseum 奖项并商业化，属基础设施非打新。）, @usebido（采购软件项目，已获 Colosseum 投资并明确无代币，非打新。）, @thomasmc（个人号，发布 Verity 后量子签名器等个人项目，非项目官号打新。）, @amiasmg（QED 投资人个人号，非项目官号，无打新预告。）, @TheInsumerModel（项目已上线运营的 InsumerAPI 钱包鉴权/签名基础设施，官网、文档、x402 明码计费均已可用，属已上线基础设施且无任何代币或 mint/预售/白名单预告。）, @QEDInvestors（老牌 fintech 风投机构官号，内容全为行业报告、IPO 统计与合伙人访谈，无任何项目级打新动作。）, @Bakxys（LayerZero Labs CBO 的个人账号，以转推为主，内容为 ATLAS 已上线后的宣传，非项目官号且无任何早期打新可参与动作。）
- 404/失效 (1): @solcmine
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3347)：ufNext=80, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
