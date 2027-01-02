# 参考案例：Hello World 智能体

这是课时1 的参考案例代码——一份合格产物长什么样。学员仍按自己的三行题目让 AI 产出自己的智能体，这里只用来对照。

产物两件：`hello_agent.py`（可运行的智能体）与本文件（启动说明）。

## 题目（三行）

- 输入：一句自然语言指令——「data/profile/agent-engineering/README.md 里写的课程目标是什么？」
- 工具：`read_file`，读取当前目录以内的本地文本文件。
- 输出：文件里的原句，能逐字对回原文。

## 装

只要有 Python 3（3.8 及以上），不用 `pip install`——代码只用标准库。

检查一下：`python3 --version`。

## 配

三个环境变量（以 DeepSeek 为例；换成其他 OpenAI 兼容接口，只改 `LLM_BASE_URL` 与 `LLM_MODEL`）：

```sh
export LLM_BASE_URL=https://api.deepseek.com/v1
export LLM_API_KEY=sk-你的密钥
export LLM_MODEL=deepseek-chat
```

没设环境变量直接跑，会告诉你缺哪几个，不会静默失败。

## 跑

在仓库根目录（本仓的上一级，即含 `data/profile` 的 `quanttide-course`）运行：

```sh
python3 data/profile/agent-engineering/lesson1-hello-world-agent/example/hello_agent.py "data/profile/agent-engineering/README.md 里写的课程目标是什么？"
```

如果你当前就在 `data/profile` 里，路径改成相对它的写法：

```sh
python3 agent-engineering/lesson1-hello-world-agent/example/hello_agent.py "agent-engineering/README.md 里写的课程目标是什么？"
```

第一行 `[工具调用] read_file(...)` 表示它真的调了工具，第二段 `[回答]` 是最终答复。

## 验证

1. 换一个输入再跑一次：

   ```sh
   python3 data/profile/agent-engineering/lesson1-hello-world-agent/example/hello_agent.py "data/profile/README.md 里列了哪几门课程？"
   ```

2. 把回答对回原文——原文里能 grep 到的才算数：

   ```sh
   grep -n "协作摩擦" data/profile/agent-engineering/README.md
   grep -n "^| \[.*\](" data/profile/README.md
   ```

本机两次真实输出（DeepSeek `deepseek-chat`）：

```
$ python3 .../hello_agent.py "data/profile/agent-engineering/README.md 里写的课程目标是什么？"
[工具调用] read_file(data/profile/agent-engineering/README.md) → 392 字符
[回答]
根据 `data/profile/agent-engineering/README.md`，课程目标写的是：

> 「智能体工程实践课，期末锁目标为『能改进自己碰到的协作摩擦』。」

原文出自 `data/profile/agent-engineering/README.md` 第 3 行。

$ python3 .../hello_agent.py "data/profile/README.md 里列了哪几门课程？"
[工具调用] read_file(data/profile/README.md) → 2148 字符
[回答]
`data/profile/README.md` 的「课程清单」一节列出了四门课程：

| 课程 | 定位 | 现状 |
|---|---|---|
| production-internship/ | 生产实习 | 四周一个 Phase，课时未成课件 |
| advanced-microeconomics/ | 高级微观经济学 | 只有课程大纲，课时未成课件 |
| agent-engineering/ | 智能体工程 | 课程 README、协作摩擦题单素材与课时1（Hello World 智能体），其余课时未成课件 |
| devops-engineering/ | DevOps 工程 | 课时3（发布序列），其余课时已在课程云平台 |
```

## 打回线（对照用）

- 只有聊天、没有 `[工具调用]` 行：不算智能体，模型必须真的调工具。
- 回答里的句子在原文里 grep 不到：等于没读文件，打回。
- 只对示例输入成立、换个文件就答不对：修到换输入也稳定。
- 没设环境变量报错不提示缺什么、或路径写死只能跑一次：补进说明。
- 只给代码片段没给本说明：不算交付，缺启动说明打回。
