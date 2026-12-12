# CONTRIBUTING

本仓库是课程内容的唯一创作源头。本文约定内容的结构、基本动作与验收标准。

## 结构

层级（课程 → 可选阶段 → 课时 → 场景 → 步骤）、文件构成、命名与上架路径规则见 [README.md](README.md) 的「目录结构」一节——结构与规则只写在那里，本文件不重复。

具体课程与课时信息只写在各课程 `README.md` 和根 `README.md` 的「课程清单」里。`AGENTS.md` 只放结构与规矩，不记录具体课程、课时或链接清单——它一列就会过时，还会和 README 打架。

## 基本动作

### 新增课程

在根目录建英文目录，并放 `README.md` 占位；同时在根 `README.md` 的「课程清单」补一行，写明定位与现状。

### 新增课时

按 README「目录结构」的课时构成建 `lessonN-<slug>/`，至少写 `index.md` 与 `index.json`；`N` 取课程内的下一个序号。

### 编辑内容

内容只在 `data/profile` 写一次，产出两种格式：Markdown 给人看，JSON 给机器吃。修改后按 README 的双格式规则同步另一份，保持一致。

### 迁移课时

跨课程移动课时用 `git mv` 保留历史，移入后课时序号重置为目标课程内的序号，例如从 `lesson3-github` 移入空课程即为 `lesson1-github`。迁移改变课时所属的课程，重命名只改 slug，两者不要混淆。

### 提交

先在 `data/profile` 内提交改动并推送到远端，再在 `quanttide-course` 更新子模块指针，提交并推送。

## 验收标准

贡献被接受需满足以下条件。

- 目录与命名符合 README「目录结构」的约定，课时序号在课程内连续唯一。
- 每个课时的 `index.md` 与 `index.json` 内容一致，包括标题、场景与验收标准。
- 每个课时有验收标准（`acceptance` 的 `criteria`、`method`、`on_fail`），每个场景有异常分支（`exception`）。
- 若课时有课件 `index.html`，其标题字符串与 `index.md` 同步。
