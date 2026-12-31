# RESULT R3773

- 时间：2026-12-31 23:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.381 -> 108.375 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2678 -> 2728 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=26 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=3013657)

## 新收录 (8 张)

- memenewsnet｜Meme News Network｜@memenewsnet_｜台子/Meme｜focus:false｜links.x=https://x.com/memenewsnet_｜极早期官号（tw=2）自宣$MNN将launch soon，仍可参与
- thesavageclub｜The Savage Club｜@thesavageclub_｜打新｜focus:false｜links.x=https://x.com/thesavageclub_｜官号极早期（12-28 创建、3 推、178 粉），明示 2,222 件 onchain art 免费 mint 并将上线 Robinhood App，仍可参与 GTD。
- blurhoodrh｜Blurhood｜@Blurhoodrh｜打新｜focus:false｜links.x=https://x.com/Blurhoodrh｜官号极早期（12-27 创建、仅 1 推、22 粉），简介明示在 @RobinhoodCrypto 免费 mint，仍可参与且未开盘。
- memushrh｜ME Mushrooms｜@MEMushRH｜打新｜focus:false｜links.x=https://x.com/MEMushRH｜Robinhood Chain 极早期多眼蘑菇 NFT，官号 12-30 已发 WHITELIST OPEN 并办 OG 抽奖，仍可参与。
- hood-wanted｜HOOD WANTED｜@Hood_Wanted｜打新｜focus:false｜links.x=https://x.com/Hood_Wanted｜Robinhood Chain 极早期 meme 角色 NFT，官号预告「Something weird is coming…More soon」并称 GTD FREE MINT、Collab Now Open。
- mekahood｜Mekahood｜@Mekahood｜打新｜focus:false｜links.x=https://x.com/Mekahood｜Robinhood 链极早期像素机甲可动收藏品官号，12-31 刚上线并称 Awaiting deployment to Robinhood，尚可参与。
- muppetsink｜Muppets｜@Muppetsink｜打新｜focus:false｜links.x=https://x.com/Muppetsink｜Ink Chain 极早期官号首推预热链上银行/自主 NFT 叙事，附官网并喊早期者评论，仍可参与。
- theruzai｜Ruzai｜@TheRuzai｜打新｜focus:false｜links.x=https://x.com/TheRuzai｜极早期原创 IP NFT（10,000 枚）官号，有官网并开放报名「看是否被选中」，仍可参与。

## 观察 / 拒绝

- watch (3): @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（12-08 创建、27 推、72 粉），已在 Elysium(99901) 部署并开放控制台与 SDK，无钱包签名即可参与，进入 Elysium 黑客松。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号官宣 Pre-TGE 空投 Season 1 进行中（至 1 月中，奖励 1-20 发放），TGE 定于 2027 Q1，仍可参与且未发币上线。）, @DohmFinance（Alkanes Bitcoin L1 储备协议，Bonding 已于 10-01 关闭、主网未上线且近 3 个月无更新，暂无可参与窗口，列观察。）
- reject (23): @zerotorich（个人KOL号，仅转发他人项目GTD抽奖，非项目官号）, @aymandefi（KOL营销/播客号，非项目官号）, @mdp_sec（安全研究员个人号，与加密打新无关）, @Raedchen_（个人开发者号，讨论内容系统与账号问题，非项目官号）, @azgog（个人KOL号，转发他人项目广告，非项目官号）, @sr_faucet（已发币上线（Solana pump CA），非极早期未开盘项目）, @RunningJarvis（已发币（$STRK）的meme/机器人号，非极早期未开盘项目）, @mangusxbt（个人KOL号，讨论空投与挖矿，非项目官号）, @chaddu（高尔夫俱乐部创始人个人号，与加密打新无关）, @ResatoshiRST（主网已上线并在3家交易所交易、矿池与行情站均已收录，属已发币上线项目，非早期可参与打新。）, @Treggs6（个人号，内容为观点评论与 @Seedplex_io 的 Launch to Seed 转发，非项目官号且无自开放参与窗口。）, @StarknetBro（Starknet 社区 meme/氛围号，仅图片短句与 TG 引流，无项目主体与任何可参与发行窗口。）, @bestinslotxyz（BRC20 主维护方与 BISDEX 团队，2019 年老号、产品已长期上线运行，无早期 mint/预售窗口。）, @StarkMoustache（$STACHE 已于 10 月上线交易（175 持有者、已 82 天），属已发币上线 meme，非早期。）, @Ducatstable（比特币 L1 借贷/稳定币协议，主网 12-16 已上线并发行 UNIT/DUCAT，非极早期打新。）, @noir_wallet（隐私钱包产品已上线并发布 v2.3.2 更新，属成熟基础设施，非打新项目。）, @pium__official（日本服饰零售品牌官号，内容为线下门店与新品发售，非加密打新项目。）, @StarknetDegenz（$DEGENZ 社区 meme 币已发币并交易，2024 年老项目，非极早期打新。）, @mfanyu17（个人 KOL 号，内容为行情评论与币安/OKX 感想，非项目官方推特。）, @RGBAssociation（这是 RGB 协议协会的机构官方账号，内容主要是漏洞赏金规则和行业论坛视频，尚未出现 mint、预售或白名单等可参与的早期动作。）, @web3lgx（这是个人中文 KOL 和日报类账号，只转述 TapeOut 生态动态，没有项目方行为，因此不收录。）, @Fantoumi（这是成熟的 Shibu Doge Puppets 艺术家或品牌个人账号，已在 DogeOS 上做 dapp，没有新的 mint 或预售可参与。）, @qzipcash（$QZIP 已公布合约地址并上线交易，且已销毁 2.1% 供应量，属于已发币开盘项目而非极早期可参与的打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3774)：ufNext=2728, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
