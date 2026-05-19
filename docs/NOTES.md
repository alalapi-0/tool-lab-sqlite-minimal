# 学习笔记（NOTES）

## `CREATE TABLE IF NOT EXISTS` 有什么好处

脚本多次运行时不会因为「表已存在」而直接报错；适合学习与本地工具脚本。

## 为什么 INSERT 后要 `commit()`

SQLite 在未自动提交的事务里，`INSERT` 可能尚未真正落盘。`commit()` 把改动固化到 `demo.db` 文件。

## 与「真实生产数据库」差别

MySQL/Postgres 往往是独立服务、多连接、权限更复杂；SQLite 更轻，但并发写入场景要更谨慎。
