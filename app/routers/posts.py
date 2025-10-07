from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app import models, schemas, database

router = APIRouter(
    prefix="/posts",
    tags=["posts"]
)

# Dependency
get_db = database.get_db

# ---------------- CREATE POST ----------------
@router.post("/", response_model=schemas.Post)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):

    user = db.query(models.User).first()
    if not user:
        raise HTTPException(status_code=400, detail="No users found. Please register a user first.")


    new_post = models.Post(
        title=post.title,
        content=post.content,
        owner_id=user.id      # 👈 use owner_id (must match model column name)
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post


# ---------------- GET ALL POSTS ----------------
@router.get("/", response_model=list[schemas.Post])
def get_all_posts(db: Session = Depends(get_db)):
    return db.query(models.Post).all()

# ---------------- GET POST BY ID ----------------
@router.get("/{post_id}", response_model=schemas.Post)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

# ---------------- UPDATE POST ----------------
@router.put("/{post_id}", response_model=schemas.Post)
def update_post(post_id: int, updated_post: schemas.PostCreate, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    post.title = updated_post.title
    post.content = updated_post.content
    db.commit()
    db.refresh(post)
    return post

# ---------------- DELETE POST ----------------
@router.delete("/{post_id}")
def delete_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    db.delete(post)
    db.commit()
    return {"detail": "Post deleted successfully"}
