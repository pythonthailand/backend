from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class BlogPostBase(BaseModel):
    title: str
    content: str
    status: Optional[str] = "draft"


class BlogPostCreate(BlogPostBase):
    pass


class BlogPostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    status: Optional[str] = None


class BlogPostResponse(BlogPostBase):
    id: int
    author_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
