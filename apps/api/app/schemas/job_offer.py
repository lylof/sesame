from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Fichier : apps/api/app/schemas/job_offer.py

class JobOfferBase(BaseModel):
    url: str
    title: str
    description_excerpt: str
    discovered_at: datetime

class JobOfferCreate(JobOfferBase):
    watch_id: int

class JobOfferUpdate(BaseModel):
    url: Optional[str] = None
    title: Optional[str] = None
    description_excerpt: Optional[str] = None
    discovered_at: Optional[datetime] = None
    watch_id: Optional[int] = None

class JobOfferInDBBase(JobOfferBase):
    id: int
    watch_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class JobOffer(JobOfferInDBBase):
    pass

class JobOfferPublic(JobOfferBase):
    id: int
    created_at: datetime