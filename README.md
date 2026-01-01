# json-server-py

Turn a local JSON file into a mock REST API in seconds for frontend integration before the backend is ready.

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
![Build](https://img.shields.io/badge/build-passing-brightgreen)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/json-server-py&type=Date)](https://star-history.com/#PerryLink/json-server-py&Date)

**This project is an alternative to `json-server`, but specifically optimized for `Python-first local mock API workflows` using `FastAPI + JSON file storage + dynamic route generation`.**

## Features

- ⚡ Start a mock REST API directly from a local `db.json`
- 🧩 Dynamically generate routes from top-level JSON keys
- 🔁 Support `GET`, `POST`, `PUT`, `PATCH`, and `DELETE`
- 🔎 Support simple filtering, sorting, and pagination for collection endpoints
- 💾 Persist writes back to the source JSON file
- 🛡️ Validate JSON structure and `id` rules on startup
- 🎨 Show friendly CLI messages with `rich`
- 🐍 Built for Python developers with FastAPI, Typer, and Pydantic

## Quick Start

```bash
pip install -e .[dev]
python -m json_server_py --db ./examples/db.json
```

Or after installation:

```bash
json-server-py --db ./examples/db.json
```

## FAQ

### Q: What is json-server-py used for?
A: It is used to quickly mock a REST API from a local JSON file, especially when frontend development is blocked by an unfinished backend.

### Q: How is json-server-py different from json-server?
A: `json-server-py` is a Python-native alternative focused on developers who prefer FastAPI, Typer, and a lightweight local workflow instead of a Node.js-based toolchain.

### Q: Can I create, update, and delete records?
A: Yes. The project supports `POST`, `PUT`, `PATCH`, and `DELETE`, and all successful write operations are persisted back to the original JSON file.

### Q: Does it support filtering or pagination?
A: Yes. Collection endpoints support simple query-based filtering, sorting, and pagination, such as `_sort`, `_order`, `_limit`, and `_page`.

### Q: What JSON structure is required?
A: The top-level JSON must be an object, each top-level key must map to an array, each item must be an object, and each record must contain a unique `id`.

## Related Projects

- [More open source projects by PerryLink](https://github.com/PerryLink)

## License

This project is licensed under the Apache License 2.0.

---

# json-server-py

在后端尚未完成时，用一个本地 JSON 文件在几秒内启动可联调的 Mock REST API。

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
![Build](https://img.shields.io/badge/build-passing-brightgreen)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/json-server-py&type=Date)](https://star-history.com/#PerryLink/json-server-py&Date)

**本项目可以视为 `json-server` 的 Python 替代方案，但它专门针对 `Python 开发者的本地 Mock API 场景` 做了优化，核心实现基于 `FastAPI + JSON 文件存储 + 动态路由生成`。**

## 核心特性

- ⚡ 直接从本地 `db.json` 启动 Mock REST API
- 🧩 根据 JSON 顶层 key 自动生成资源路由
- 🔁 支持 `GET`、`POST`、`PUT`、`PATCH`、`DELETE`
- 🔎 支持集合接口的简单过滤、排序与分页
- 💾 所有写操作都会回写到原始 JSON 文件
- 🛡️ 启动时校验 JSON 结构与 `id` 规则
- 🎨 使用 `rich` 输出更友好的 CLI 提示
- 🐍 面向 Python 技术栈，基于 FastAPI、Typer、Pydantic 构建

## 极速开始

```bash
pip install -e .[dev]
python -m json_server_py --db ./examples/db.json
```

或者安装后直接运行：

```bash
json-server-py --db ./examples/db.json
```

## 常见问题解答（FAQ）

### Q: 这个项目主要解决什么问题？
A: 它主要解决前端联调时后端接口尚未完成的问题。你只需要准备一个本地 JSON 文件，就能快速获得可增删改查的 Mock API。

### Q: 它和 json-server 有什么区别？
A: `json-server-py` 是一个 Python 原生方案，更适合偏好 FastAPI、Typer 和本地轻量工作流的开发者，而不是依赖 Node.js 工具链。

### Q: 它支持增删改查吗？
A: 支持。项目已经支持 `POST`、`PUT`、`PATCH`、`DELETE`，并且成功写入后会立即回写到原始 JSON 文件。

### Q: 支持过滤、排序和分页吗？
A: 支持。集合接口支持基于 query 参数的简单过滤、排序和分页，例如 `_sort`、`_order`、`_limit`、`_page`。

### Q: JSON 文件需要满足什么格式？
A: JSON 顶层必须是 object；每个顶层 key 对应一个数组；数组元素必须是 object；每条记录必须拥有唯一 `id`。

## 生态矩阵 / Related Projects

- [PerryLink 的更多开源项目](https://github.com/PerryLink)

## 许可证

本项目基于 Apache License 2.0 开源。
