# RESULT R3382

- 时间：2026-12-23 14:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 136（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.138 -> 116.135 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1830 -> 1880 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2885049)

## 新收录 (3 张)

- robopadsol｜RoboPad｜@RoboPadSOL｜台子/Meme｜focus:false｜links.x=https://x.com/RoboPadSOL｜Solana 上极早期的机器人主题发射台，账号 12-20 才建立、官号仅 6 条推文；用户仍可 3D 设计机器人并发币，交易费会自动采购真实零件，因此属于仍可参与的发射台，予以收录。
- openrattlebase｜OpenRattle｜@openrattlebase｜台子/Meme｜focus:false｜links.x=https://x.com/openrattlebase｜Base 上建号 3 天的极早期社区项目，官号持续自述，并通过 @clanker_world 提供免费发币入口，仍可参与，因此按极早期官号项目收录。
- memehubtrade｜MemeHub｜@memehubtrade｜台子/Meme｜focus:false｜links.x=https://x.com/memehubtrade｜MemeHub 是 Solana 的 meme 发射台或 meme pad；官号明确表示 NFT 仍在售、Bond 阶段可进场、Creator Fee 与 NFT 奖励按小时分发，用户仍可参与，因此按发射台规则收录。

## 观察 / 拒绝

- watch (2): @Blockpaws88（极早期像素meme号(74粉/3粉随/新号)，但无任何官推动态与mint信息，信息不足先列观察）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 极早期无许可 NFT 发射台官号，Genesis 3,333 NFT 仍可 mint，符合新收录门槛。）
- reject (29): @PlayAstrocade（公司已在 2022 年建立账号、有 705 条推文的 AI 游戏创作平台，没有代币，也没有打新或预售预告，属于游戏平台，因此不收录。）, @Machiz（Lightspeed 风投高管的个人账号，内容为 VC 网站与播客分享，不是项目官方推特，因此不收录。）, @KrakenWalletHQ（Kraken 官方自托管钱包产品账号，2022 年已有钱包、2024 年建立该账号，属于成熟老项目，没有打新动作。）, @Zerodartz（隐私研究方向个人 KOL 账号，时间线无官号原创内容，无项目发行信息。）, @boot_GENESIS（项目自币的 CA 已发出（pump.fun 样式），内容为 Claude 驱动 AI 岛屿文明模拟叙事，属于游戏或内容类且已发币上线，不构成可参与打新窗口。）, @Queen25921733（南非建筑与清洁用品供应商的个人或企业号，内容为实体生意推销，与加密打新无关。）, @axiboinc（加拿大 Waterloo 的机器人硬件公司官方账号，正在展示人形机器人平台，但没有代币、mint 或加密发行信息，属于基础设施或硬件类，不收录。）, @amiasmg（QED Investors合伙人个人号，非项目官号，无任何mint/预售/打新信息）, @Uni_Hexa（已上线的BTC原生资产交易市场(v1.3.0)，成熟产品非极早期发行，无新mint/预售）, @ZKGraph（已在Solana/Starknet上线并发行自有代币(bio含CA)，属已发币上线平台，非极早期）, @QEDInvestors（老牌VC机构官号，侧重金融科技投资研究，非打新项目）, @Peplord（PulseChain内容/KOL账号，非项目官号，非新项目）, @Bakxys（LayerZero Labs CBO个人号，非独立打新项目官号）, @Testnetly（已上线运营的测试网导航/撸毛平台(2021年老号)，非极早期发行项目）, @CrusherHODL（PulseChain链上分析师/KOL个人号，非项目官号）, @LayerZero_Labs（LayerZero Labs机构/财库公告号，项目已发币(ZRO)上线，属老项目/基础设施）, @dr_pegger（个人 PulseChain 分析 KOL，非项目官号，无打新或预售动作。）, @VexicanHexican（PulseChain/Hex 个人社区 KOL，非项目官号，无打新信号。）, @blakecduncan（Alchemy 个人开发者/基础设施从业者，非项目官号，无打新。）, @DeFiTriggs（PulseChain 个人 KOL，内容为行情与社区互动，非项目官号。）, @yourfriendSOMMI（加密 YouTuber/个人 KOL，宏观行情评论，非项目官号且无打新动作。）, @LoopScale（Solana 借贷协议，36k 关注、2021 年创建，属成熟项目而非极早期打新。）, @HalseyHuth（个人账号，MoonPay/PayBox 从业者及投资人，非项目官号，无打新。）, @PayBox（AI Agent 钱包/支付基础设施，45k 关注且已成熟运营，非极早期打新或发射台。）, @kleffew94（个人账号，x402 合著者/前 Coinbase 员工，非项目官号，无打新动作。）, @Auto_Router（AI 模型路由工具产品号，非加密项目，官号无任何代币、mint 或预售线索，属基础设施不收。）, @heypcbai（AI 硬件/PCB 设计平台，非加密项目，官号无代币、mint、白名单或预售任何线索，基础设施不收。）, @caleb_banister（LayerZero Labs 联合创始人个人号，LayerZero 早已发币上线，非极早期项目官号，个人号不收。）, @arilitan（前 LayerZero Labs COO 的个人号，原创仅 2 条且最早为 4 月，无任何新项目或发行、白名单预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3383)：ufNext=1880, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
