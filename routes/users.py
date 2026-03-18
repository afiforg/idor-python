from fastapi import APIRouter

from services.users_service import list_users as service_list_users

router = APIRouter(prefix="/users", tags=["users"])


@router.get("")
def list_users() -> dict:
    users = service_list_users()
    return {"users": [u.model_dump() for u in users]}

