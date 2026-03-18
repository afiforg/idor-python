from typing import List

from models import User
from repositories.users_repository import list_users as repo_list_users


def list_users() -> List[User]:
    return repo_list_users()

