#!/usr/bin/env python3
"""Hello World 智能体：一句自然语言指令 → 调用 read_file 工具 → 用原文作答。

用法:
    python3 hello_agent.py "data/profile/agent-engineering/README.md 里写的课程目标是什么？"

环境变量（必须）:
    LLM_BASE_URL  OpenAI 兼容接口根地址（含版本路径），如 https://api.deepseek.com/v1
    LLM_API_KEY   接口密钥
    LLM_MODEL     模型名，如 deepseek-chat

只用 Python 标准库，不需要 pip install。
"""

import json
import os
import sys
import urllib.error
import urllib.request

MAX_STEPS = 6  # 最多几次「模型 → 工具」往返，防止死循环
MAX_READ_BYTES = 200_000
ROOT = os.path.realpath(os.getcwd())

SYSTEM_PROMPT = (
    "你是只能依据工具读到的内容作答的助手。"
    "回答用户问题前，先调用 read_file 读取相关文件；"
    "回答时直接引用文件里的原句，并写清出自哪个文件。"
    "工具读不到的内容，就直说没读到，不要凭记忆猜。"
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "读取本地文本文件（UTF-8），返回文件内容。",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "相对当前目录的文件路径，如 data/profile/README.md",
                    }
                },
                "required": ["path"],
            },
        },
    }
]


def read_file(path):
    """唯一工具：读当前目录以内的本地文本文件。"""
    target = os.path.realpath(os.path.join(ROOT, path))
    if os.path.commonpath([ROOT, target]) != ROOT:
        return f"错误：只能读当前目录（{ROOT}）以内的文件，收到：{path}"
    if not os.path.isfile(target):
        return f"错误：文件不存在：{path}"
    with open(target, "r", encoding="utf-8", errors="replace") as f:
        text = f.read(MAX_READ_BYTES)
    if os.path.getsize(target) > MAX_READ_BYTES:
        text += f"\n\n[已截断：只返回前 {MAX_READ_BYTES} 字节]"
    return text


def env_config():
    missing = [k for k in ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL") if not os.environ.get(k)]
    if missing:
        sys.exit(
            "缺少环境变量："
            + "、".join(missing)
            + "\n先设置（以 DeepSeek 为例）：\n"
            "  export LLM_BASE_URL=https://api.deepseek.com/v1\n"
            "  export LLM_API_KEY=sk-你的密钥\n"
            "  export LLM_MODEL=deepseek-chat"
        )
    return (
        os.environ["LLM_BASE_URL"].rstrip("/") + "/chat/completions",
        os.environ["LLM_API_KEY"],
        os.environ["LLM_MODEL"],
    )


def chat(messages, cfg):
    endpoint, api_key, model = cfg
    payload = {
        "model": model,
        "messages": messages,
        "tools": TOOLS,
        "tool_choice": "auto",
        "temperature": 0,
    }
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")[:500]
        sys.exit(f"模型接口报错 {e.code}：{detail}")
    except urllib.error.URLError as e:
        sys.exit(f"连不上模型接口（{endpoint}）：{e.reason}")


def run(question, cfg):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]
    for _ in range(MAX_STEPS):
        data = chat(messages, cfg)
        message = data["choices"][0]["message"]
        tool_calls = message.get("tool_calls") or []
        assistant = {"role": "assistant", "content": message.get("content") or ""}
        if tool_calls:
            assistant["tool_calls"] = tool_calls
        messages.append(assistant)
        if not tool_calls:
            return assistant["content"]
        for call in tool_calls:
            name = call["function"]["name"]
            try:
                args = json.loads(call["function"].get("arguments") or "{}")
            except json.JSONDecodeError:
                args = {}
            if name == "read_file":
                result = read_file(str(args.get("path", "")))
            else:
                result = f"错误：没有这个工具：{name}"
            print(f"[工具调用] {name}({args.get('path', '')}) → {len(result)} 字符", flush=True)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call["id"],
                    "content": result,
                }
            )
    sys.exit(f"连续 {MAX_STEPS} 步都在调用工具，没有给出回答")


def main():
    if len(sys.argv) >= 2 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    question = " ".join(sys.argv[1:])
    answer = run(question, env_config())
    print(f"[回答]\n{answer}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
