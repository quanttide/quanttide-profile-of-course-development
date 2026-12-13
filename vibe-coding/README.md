# 氛围编程课程

四个阶段一层层换「与现实的关系」：为自己 → 为熟人 → 为团队 → 为陌生人。主线与判断见 [`index.md`](index.md)。四章共 16 课，全部已成教案，每课目录内 `index.md`（场景与验收）＋`index.json`（机器可读）＋教案 HTML 三件套齐全。

阶段目录：`phase1-intro/`（第一章，含现实段那一课）、`phase2-familiar/`（第二章）、`phase3-team/`（第三章）、`phase4-stranger/`（第四章）。

**第二章走的是四圈同一个东西**：同一位熟人、同一个软件走四遍，每圈四步（需求 → 意图 → 规格 → 实现）都走完，只把其中一个环节磨得更准——2.1 需求、2.2 意图、2.3 规格、2.4 实现；每圈留一版（v1 到 v4），第四课把 v1 和 v4 摆在一起，精细是怎么长出来的一眼看得出来。别再按「一课只做一个环节、做完就不碰实现」的老口径读。

**这一章刻意不设门槛**：做几件、写几条、问几个人，都由学生自己判断；验收看的是他的判断准不准（能不能在没人提示下说清这一版该动哪里、动完是否真好、外人的反应是否在他预判之内），不是交付物齐不齐。给学生的格子与三步只是参考维度，不是勾选清单。

**每一课末尾都有同一个「验证三步走」**：自核（照本课验收逐条判、每条配证据）→ 换人（把当时的半成品交给一个没参与的人，你只观察）→ 只改卡点再复测。目的是反复验证：单步看不出走样，停下来验一次才知道刚才那一步对不对。没有专门的验证课——验证落在每一课末尾，越往后换的人越远（2.1-2.3 可以是同一位需求人，2.4 必须换成没用过的人，第四章必须是真实陌生人）。

## 课时索引

| 章 | 课时 | 内容 | 这一课的验证对象 |
|---|---|---|---|
| 一 · 为自己 | [phase1-intro/lesson1-hello-world](phase1-intro/lesson1-hello-world/) | 照着做 Hello World：复制一句话，拿到能发给朋友的链接 | 一个没看过的人自己点一遍（另有 26 秒引导视频上站、40 秒演示片留档） |
| 一 · 为自己 | [phase1-intro/lesson2-coffee-shop](phase1-intro/lesson2-coffee-shop/) | 换个壳：玩法不动，只换皮 | 没看过的人玩新旧两版，他说得出「这是同一个游戏」才算 |
| 一 · 为自己 · 现实段 | [phase1-intro/lesson3-store-erp](phase1-intro/lesson3-store-erp/) | 看板与 ERP 一课：得分换成营业额 → 让一笔订单能扣掉库存、缺货会报警，自己录 20 单 | 一个没看过的人自己录三单、看一眼板 |
| 一 · 为自己 | [phase1-intro/lesson4-brochure](phase1-intro/lesson4-brochure/) | 拿出去：找真人来玩，手段自选（宣传册只是其中一种） | 真人 ≥3 人玩了并记下原话，改一版复测 |
| 二 · 为熟人 | [phase2-familiar/lesson1-needs](phase2-familiar/lesson1-needs/) | 2.1 第一圈 · 磨准需求：把这个人弄懂到能替他做判断（形态自己定）＋ 顺手把其余三步糙着走完，出 v1 | 念给需求人听；再请一个没参与的人读，他说得出「这个人缺什么」 |
| 二 · 为熟人 | [phase2-familiar/lesson2-intent](phase2-familiar/lesson2-intent/) | 2.2 第二圈 · 磨准意图：这一版做什么、不做什么、凭什么（做几件自己判断）＋ 出 v2，与 v1 对照差在取舍 | 需求人＋一个没参与的人对「不做」的那些表态 |
| 二 · 为熟人 | [phase2-familiar/lesson3-spec](phase2-familiar/lesson3-spec/) | 2.3 第三圈 · 磨准规格：写到别人照它做不出别的东西（含难看的分支）＋ 出 v3，与 v2 对照差在准没准 | 没参与的人只读规格（不看东西）说出屏幕该长什么样 |
| 二 · 为熟人 | [phase2-familiar/lesson4-impl](phase2-familiar/lesson4-impl/) | 2.4 第四圈 · 磨准实现：一处一处做、一处一验、走偏记偏差 ＋ 出 v4，与 v1 摆在一起看四圈怎么变精细 | 换一个**没用过**的人上手（不是需求人，他前几轮已碰过） |
| 三 · 为团队 | [phase3-team/lesson1-issue](phase3-team/lesson1-issue/) | 3.1 挑错：把抱怨写成四段式 issue（在哪／出了什么／该是什么／怎么复现） | 同桌只读 issue 照第④段复现得出来 |
| 三 · 为团队 | [phase3-team/lesson2-pr](phase3-team/lesson2-pr/) | 3.2 认领别人 issue，fork 里改一处，提只做一件事的 PR | 没参与这条 issue 的同学能判断「只做了一件事」 |
| 三 · 为团队 | [phase3-team/lesson3-review](phase3-team/lesson3-review/) | 3.3 评审三问 → 合并 → 关 issue → 给贡献者留一句话 | 被评的作者改完，同一位评审再看一次 |
| 三 · 为团队 | [phase3-team/lesson4-external](phase3-team/lesson4-external/) | 3.4 外部反馈：班外的人拉进来，一句话转 issue → 分诊会 → 认领 → PR → 合并 → 回告 | 没参加分诊的同学看得出「为什么接、为什么不接」 |
| 四 · 为陌生人 | [phase4-stranger/lesson1-open-repo](phase4-stranger/lesson1-open-repo/) | 4.1 开仓库：README 四段、LICENSE、CONTRIBUTING、已知问题，无痕环境跑通 | 一个没参与过的人照 README 从零跑通 |
| 四 · 为陌生人 | [phase4-stranger/lesson2-spread](phase4-stranger/lesson2-spread/) | 4.2 递出去找人：一对一私信只问一件小事，建接触表 | 没参与的同学复核接触表：哪些算「真打开」 |
| 四 · 为陌生人 | [phase4-stranger/lesson3-inbound](phase4-stranger/lesson3-inbound/) | 4.3 接住反馈：先回「收到」→ 复现 → 分类 → 回复 → 落地或明说不做 | 同一位外部人复测：他提的那个问题还在不在 |
| 四 · 为陌生人 | [phase4-stranger/lesson4-stranger](phase4-stranger/lesson4-stranger/) | 4.4 陌生人闭环验收：真实外部人＋具体问题＋你落地并告知 | **硬要求：不是同学、家人、老师，也不是 AI**；证据包五样，另请一人逐条核 |

## 说明

根下 `index.html` 是课程体系关系图（vibe-coding 作为根，往外接游戏与企业产品两条自选路径），与课时内容无关。课件 `lesson-N-plan.html` 是历史命名，全课统一沿用，按 `data/profile/README.md` 的规矩暂不迁移。课时 1 的两条视频（上站的 `assets/guide.mp4` 与留档的 `demo.mp4`）及其来源与重做方式，见 `phase1-intro/lesson1-hello-world/video/README.md`。

口径按 2026-12-13 日志定型，另有三处已改，都别照旧读：门店看板与真实门店 ERP 合成第一章第 3 课，排在「拿出去」之前，目录已迁入 `phase1-intro/lesson3-store-erp/`（原 `phase2-realworld/` 已撤）；第一章原「自己设计」那一课已去掉，第一章现在是照着做 → 换壳 → 换到真店 → 拿出去；每一课都内置验证三步，不单设验证课，越往后换的验证人越远。

第二章同日改了两轮口径，都别照旧读：先是「四层各占一课」改成「同一个东西走四圈、每圈只磨准一环」——四课的四步都走完，粗糙度按圈递减，每圈留一版 v1-v4；接着又把门槛式要求全撤了（原先写的「做三件」「不超过五条」「六格必须填满」「至少两行」这类），验证从「照验收清单逐条打勾」改成「自判 → 交人 → 对照」，看的是学生自己的判断准不准。按「2.1 只做需求、后面才碰实现」的老读法，或按清单式验收去读，都会把这一章读歪。
