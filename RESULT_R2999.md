# RESULT R2999

- 时间：2026-12-15 14:26 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 18.364 -> 18.17 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1382 -> 1432 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=60 nonNft=57 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=375, bytes=2813225)

## 新收录 (1 张)

- okeanperps｜Okean Perps｜@okeanperps｜打新｜focus:false｜links.x=https://x.com/okeanperps｜极早期官号，永续合约协议在 Robinhood Chain 与 Elysium 测试网 demo 可参与，属打新。

## 观察 / 拒绝

- watch (3): @clankerterminal（官号 12-14 才建、1 天涨至 8.4k 粉热度高，但全为拟人短句，无代币/mint/官网等任何发行线索，暂列观察。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期，RGB 比特币原生发射台已上线 signet 测试网，仍可参与，属打新/发射台。）, @frac314（个人号，预告oona wallet但无官号独立确认与参与窗口，列观察。）
- reject (26): @quoinmarkets（$QUOIN 代币与期权产品均已上线运行（真实手续费、回购销毁、持仓返费），属已发币上线项目，非未开盘打新。）, @Oliver6768（创始人个人号而非项目官号，内容为 ConvergeAI 旗下 Framia/Covey 产品营销，非打新发行。）, @0xhimark（个人号，内容为 milady 图片与 launchpad 玩笑吐槽，无自有项目官号定位或发行预告。）, @realfi_co（稳定币产品已在 Ethereum/Cardano 运行、sUSDrf 市值 $3.2M 级，属已上线老项目，非极早期打新。）, @BitshiftEnt（体素游戏工作室（2024 年起老号、1.5 万粉），属游戏类且无发行预告，不予收录。）, @iiamjeph（个人 KOL 号，内容为 AI 模型与动效作品、他人推文转发，无自有项目或打新发行信息。）, @jpomie（PayPal 支付业务高管个人号，发帖为 agentic commerce 行业评论，非项目官号。）, @robertjfclarke（个人号，身份为 Satflow/Qbit 创始人，近期内容为 Ledger Taproot 安全预警与个人生活，非新项目官号。）, @divikkk1（个人号，自行在 pumpfun 发的 $LAST 已上线并锁 dev 钱包，属已发币个人 meme，非新项目打新官号。）, @bitflow（Stacks 上成熟 DEX，已上线运营多年，非极早期打新项目。）, @Se_gunMM（个人号，转发挖矿/邀请链接，非项目官号。）, @crypto_ninjas（新闻资讯媒体号，非项目官号，CAS20 仅科普解读。）, @pantheonvaults（已上线运营的创作者指数金库产品，非极早期打新。）, @GraniteBTC（已上线比特币借贷协议，积分计划非新发行，非极早期。）, @Keepcaseapp（蓝光收藏 App，非加密项目，无代币/链上发行。）, @VelarBTC（已上线老项目且曾遭漏洞攻击，非极早期打新。）, @one_bns（Stacks 上已运营的 BNS 身份项目，非极早期打新。）, @ArkadikoFinance（2021年老项目，Stacks稳定币协议，已上线运行，非极早期打新。）, @PinkBrains_io（DeFi内容工作室/媒体号，非项目官号，无打新标的。）, @perptools（2024年已上线perp DEX，非极早期，且为成熟产品。）, @GIWA_by_Upbit（Upbit基础设施链，主网未上线但属基础设施，非打新标的。）, @bensilvertown（个人号，消费社交App创始人，非加密打新项目。）, @dansilvertown（个人号，消费社交App联合创始人，非加密打新项目。）, @stx（已更名Tenero的老项目工具号，非极早期。）, @Yorick_up（LeverUp生态KOL/推广号，非项目官号，无独立打新标的。）, @quanqi413（TapeOut/BEM社区KOL个人号，非项目官号，无打新窗口。）
- 404/失效 (2): @1, @Segunmm
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3000)：ufNext=1432, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
