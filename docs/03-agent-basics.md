# 03｜Agent 是怎样工作的

普通聊天通常是“输入一次，模型回答一次”。Agent 增加了一个循环：

1. 阅读任务和可用工具
2. 判断是否需要工具
3. 生成结构化工具调用
4. Python 执行工具
5. 把工具结果交还给模型
6. 模型整理最终答案

本项目使用 tool-calling agent。入口是 `app/services/agent.py`，工具注册表是 `app/tools/registry.py`。

## Agent 不等于完全自治

生产环境必须限制 Agent 可以调用的工具、参数、次数和权限。不要把任意系统命令、数据库写权限或密钥直接暴露给 Agent。

## 从哪里开始改

建议第一个练习是新增 `word_count` 工具：

1. 在 `app/tools/builtin.py` 写一个带 `@tool` 的函数
2. 在 `get_tools()` 注册
3. 调用 `/api/v1/tools` 检查是否出现
4. 配置模型后，请 Agent 统计一段文字

第二个练习可以把内存会话替换成 SQLite 或 Redis。
