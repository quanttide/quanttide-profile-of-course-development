# quanttide-profile-of-course-development

课程研发档案。记录真实问题如何被一步一步分解和解决——目录结构即内容。

当前本仓保留尚未迁入课程云平台的档案：生产实习、高级微观经济学、智能体工程与 DevOps 工程；其余课程的课时与内容实体已合并进课程云平台，不再在本仓重复维护。

## 目录结构

结构、命名与上架规则的正本在本节，改动以本节为准。

```
<course>/                       # 课程，如 production-internship
├── README.md                   # 课程说明与课时索引，必须有
├── index.html                  # 可选：课程关系图（生成产物，勿手改结构）
├── hello-world.html            # 可选：入门任务——未成课时的平铺课件
├── index.md                    # 可选：需求/规划文档，尚未成课时（如 production-internship/）
├── assets/                     # 可选：课程级素材
├── phaseX-<slug>/              # 可选：阶段层（如 production-internship/phase1-intro），阶段内是课时
└── lessonN-<slug>/             # 课时，N 为课时序号，课程内唯一
    ├── index.md                # 必须：场景清单、依赖关系、验收标准（给人看）
    ├── index.json              # 必须：机器可读，平台服务端直接加载上架
    ├── index.html              # 课件（手写）——与课程根的关系图 index.html 不是一回事
    ├── 0X-<slug>.md / .json    # 可选：单场景脚本与数据，e1- 前缀是预判的岔路（失败是学习内容）
    └── *.mp4                   # 可选：演示视频，给场景配演示
```

### 规则

- **双格式成对**：`index.md` 给人看、`index.json` 给机器吃，改一处必须同步另一处，标题、场景、步骤、验收标准保持一致。
- **课件名统一 `index.html`**：课时目录内的课件一律叫 `index.html`（2026-12 起）。
- **上架路径**：`apps/qtcloud-course/src/lite/src/courses.ts` 里 `material` 填本仓相对路径，站内落位 `courses/<课程目录>/lessons/<课时目录名>.html`——嵌套课时取课时目录名，平铺文件取文件名，由 `scripts/sync-material.sh` 搬运，与 `materialHref()` 同一套规则。
- **特殊文件一行说明**：每个课程 README 列课时索引，并用一行写清本课程的非常规文件（根下的 `hello-world.html` 是入门任务、`index.html` 是关系图、`index.md` 是未成课时的文档）。
- **阶段层可选**：课程下可按需分阶段（`phaseX-<slug>/`），不分阶段就直接 `lessonN-<slug>/`；阶段只是分组，不改变课时内部构成。

步骤的三种文件各有消费者：`.json` 给机器（对接平台服务端 API）、`.mp4` 给演示、`.md` 给"为什么这么做"。

## 课程清单

具体课程与课时的信息登记在本节与各课程 `README.md` 里，**不写进 `AGENTS.md`**——那份只放规矩。课时细节以各课程 README 为准，本表只记定位与现状。

| 课程 | 定位 | 现状 |
|---|---|---|
| [production-internship/](production-internship/) | 生产实习 | 四周一个 Phase，课时未成课件 |
| [advanced-microeconomics/](advanced-microeconomics/) | 高级微观经济学 | 只有课程大纲，课时未成课件 |
| [agent-engineering/](agent-engineering/) | 智能体工程 | 课程 README、协作摩擦题单素材与课时1（Hello World 智能体），其余课时未成课件 |
| [devops-engineering/](devops-engineering/) | DevOps 工程 | 课时3（发布序列），其余课时已在课程云平台 |

其余课程（AI 编程／创意／办公／写作、软件工程、沟通管理、数据工程、英语、课程研发、职业发展）的内容已合并进课程云平台，不再保留档案副本。
