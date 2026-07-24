# 01｜先认识 Python 项目

## 模块与包

一个 `.py` 文件就是模块；包含 `__init__.py` 的目录可以作为包导入。比如：

```python
from app.core.config import get_settings
```

表示从 `app/core/config.py` 导入 `get_settings`。

## 函数与类型标注

```python
def add(a: int, b: int) -> int:
    return a + b
```

类型标注帮助编辑器、读者和检查工具理解代码，但 Python 运行时通常不会自动强制检查。

## 为什么要虚拟环境

不同项目可能需要不同版本的库。`.venv` 把当前项目的依赖隔离起来，避免项目之间互相影响。

## 配置为什么不写死

密钥、模型名和环境不同，不应该散落在代码中。本项目用 `.env` 管理本地配置，并通过 `Settings` 集中读取。`.env` 已被 `.gitignore` 排除，切勿上传真实密钥。

## 下一步

先运行服务，然后打开 `/docs`。找到健康检查接口并点击 “Try it out”，这是理解 Web API 最直观的第一步。
