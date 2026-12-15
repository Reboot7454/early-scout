# RESULT R2997

- 时间：2026-12-15 13:26 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 18.9 -> 18.699 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1282 -> 1332 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=63 nonNft=59 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2818821)

## 新收录 (3 张)

- fdaofun｜FDAO FUN｜@fdaofun｜台子/Meme｜focus:false｜links.x=https://x.com/fdaofun｜BNB Chain 社区驱动 Meme 发射台，官号极早期且预告即将上线（🔜），仍可参与。
- askquarry｜Quarry｜@AskQuarry｜台子/Meme｜focus:false｜links.x=https://x.com/AskQuarry｜官号仅1条推文、fwing=0，有独立官网并首发演示视频，产品定位清晰，属极早期官方预告，予以收录。
- housedotbet｜house.bet｜@HousedotBet｜台子/Meme｜focus:false｜links.x=https://x.com/HousedotBet｜官号创建于12-13、仅2条推文、fol=2，定位全链上公平 casino 并已发 Keno/Limbo 预览图，属极早期官方预告，予以收录。

## 观察 / 拒绝

- watch (5): @clankerterminal（2026-12-14 新建号且 fwing=0，只发拟人化文案，无官网、代币或参与入口；没有依据收录，先列观察。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Bitcoin 原生 RGB 代币发射台，signet 测试网 + 水龙头已开放可参与，属极早期发射台。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 官方 L2，主网尚未上线、测试网进行中，官方号确认可用，仍可参与，符合极早期门槛。）, @outrun_market（官方账号极早（fol=37、创建11-28），但0条原创、仅转发，官号自己未发任何预告，列观察不建卡。）, @frac314（创始人个人号发布 oona wallet 预览视频并指向 @oonacompany，非项目官号，暂列观察待官号确认。）
- reject (24): @HamXspace（这是粉丝账号，不是项目官方号；HAMX 代币已在 Pump.fun 上线交易，已过极早期可参与阶段。）, @jack__sanford（Sherlock 联合创始人个人号，只谈安全审计与行业观点，没有新项目发行。）, @Oliver6768（ConvergeAI CEO 个人号，只展示 AI 产品视频，无线索表明有代币或链上发行。）, @0xhimark（个人号，只发 milady 图片和 launchpad 玩笑，无自有项目预告或参与方式。）, @realfi_co（官方号但 USDrf/sUSDrf 已上线并有 $3M 级市值和定期收益发放，已过极早期。）, @nado3capital（个人技术分析号，只发 ZEC/BTC/SOL/TAO 行情观点，没有项目发行。）, @BitshiftEnt（游戏工作室号，内容为体素美术和视频更新，按规则游戏类不收录。）, @iiamjeph（个人 KOL，内容为 GPT/AI 工具分享和 TG 引流，无项目发行或参与入口。）, @jpomie（PayPal 支付高管个人号，只评论 agentic commerce 经济模型，无新项目发行。）, @bitflow（Stacks 头部 DEX，已上线运营并代币运行两年，非极早期打新。）, @Keepcaseapp（蓝光/4K 碟片收藏管理 App，非加密项目，仅 waitlist。）, @crypto_ninjas（加密新闻科普媒体号，CAS20 标准解读类媒体/KOL 不收。）, @pantheonvaults（Solana 创作者指数金库已上线 90+ 并运行代币，非极早期新盘。）, @GraniteBTC（比特币借贷协议已上线并推积分计划，非极早期打新。）, @VelarBTC（Bitcoin DeFi 已发 $VELAR，且 PerpDEX 曾遭攻击，老项目。）, @one_bns（Stacks 上 BNS 身份协议已运营多年，非极早期新盘。）, @ArkadikoFinance（Stacks 老牌稳定币协议，已上线多年，非极早期打新。）, @LibertySwapFi（已上线多年 PulseChain DEX（$PCOCK），存量老项目，非极早期打新。）, @PinkBrains_io（DeFi 研究型媒体/创作者工作室，非项目官号，不收。）, @perptools（DEXTools 官方永续 DEX，已上线并接入 LayerZero Atlas，存量产品不收。）, @_wayland（私人市场合规证券平台（Rule 506(c) 仅合格投资者），非加密打新，不收。）, @bensilvertown（个人号（Frenzy/Lapse 创始人），消费社交应用，非加密打新项目。）, @dansilvertown（个人号（@scifico 联合创始人），分享消费应用增长数据，非加密打新。）, @stx（STXTools 已更名 Tenero 的老项目，官号仅迁移/旧域名关闭公告，非极早期新项目。）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2998)：ufNext=1332, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
