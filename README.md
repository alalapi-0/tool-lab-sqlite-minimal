# tool-lab-sqlite-minimal

用 Python 自带的 **`sqlite3`** 模块，在本地创建一个 **`demo.db`** 文件，写入并读取一张 **`notes`** 表。

## 数据库是什么（初学者版）

可以理解为：一个替你「持久化存储」结构化数据的程序。你不用自己把数据散落成上千个 txt，而是由数据库保证查询、写入、索引等能力。

## 表是什么

**表（table）**像 Excel 工作表：有列（字段）和行（记录）。本实验的 `notes` 表包含：

- `id`：自增主键
- `title`：标题
- `content`：内容

## SQLite 为什么适合学习

- **零安装服务**：不单独起数据库进程，数据就是一个文件。
- **适合小项目/工具/原型**：手机 App、桌面工具、脚本常内置 SQLite。

## 安装步骤

无需 `pip install`（使用标准库）。确保有 Python 3：

```bash
python3 --version
```

## 运行步骤

```bash
cd tool-lab-sqlite-minimal
python3 main.py
```

## 成功后应该看到什么

终端打印查询结果，例如包含 `第一条笔记`。项目目录下生成 `demo.db`（**不入库**：已被 `.gitignore` 忽略）。

## 常见失败原因

| 现象 | 可能原因 |
| --- | --- |
| `permission denied` | 目录无写权限；换一个你有权限的文件夹 |
| 反复运行插入越来越多行 | 这是正常的：脚本每次都会 insert 一行；想重来可删掉 `demo.db` |

## 下一步可以怎么扩展

- 给 `notes` 加 `created_at` 字段。
- 尝试 `UPDATE` / `DELETE`（记得 `commit()`）。

## 安全注意事项

- `demo.db` 可能包含你写入的私密内容；不要随意分享数据库文件。
- SQL 拼接用户输入要小心 SQL 注入；本示例使用参数化查询 `?`。

笔记：[`docs/NOTES.md`](./docs/NOTES.md)。
