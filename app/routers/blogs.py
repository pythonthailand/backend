from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.blog import BlogPost
from app.schemas.blog import BlogPostCreate, BlogPostUpdate, BlogPostResponse
from app.auth.jwt import get_current_member, get_optional_member

router = APIRouter(prefix="/blogs", tags=["Blog Posts"])


@router.get("/", response_model=List[BlogPostResponse])
def list_blogs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(BlogPost).offset(skip).limit(limit).all()


@router.get("/{blog_id}", response_model=BlogPostResponse)
def get_blog(blog_id: int, db: Session = Depends(get_db)):
    blog = db.query(BlogPost).filter(BlogPost.id == blog_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog


@router.post("/", response_model=BlogPostResponse, status_code=status.HTTP_201_CREATED)
def create_blog(data: BlogPostCreate, db: Session = Depends(get_db), member=Depends(get_current_member)):
    blog = BlogPost(**data.model_dump(), author_id=member.id)
    db.add(blog)
    db.commit()
    db.refresh(blog)
    return blog


@router.put("/{blog_id}", response_model=BlogPostResponse)
def update_blog(blog_id: int, data: BlogPostUpdate, db: Session = Depends(get_db), member=Depends(get_current_member)):
    blog = db.query(BlogPost).filter(BlogPost.id == blog_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    if blog.author_id != member.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    for key, val in data.model_dump(exclude_unset=True).items():
        setattr(blog, key, val)
    db.commit()
    db.refresh(blog)
    return blog


@router.delete("/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(blog_id: int, db: Session = Depends(get_db), member=Depends(get_current_member)):
    blog = db.query(BlogPost).filter(BlogPost.id == blog_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    if blog.author_id != member.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    db.delete(blog)
    db.commit()
