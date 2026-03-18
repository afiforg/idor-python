from fastapi import APIRouter, Header, HTTPException

from services.documents_service import (
    get_document_safe as service_get_document_safe,
    get_document_vulnerable as service_get_document_vulnerable,
)

router = APIRouter(prefix="/documents", tags=["documents"])


@router.get("/{document_id}")
def get_document(document_id: int) -> dict:
    """
    VULNERABLE: Returns any document by ID.
    No check that the requester owns it.
    """
    try:
        doc = service_get_document_vulnerable(document_id)
    except LookupError as exc:  # document not found
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return doc.model_dump()


@router.get("/{document_id}/safe")
def get_document_safe(
    document_id: int,
    x_user_id: int | None = Header(None, alias="X-User-Id"),
) -> dict:
    """
    Safe: Returns document only if X-User-Id matches document owner_id.
    """
    if x_user_id is None:
        raise HTTPException(status_code=401, detail="X-User-Id header required")
    try:
        doc = service_get_document_safe(document_id, x_user_id)
    except LookupError as exc:
        raise HTTPException(
            status_code=404, detail="Document not found or access denied"
        ) from exc
    return doc.model_dump()

