# RESULT R2854

- 时间：2026-12-12 13:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 5.698 -> 5.543 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 366 -> 416 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=82 nonNft=76 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=432, bytes=3046832)

## 新收录 (7 张)

- fatbellybob｜bob (fatbellybob)｜@fatbellybob｜台子/Meme｜focus:false｜links.x=https://x.com/fatbellybob｜官号极早期(fwing=2),bio直贴pump代币合约,持续发视频/图片预热,符合纯视频图片预热必收。
- thisisfineesol｜Fine｜@ThisisFineeSOL｜台子/Meme｜focus:false｜links.x=https://x.com/ThisisFineeSOL｜建号仅9天极早期,自有官网fine.fun并持续发图片/视频预热,项目定位清晰。
- bagworkerlayer｜Bagworker｜@BagworkerLayer｜台子/Meme｜focus:false｜links.x=https://x.com/BagworkerLayer｜极早期(fwing=0,tw=14),自有官网usebagworker.app,pump币已在链且分润运行,社交XP挖矿台子。
- mant3lxyz｜MANT3L｜@mant3lxyz｜Elysium 生态｜focus:false｜links.x=https://x.com/mant3lxyz｜Elysium 上浏览器 PoW 挖矿项目，官号活跃且仍可参与
- fallhavenweb3｜Fallhaven｜@fallhavenweb3｜GIWA｜focus:false｜links.x=https://x.com/fallhavenweb3｜极早期官号（tw=2）发布预告视频并称 launching soon，符合收录
- sento-base｜SENTO｜@SENTO_base｜台子/Meme｜focus:false｜links.x=https://x.com/SENTO_base｜2026年11月新建的Base极早期发射台，Q-Lock 24h内上线、活动进行中仍可参与。
- ownflowfi｜OwnFlow｜@ownflowfi｜打新｜focus:false｜links.x=https://x.com/ownflowfi｜极早期平台，$FLOW代币刚上线约一小时仍可参与，值得打新收录。

## 观察 / 拒绝

- watch (1): @xposuremarkets（官号仅 14 条推文，无明确 mint/预售预告，仅泛泛预热）
- reject (26): @kaleb0147（个人NFT/AI教育KOL号,内容为转发和评测他项目,非项目官号。）, @Hector001X（个人NFT玩家号,发的是自己参与whitelist与情绪帖,非项目官号。）, @morenatiyahh（拉各斯模特个人生活号,与打新无关。）, @bladethechamp（个人degen号且原创为0全转发,无自有项目。）, @0xSunRun（个人AI/Bittensor观点号,评论市场与项目,非项目官号。）, @lunar_vc（欧洲深科技VC基金号,发投资组合新闻,非打新项目。）, @openface_ai（开源AI模型镜像基础设施,官号明确no token/no product,属基础设施不收。）, @Stonks_Exchange（已上线运行的 memestock 发射台，非极早期新项目）, @BreathOfEstova（已上线公测的像素 MMORPG 游戏，非打新项目）, @MiningRabid（挖矿 YouTuber/博主个人号，非项目官号）, @BaseStonk（已上线运行的代币发射台，非极早期）, @crypto_ninjas（新闻资讯媒体号，纯 CAS20 标准科普解读，不收）, @playcambria（已发币上线的老游戏项目，非极早期）, @GOJIPOWER（已发币的 Solana meme 代币，且推文为行情分析，非极早期）, @clanker_world（2024年上线的成熟代币发射台，v5迁移中，非极早期。）, @Dogepay_DRC20（2023年老项目，DRC-20代币已上线，仅周边功能coming soon。）, @feeldotcash（Coinbase Ventures投资、产品已上线的成熟股票+代币发射平台。）, @rwaperp（RWA永续DEX自12/11起转reduce-only，停新开仓，非可参与打新。）, @HydrexFi（2025年上线的Base成熟DEX/流动性中心，非极早期。）, @yieldseekerxyz（2025年上线的AI收益自动化产品，属DeFi基础设施，非打新。）, @brailmarket（Base预测市场产品已上线且BMT代币已发，非极早期打新窗口。）, @caleb_banister（LayerZero联创个人账号，非项目官方号。）, @arilitan（LayerZero 前 COO 的个人生活号，非项目官号，无任何打新/发币预告。）, @asyncswap（CoW/CLOB 交易协议已上线运行、有实盘交易量与审计，非极早期项目。）, @amiasmg（QED Investors 投资人的个人账号，非项目官号，无打新线索。）, @AlienBaseDEX（2023 年已上线的 Base 老牌 DEX，已有 esALB 代币，属老项目非极早期。）
- 404/失效 (1): @kingprodi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2855)：ufNext=416, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
