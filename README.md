# quanttide-profile-of-course-development

课程开发档案。记录真实问题如何被一步一步分解和解决——目录结构即内容。

## 目录结构

结构、命名与上架规则的正本在本节，改动以本节为准。

```
<course>/                       # 课程，如 software-engineering
├── README.md                   # 课程说明与课时索引，必须有
├── index.html                  # 可选：课程关系图（生成产物，勿手改结构）
├── hello-world.html            # 可选：入门任务——未成课时的平铺课件
├── index.md                    # 可选：需求/规划文档，尚未成课时（如 data-engineering/）
├── assets/                     # 可选：课程级素材
├── phaseX-<slug>/              # 可选：阶段层（如 vibe-coding/phase1-intro），阶段内是课时
└── lessonN-<slug>/             # 课时，N 为课时序号，课程内唯一
    ├── index.md                # 必须：场景清单、依赖关系、验收标准（给人看）
    ├── index.json              # 必须：机器可读，平台服务端直接加载上架
    ├── index.html              # 课件（手写）——与课程根的关系图 index.html 不是一回事
    ├── 0X-<slug>.md / .json    # 可选：单场景脚本与数据，e1- 前缀是预判的岔路（失败是学习内容）
    └── *.mp4                   # 可选：演示视频，给场景配演示
```

### 规则

- **双格式成对**：`index.md` 给人看、`index.json` 给机器吃，改一处必须同步另一处，标题、场景、步骤、验收标准保持一致。
- **课件名统一 `index.html`**：课时目录内的课件一律叫 `index.html`（2026-12 起）；`vibe-coding/` 的 `lesson-1-plan.html` 是历史命名，待对齐，暂不迁移。
- **上架路径**：`apps/qtcloud-course/src/lite/src/courses.ts` 里 `material` 填本仓相对路径，站内落位 `courses/<课程目录>/lessons/<课时目录名>.html`——嵌套课时取课时目录名，平铺文件取文件名，由 `scripts/sync-material.sh` 搬运，与 `materialHref()` 同一套规则。
- **特殊文件一行说明**：每个课程 README 列课时索引，并用一行写清本课程的非常规文件（根下的 `hello-world.html` 是入门任务、`index.html` 是关系图、`index.md` 是未成课时的文档）。
- **阶段层可选**：课程下可按需分阶段（`phaseX-<slug>/`），不分阶段就直接 `lessonN-<slug>/`；阶段只是分组，不改变课时内部构成。

步骤的三种文件各有消费者：`.json` 给机器（对接平台服务端 API）、`.mp4` 给演示、`.md` 给「为什么这么做」。

## 课程清单

具体课程与课时的信息登记在本节与各课程 `README.md` 里，**不写进 `AGENTS.md`**——那份只放规矩。课时细节以各课程 README 为准，本表只记定位与现状。

| 课程 | 定位 | 现状 |
|---|---|---|
| [software-engineering/](software-engineering/) | 软件工程 | 课时1：Zed 开发环境 |
| [devops-engineering/](devops-engineering/) | DevOps 工程 | 课时1：GitHub 开源协作 |
| [communication-management/](communication-management/) | 沟通管理 | 课时1：飞书协作 |
| [data-engineering/](data-engineering/) | 数据工程 | 仅 `index.md` 需求与规划，未成课时 |
| [english-language/](english-language/) | 英语 | 仅 `index.md` 规划（句法分析为主），未成课时 |
| [vibe-coding/](vibe-coding/) | 氛围编程 | 四章 16 课全部成教案（三件套齐全，每课内置验证三步）：第一章四课含现实段一课（看板+ERP 合并）；第二章四课是同一个项目的四圈——每圈四步都走完、只磨准一环（需求 → 意图 → 规格 → 实现），留 v1-v4 四版对照，一课一轮真反馈，且刻意不设数量门槛、验收看学生自己的判断准不准；第三章四课 GitHub 协作（连连看，含外部反馈进团队流程）；第四章四课：开仓库 → 找人 → 接反馈 → 陌生人闭环，最后一环必须有真实陌生人 |
| [vibe-working/](vibe-working/) | 氛围办公（通识段） | Phase1 五课成课时（只用公开数据，总裁视角只答挣钱） |
| [vibe-creating/](vibe-creating/) | 氛围创作 | 课时 1-3 与 2.1-2.3 成课时 |
| [vibe-writing/](vibe-writing/) | 氛围写作（通识段） | Phase1 五课成课时，规划见 `vibe-writing/index.md` |
| [course-development/](course-development/) | 课程研发 | 只有 `hello-world.html` 课件，尚未成课时（前身 vibe-teaching，不再单开氛围教学课程） |
| [career-development/](career-development/) | 职业发展 | 入门任务 `hello-world.html`，生产实习的前置 |
| [production-internship/](production-internship/) | 生产实习 | 四周一个 Phase，课时未成课件；`lesson1-second-brain/` 是开课前实操材料 |
