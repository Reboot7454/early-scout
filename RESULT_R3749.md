# RESULT R3749

- 时间：2026-12-31 11:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.685 -> 108.683 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1478 -> 1528 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=412, bytes=3018159)

## 新收录 (2 张)

- pogofam｜Pogo｜@Pogofam｜台子/Meme｜focus:false｜links.x=https://x.com/Pogofam｜官号为极早期项目（仅7条推文、10个关注者），自己宣布将推出 X Layer 社交可发币平台，并只写 Coming soon；该项目仍可参与，因此按新收录规则的两条要求收录。
- lasthandfun｜Lasthand｜@lasthandfun｜台子/Meme｜focus:false｜links.x=https://x.com/lasthandfun｜Solana 极早期发射台官号（84 粉、157 推），推出 60 秒统一价拍卖+Lean 4 验证，产品 live 仍可参与发射。

## 观察 / 拒绝

- watch (2): @Treggs6（个人号，讨论 Launch to Seed 与 CAS20 生态，但无官号预告或可参与入口。）, @Kascade_Network（极早期官号仅 1 条原创介绍，无 mint/预售或参与入口，先观察。）
- reject (29): @farmingdotfun（像素农场 MMO 游戏账号，账号介绍自述无代币、无空投，属于游戏类，不收录。）, @airdropfamer_（空投与研究类 KOL 内容账号，非项目官方推特，不收录。）, @TheBlackZedef（个人 NFT/meme 收藏与转发账号，无自有项目或发行，不收录。）, @Theendin_（个人 KOL/研究账号，持续推广 @prophubpro 并点评 Heddle 等他方项目，非项目官号。）, @prophubpro（预测市场的 Prop Firm 付费挑战平台，非代币或 mint 发行，且创建 2026-07、已运营数百条推文，不属打新。）, @degenscenes（NFT/mint 信息聚合 KOL 账号，内容为推广他人项目，非项目官方推特。）, @zacodil（个人安全研究员、NEAR 生态 KOL，非项目官号，也无自有发行。）, @arminbuilds（个人账号，任职 OpenAI，非加密项目官号，无任何发行。）, @UdyHighs（2018 年创建、22.5 万推文的老牌 KOL 号，内容为 $STONK/$EMU 喊单，非项目官号。）, @232（个人号，内容为日常闲聊与 AI 吐槽，无项目或打新信息。）, @caissonone（X Layer 发射台已上线运营（83 个代币、$600K 交易量），非极早期。）, @luciaprotocol（已发币 $LCI 并开启 Season 1 空投，TGE 定于 2027 Q1，非极早期。）, @newgodev（个人安全研究员账号，内容为开源工具与审计，非项目官号。）, @0xjerrrry（KOL 个人号，讨论 X Layer 台子币，非项目官号。）, @zksecurityXYZ（加密安全审计公司官号，属基础设施服务，非打新项目。）, @hashdex（老牌加密 ETF 资管公司官号，非极早期打新项目。）, @CocoroShibaCoin（BNB Chain 社区 Meme 已公布合约并公平发射上线，属已发币上线项目，不满足极早期仍可参与。）, @0xTugg（个人工程师账号，仅提及在 build @pairdotfund，非项目官号，也无任何参与窗口。）, @noir_wallet（隐私钱包基础设施产品，v2.3.2 等版本迭代成熟、1085 推，非极早期打新标的。）, @AtlasPool_io（已运营的 BTC 独立矿池，属成熟基础设施，无打新/预售参与窗口。）, @syntral_（AI agent 目录工具已上线，无代币/mint/预售，属基础设施工具非打新标的。）, @wangjunjieGG（个人 Web3 投研 KOL 账号，非项目官号，内容为转推/NFT 抽奖。）, @AnubisLayer1（主网 2026 年 4 月已上线的 EVM L1，运营近 9 个月，属成熟基础设施项目。）, @ZeroScanNet（LayerZero Zero 链的第三方社区区块浏览器，非发行方官号，无打新/空投信息。）, @longbowlend（Robinhood Chain 借贷协议已上线运营，属 DeFi 借贷基础设施，非极早期打新。）, @S_L_V_R_FUN（$SLVR 已在 Robinhood Chain 上线并持续挖矿、销毁与分红（已支付 2,200 ETH），属已发币运行中的项目，不是仍可参与的极早期打新。）, @mfanyu17（个人中文行情 KOL 号，发 BTC/SUI/NIGHT 解盘与生活内容，非项目官号，也无任何可参与的早期发行。）, @EMPEROR158519（TapeOut 社区成员/内容创作者号，非 TapeOut 官方推特；介绍 TapeTape 等既有生态产品，无项目首发或可参与窗口。）, @Fantoumi（个人艺术家号，运营 Shibu Doge Puppets 并推广早已运行的 $SHIBU，属老项目+个人号，无新发行。）
- 404/失效 (4): @https, @TokyoAfterglow_, @DivoraAgent, @DELTAXLayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3750)：ufNext=1528, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
