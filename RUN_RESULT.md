# 运行记录

## 本机环境

- 运行日期：2026-08-12
- 操作系统：macOS（darwin）
- Node 版本：不适用
- Python 版本：3.14.3
- 是否需要账号：否
- 是否需要 API Key：否

## 运行命令

在一次性的 `git archive` 副本中连续执行两次：

```bash
python3 main.py
python3 main.py
```

## 运行结果

- 首次运行创建实际表 `notes` 和 `demo.db`，插入并查询出 id 1 的示例笔记；
- 第二次运行复用同一数据库，保留第一行并新增 id 2，证明文件持久化与自增主键生效；
- 独立查询核对了 `title TEXT NOT NULL` 表结构、两行精确内容和 id 排序；
- `main.py` 通过 Python 语法编译检查；一次性数据库与副本随后已移除。

## 报错记录

无。旧记录中的表名 `demo_notes` 与源码不符，本次已纠正为 `notes`。

## 一句话总结

SQLite 把关系型表和数据保存在单一文件里，参数化 INSERT、显式 commit 与 SELECT 构成可重复验证的最小持久化闭环。
