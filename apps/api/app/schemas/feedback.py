from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Fichier : apps/api/app/schemas/feedback.py

class FeedbackBase(BaseModel):
    is_relevant: bool

class FeedbackCreate(FeedbackBase):
    job_offer_id: int
    user_id: int

class FeedbackUpdate(BaseModel):
    is_relevant: Optional[bool] = None

class FeedbackInDBBase(FeedbackBase):
    id: int
    job_offer_id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Feedback(FeedbackInDBBase):
    pass

class FeedbackPublic(FeedbackBase):
    id: int
    created_at: datetime