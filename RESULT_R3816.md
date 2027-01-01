# RESULT R3816

- 时间：2027-01-01 20:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 106.274 -> 106.222 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1711 -> 1761 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=56 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=393, bytes=3007490)

## 新收录 (3 张)

- dannyhongblog｜HumanBehindArt｜@DannyHongBlog｜打新｜focus:false｜links.x=https://x.com/DannyHongBlog｜官号预告 HumanBehindArt 申请已开放并因超额暂停，属极早期可参与项目，符合收录门槛。
- foldsatxyz｜Foldsat｜@foldsatxyz｜打新｜focus:false｜links.x=https://x.com/foldsatxyz｜极早期官号（tw=20/fwing=4）发布Coming soon预告，仍可参与
- tikli-fun｜Tikli｜@tikli_fun｜打新｜focus:false｜links.x=https://x.com/tikli_fun｜官号极早期（建号数天、tw=7、粉 47）且有独立官网 tikli.fun，官号已宣布产品上线仍可参与（存 SOL 由 AI 代付购买），符合「官号+极早期仍可参与」两条，无钟点不构成不收录。

## 观察 / 拒绝

- watch (3): @stinkray404（官号已公布$STINK合约并称1111枚像素NFT，但未见明确mint/预售开放预告，先列观察。）, @CryptoSammy（个人KOL号，提及Tuck免费mint预告但非项目官号，先列观察。）, @ChameoXtech（X Layer 上 agent 治理 vault 极早期项目（tw=6、fwing=10），但当前仅发机制科普帖，未见 mint/预售/额度等可参与动作，本轮列 watch 继续观察是否公布参与入口。）
- reject (28): @PlatipusHQ（iGaming老虎机游戏工作室，非加密打新项目，属游戏类排除。）, @TheOnlyQuam（个人生活/创意类账号，无项目或打新信息。）, @degenpackfi（项目已正式上线并完成TGE，属已发币上线项目，不再收录。）, @BowenWang18（River AI联合创始人个人号，AI模型公司，非加密打新项目。）, @VarFND（无任何推文，无项目信息，无法判断。）, @GeneralAnalysis（AI安全研究机构，非加密打新项目。）, @satstatsapp（已发币$STATS并完成burn，属已上线老项目。）, @leftclickbuynft（成熟NFT艺术项目，已多期发行，非极早期打新）, @Treggs6（个人号，非项目官方账号）, @ZKProofport（ZK隐私基础设施项目，非打新发射类）, @DogiDrc20（2023年老项目，已发币上线）, @turretobelisk（代币已上线交易，非极早期）, @pawansatoshi（个人号，仅一条测试网水龙头推文）, @luciaprotocol（已发币空投且TGE临近，非极早期）, @amiasmg（个人号，VC合伙人非项目官号）, @kaleidoswap（已上线主网产品，非极早期打新）, @QEDInvestors（2016 年老牌 fintech 风投机构号，内容为行业研报与投资观点，非打新项目、无参与入口。）, @LiquidiumFi（已上线的 BTC 跨链借贷产品，官号均为用法教程与年度数据复盘，属老项目，非极早期打新。）, @Hoodl2wiki（Robinhood Chain 资讯聚合/百科号，几乎全是转推，无自有项目与打新动作。）, @Bakxys（LayerZero Labs 高管个人号，内容为公司宣传与转推，非项目官号也无参与入口。）, @TheAntAcademy（NFT 教育/研究类 KOL 个人号，内容为社区日常与项目推广，非极早期可参与打新项目。）, @Leanboysol（Solana 后量子签名硬件项目，代币已在 pump 上线并持续交易，官号在跑 bug bounty，属已发币上线项目。）, @LayerZero_Labs（LayerZero Labs 主体官号，ZRO 早已发币，属成熟老项目，仅发金库增持公告。）, @reflectmoney（a16z 支持的稳定币收益平台，产品多已上线运营并进入 Tranches V2，属成熟基础设施项目。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊与账户抽象技术观点，非项目官号。）, @otherworld_xx（2016 年老牌艺术 IP 官号（2.2 万推、4.5 万粉），官号无任何 mint/白名单/发射预告，也无仍可参与入口，非极早期打新。）, @notabene_id（2020 年成立的 Travel Rule 合规基础设施公司，B 端合规网络，非极早期打新且无参与/发射入口，基础设施不收。）, @LoopScale（已上线运营的 Solana 借贷协议（3.6 万粉、多条收益金库在产品中），已发币上线的成熟 DeFi 项目，无新发射或早期窗口。）
- 404/失效 (4): @https, @linuz_00, @izzyvanz, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3817)：ufNext=1761, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
