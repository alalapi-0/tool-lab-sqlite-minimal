"""tool-lab-sqlite-minimal

SQLite 是「文件型数据库」：整个数据库存成一个文件（这里是 demo.db）。
本脚本演示：
1) 连接数据库
2) 建 notes 表（若不存在）
3) 插入一行
4) 查询并打印
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "demo.db"


def main() -> None:
    # connect 会在文件不存在时自动创建
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              title TEXT NOT NULL,
              content TEXT
            );
            """
        )

        conn.execute(
            "INSERT INTO notes (title, content) VALUES (?, ?);",
            ("第一条笔记", "SQLite 可以把数据存进一个本地文件里。"),
        )
        conn.commit()

        rows = conn.execute("SELECT id, title, content FROM notes ORDER BY id;").fetchall()
        print("[成功] demo.db 路径：", DB_PATH)
        print("[成功] 查询结果（id, title, content）：")
        for row in rows:
            print("  ", row)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
