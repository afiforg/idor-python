"""
Database connection and schema for IDOR demo.
Stores users and documents; each document has an owner_id.
"""

import sqlite3
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

DB_PATH = Path(__file__).resolve().parent / "data.db"
_conn: sqlite3.Connection | None = None


def init_schema(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        INSERT OR IGNORE INTO users (id, username, email) VALUES
        (1, 'alice', 'alice@example.com'),
        (2, 'bob', 'bob@example.com'),
        (3, 'carol', 'carol@example.com')
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            FOREIGN KEY (owner_id) REFERENCES users(id)
        )
        """
    )
    conn.execute(
        """
        INSERT OR IGNORE INTO documents (id, owner_id, title, content) VALUES
        (1, 1, 'Alice Secret', 'Alice private note: budget-2024'),
        (2, 2, 'Bob Secret', 'Bob private note: salary-info'),
        (3, 3, 'Carol Secret', 'Carol private note: health-data')
        """
    )
    conn.commit()


def get_conn() -> sqlite3.Connection:
    if _conn is None:
        raise RuntimeError("Database connection is not initialized")
    return _conn


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _conn
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    init_schema(conn)
    _conn = conn
    try:
        yield
    finally:
        conn.close()
