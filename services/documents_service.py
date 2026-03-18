from models import Document
from repositories.documents_repository import (
    get_document_by_id,
    get_document_by_id_and_owner,
)


def get_document_vulnerable(document_id: int) -> Document:
    """
    VULNERABLE: Returns any document by ID.
    No check that the requester owns it.
    """
    doc = get_document_by_id(document_id)
    if doc is None:
        raise LookupError("Document not found")
    return doc


def get_document_safe(document_id: int, user_id: int) -> Document:
    """
    Safe: Only returns document if user_id matches owner_id.
    """
    doc = get_document_by_id_and_owner(document_id, user_id)
    if doc is None:
        raise LookupError("Document not found or access denied")
    return doc

