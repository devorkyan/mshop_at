from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class User(BaseModel):
    id: int
    email: str
    full_name: str
    role: Literal["user", "admin"]
    created_at: datetime
