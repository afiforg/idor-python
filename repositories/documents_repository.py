from typing import Optional

from db import get_conn
from models import Document


def get_document_by_id(document_id: int) -> Optional[Document]:
    conn = get_conn()
    row = conn.execute(
        "SELECT id, owner_id, title, content FROM documents WHERE id = ?",
        (document_id,),
    ).fetchone()
    if row is None:
        return None
    return Document(
        id=row[0],
        owner_id=row[1],
        title=row[2],
        content=row[3],
    )


def get_document_by_id_and_owner(
    document_id: int, owner_id: int
) -> Optional[Document]:
    conn = get_conn()
    row = conn.execute(
        "SELECT id, owner_id, title, content FROM documents WHERE id = ? AND owner_id = ?",
        (document_id, owner_id),
    ).fetchone()
    if row is None:
        return None
    return Document(
        id=row[0],
        owner_id=row[1],
        title=row[2],
        content=row[3],
    )

