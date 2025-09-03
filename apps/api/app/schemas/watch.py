from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Fichier : apps/api/app/schemas/watch.py

class WatchBase(BaseModel):
    name: str
    site_url: str
    keywords: str
    location: str

class WatchCreate(WatchBase):
    pass

class WatchUpdate(BaseModel):
    name: Optional[str] = None
    site_url: Optional[str] = None
    keywords: Optional[str] = None
    location: Optional[str] = None

class WatchInDBBase(WatchBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Watch(WatchInDBBase):
    pass

class WatchPublic(WatchBase):
    id: int
    created_at: datetime