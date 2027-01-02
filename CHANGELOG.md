# CHANGELOG

所有显著变更都将记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)。

版本遵循语义化版本规范：0.0.x（探索期）→ 0.x.y（验证期）→ x.y.z（正式期）

---

## [Unreleased]

### 新增

- 新增智能体工程课程档案：`agent-engineering/README.md` 与协作摩擦题单素材 `agent-engineering/assets/2027-01-02-friction-bank.md`（phase1 题目来源）
- 新增智能体工程课时1「Hello World 智能体」：`agent-engineering/lesson1-hello-world-agent/` 的 `index.md` 与 `index.json`，先做出可运行智能体与启动说明；示例题目改为「读本地文件、用原文回答」（生产里真有人要的答案，不用数行数这类没人关心的指标），并附参考案例代码 `example/hello_agent.py` 与启动说明 `example/README.md`
- 新增 DevOps 工程课时3「发布序列」：`devops-engineering/lesson3-release-sequence/` 的 `index.md` 与 `index.json`（原智能体工程发布序列移入，题单题一），按「产物由智能体产出、人只给边界与验收」梳理场景；新增 `devops-engineering/README.md` 与根 README 课程登记

## [0.1.1] - 2026-12-16

### 变更

- 清理与平台重合的课程档案：只保留 `production-internship/`；AI 编程／创意／办公／写作及其他成课时课程的内容已合并进课程云平台，不再在本仓保留副本

### 修复

- 转义 `index.json` 内未转义的 ASCII 双引号（38 个文件），恢复严格 JSON 合法性

## [0.1.0] - 2026-12-15

### 新增

- 课程研发档案首次发布：收录各课程 README、课时 `index.md` / `index.json` 及配套素材
- 生产实习课程文档拆分：`requirements.md`（企业需求）、`intent.md`（设计意图）、`syllabus.md`（课程规划与规则）
- DevOps 工程新增课时2「使用量潮第二大脑」，由生产实习迁入
- 生产实习 syllabus 新增报名渠道、考核标准与班级评分先例

### 变更

- 课程内容与口径按 2026-12 更新：氛围编程四章 16 课、氛围写作／创作／办公 Phase1 等课时成教案
