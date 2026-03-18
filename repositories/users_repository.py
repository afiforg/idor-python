from typing import List

from db import get_conn
from models import User


def list_users() -> List[User]:
    conn = get_conn()
    rows = conn.execute("SELECT id, username, email FROM users").fetchall()
    return [User(id=row[0], username=row[1], email=row[2]) for row in rows]

