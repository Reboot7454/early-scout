# RESULT R3044

- 时间：2026-12-16 13:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 151.995 -> 151.838 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 515 -> 565 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2862200)

## 新收录 (3 张)

- czgoat-bsc｜GOAT - The Yellow Goat｜@czgoat_bsc｜台子/Meme｜focus:false｜links.x=https://x.com/czgoat_bsc｜极早期 BSC meme 官号，已发合约并预告中国羊年主题，仍可参与。
- splinepad｜Spline｜@splinepad｜台子/Meme｜focus:false｜links.x=https://x.com/splinepad｜极早期 Solana 自定义 bonding curve 发射台，官号已发币并迁移，仍可参与，属台子/Meme。
- volumefun｜Volume｜@volumefun｜台子/Meme｜focus:false｜links.x=https://x.com/volumefun｜极早期 AI 做市发射台，官号刚发币并上线，仍处早期可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期可编程发射台，官号预告并仍可参与，属 DogeEVM 生态。）
- reject (30): @QbitDotOrg（QBT 已主网上线并开放兑换，属已发币老项目，非极早期打新。）, @yizzle_ev（个人交易员账号，招聘预测市场交易员，非项目官号。）, @sigdonator（个人预测市场交易员账号，无项目或代币信息。）, @1stprompt（个人 AI 开发者账号，讨论开源模型，非加密打新项目。）, @thisisan_dy（个人号，仅转发他人 free mint 白名单，非项目官号。）, @getmintmoney（支付公司官号，已运营产品，非极早期打新项目。）, @smolemaru（个人艺术家/项目运营者账号，已有 $zaibatsu 等代币，非极早期新项目。）, @bradenjhancock（AI 研究者/投资人个人号，非加密打新项目。）, @psonsini（VC 合伙人个人号，非项目官号。）, @perptools（已上线运行的 perp DEX，非极早期打新项目。）, @CallPutApp（已上线期权交易应用，非极早期打新，且属基础设施/交易台。）, @TheOfficialCICo（$CIES 已发币上线 DEX Screener，属已上线老项目。）, @crypto_ninjas（新闻研究类媒体号，非项目官号，不收录。）, @LayerZero_Labs（LayerZero 官方实体号，非极早期打新项目。）, @Dog_Planet_ERC（已运行多年的 NFT/挖矿游戏生态，非极早期打新项目。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，不收录。）, @nomorelabs（已运营两年多的成熟 Ordinals 艺术团体，新合集 Comrades of the Hood 明确推迟至明年，非极早期可参与筹新。）, @baltexio（已上线的隐私跨链兑换服务，14k+推文、成熟产品，非极早期打新。）, @arilitan（个人号（前 LayerZero COO），无自身项目筹新。）, @amiasmg（个人号（QED 合伙人），VC 观点/转发，无筹新。）, @QEDInvestors（老牌 fintech VC 机构官号，非极早期发射/筹新项目。）, @Bakxys（个人号（LayerZero CBO），非自身项目官号筹新。）, @blakecduncan（个人号（Alchemy 开发者），无项目筹新或 mint。）, @LoopScale（已上线的借贷信用协议，36k+粉丝，非极早期筹新。）, @HalseyHuth（个人号（Moonpay/Paybox 建设者、投资人），非项目官号筹新。）, @PayBox（已上线的 AI Agent 钱包产品（iOS/Android/Desktop/Web），45k+粉丝，非极早期筹新。）, @flarememecoins（这是独立 Flare 生态数据与问答型账号，并非项目官方账号，也没有任何代币发射或可参与的打新入口。）, @omniriskio（该账号发布的是泛泛的交易心得，最后更新在 6 月，已停更约半年，既没有代币发行也没有可参与的入口。）, @Kinetiq_xyz（这是已上线运营的成熟项目（39k 关注），Elysium 已于 11-09 主网上线，既不属于 testnet 或 announed 阶段，也非早期。）, @JackieWupimc（这是一个个人玄学账号，空口承诺「十年后送 108 枚」，既没有项目、合约、官网，也没有任何 mint 信息。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3045)：ufNext=565, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
