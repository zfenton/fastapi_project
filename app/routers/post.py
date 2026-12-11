"""Post routes"""
# ========= Imports =================

# Global
from sqlalchemy import select, update, func
from typing import List, Annotated, Optional
from fastapi import Response, status, HTTPException, APIRouter, Depends

# Local
from app.database import SessionDep
from app.oauth2 import get_current_active_user
from app.models import Post, Vote
from app.schemas import (
    PostCreate,
    PostResponse,
    UserBase,
    UserResponse,
    PostOut
)

router = APIRouter()


# @router.get("/", response_model=List[PostResponse])
@router.get("/", response_model=List[PostOut])
def get_posts(db: SessionDep, get_current_user: Annotated[UserResponse, Depends(get_current_active_user)],
              limit: int = 10, skip: int = 0, search: Optional[str]=""): # query parameters: limit and skip
    # curr = conn.execute("""SELECT * FROM posts""").fetchall()          # %20 means 'space' in query!!
    # print(curr)
    # posts = db.query(models.Post).all()
    
    results = db.execute(
        select(Post, func.count(Vote.post_id).label("Votes"))
        .join(Vote, Vote.post_id == Post.id, isouter=True)
        .group_by(Post.id)
        .order_by(Post.id)
        .limit(limit)
        .offset(skip)
        .filter(Post.title.icontains(search))
    ).all()
    # print(results)
    
    return results

    # return db.execute(
    #     select(Post)
    #     .order_by(Post.id)
    #     .limit(limit)
    #     .offset(skip)
    #     .filter(Post.title.contains(search))
    # ).scalars().all()
    
    


@router.post("/", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create_posts(
    post: PostCreate,
    db: SessionDep,
    get_current_user: Annotated[UserResponse, Depends(get_current_active_user)]
):
    # print(get_current_user.id)
    # print(get_current_user.email)
    new_post = Post(owner_id=get_current_user.id, **post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get("/{id}", response_model=PostOut)
def get_post(id: int,
             db: SessionDep,
             get_current_user: Annotated[UserResponse,
                                         Depends(get_current_active_user)]
             ):

    post = db.execute(
        select(Post, func.count(Vote.post_id).label("Votes"))
        .join(Vote, Vote.post_id == Post.id, isouter=True)
        .where(Post.id == id)
        .group_by(Post.id)
    ).first()

    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"POST WITH id: {id} WAS NOT FOUND (dumb bitch)")
    return post
    # return db.scalars(
    #     select(models.Post)
    #     .where(models.Post.id == id)
    # ).first() # Do this when there is only a single entry you are looking for
    # return {"post_detail": post}


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: SessionDep, get_current_user: Annotated[UserResponse, Depends(get_current_active_user)]):
    post = db.get(Post, id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"POST WITH id: {id} WAS NOT FOUND (dumb bitch)")

    if post.owner_id != get_current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="YOU SHALL NOT PASS!!!!!"
        )
    db.delete(post)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/{id}", response_model=PostResponse)
def update_post(
    id: int,
    post: PostCreate,
    db: SessionDep,
    get_current_user: Annotated[UserResponse, Depends(get_current_active_user)]
):
    updated = db.scalars(
        update(Post)
        .where(Post.id == id)
        .values(**post.model_dump())
        .returning(Post)
    ).first()

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No post with id: {id}"
        )

    if updated.owner_id != get_current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="YOU SHALL NOT PASS!!!!!"
        )
    db.commit()
    db.refresh(updated)
    return updated
