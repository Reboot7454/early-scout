# RESULT R3579

- 时间：2026-12-27 20:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 18、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.703 -> 112.699 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2329 -> 2379 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=402, bytes=2980516)

## 新收录 (2 张)

- kineticwallethq｜Kinetic Wallet｜@kineticwalletHQ｜打新｜focus:false｜links.x=https://x.com/kineticwalletHQ｜Ink 链极早期钱包官号，已官宣 $KIN 于 13:00 UTC 在 hookitfun 开盘并开放空投白名单，仍可参与。
- ravenetai｜RAVENET AI｜@RavenetAI｜打新｜focus:false｜links.x=https://x.com/RavenetAI｜极早期 AI 代理官号（tw=4），测试网已上线并开放每日任务与积分，仍可参与。

## 观察 / 拒绝

- watch (5): @ArcanusNetwork（隐私协议项目，正申请 Arc 资助，尚无代币/mint 预告）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期，PAWUP 测试网已开放，可创建并交易代币，仍可参与。）, @AfterkeyVault（Ink 链继承金库官号仅 2 条推文，测试网已上线但无代币/开盘预告，先观察。）, @upochtech（Robinhood Chain 上 AI 代理检查点项目，已有 CA 但未见开盘/预售预告，先观察。）, @spockwoz（这是 Corpus Protocol 创办人个人号，并非项目官号；产品已在线运行并已有 $CORPUS，本轮没有新的 mint 或白名单入口。）
- reject (27): @short_usd（个人创始人号，内容为增长/硬件观点，无项目打新预告）, @ultrapara（$SIPHON 已发币上线并公布 CA，属已上线项目）, @mcquonalds（$MCQ 已通过 Sentry 发射并空投，属已上线老项目）, @Im0x24（NFT alpha 抽奖/GTD 分发 KOL 号，非项目官号）, @RemiDaking（个人 NFT 收藏/评论号，无项目官号预告）, @0xKnownxd（NFT/代币行情评论 KOL 号，非项目官号）, @Money_1Dollar（$1 meme 币社区号，已上线交易）, @KarstenPalmer（个人 AI 开发者号，与加密打新无关）, @FardeemM（个人 AI/产品开发者号，无加密打新预告）, @SingulantChain（AI Agent 安全基础设施，非打新/发射台，不符合收录门槛。）, @paskywallet（钱包产品且 bio 已带 pump CA，代币已上线，非极早期打新。）, @voutwallet（2023 年老项目，RGB 钱包/发射功能已上线，非极早期打新。）, @Pq402dev（AI 代理支付基础设施，已在 Solana Edgenet 上线，非打新/发射台。）, @unseendotmoney（隐私交易协议已上线并有成交与销毁，非极早期。）, @extendedapp（老牌 Perp DEX，XTEN 已上线并销毁，非极早期打新。）, @dexblink_news（新闻/告警媒体号，非项目官方打新，不收录。）, @OpalDeskApp（Solana 场外私密报价工具，Devnet 产品，非打新/发射台。）, @EaglyFi（Hyperliquid 自营交易/Prop Firm，老项目，非打新。）, @epayelysium（$EPAY 已于 12-22 在 Uniswap v4 上线交易，属已发币项目，非极早期。）, @xlayerpad（$XPAD 已于 12-27 在 X Layer 上线交易，属已发币项目。）, @aiqiang888（个人 KOL/撸毛博主，非项目官号，按规则不收。）, @bitcoin2themars（TapeOut 生态 KOL/社区成员个人号，非项目官号。）, @maksimmoon（DogeOS 生态个人开发者/玩家号，DOGE MOON 游戏已上线，非极早期打新官号。）, @rakibmahmud2025（Web3 内容创作者/KOL 号，转发推广 ZEXVI 预售与 TapeOut 内容，非项目官号。）, @EMPEROR158519（这是 TapeOut 生态个人社区/KOL 号，并非项目官号，也没有自有项目或可参与的发新入口。）, @xing8047（这是个人中文 KOL/信徒号，原创仅 2 条，其余多为转推，无项目官网与参与入口。）, @0x_in4nn（这是个人宣传号，为 TapeOut 与已发币 $BEM 做内容包装，21 条中 16 条为转推，并无新发射。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3580)：ufNext=2379, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
