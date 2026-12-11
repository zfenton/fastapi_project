"""Votes routes"""
# ========= Imports =================

# Global
from sqlalchemy import select, update
from typing import List, Annotated, Optional
from fastapi import Response, status, HTTPException, APIRouter, Depends

# Local
from app.database import SessionDep
from app.oauth2 import get_current_active_user
from app.models import Vote, Post
from app.schemas import VoteBase, UserResponse

router = APIRouter()


@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(
    vote: VoteBase,  
    db: SessionDep, 
    get_current_user: Annotated[UserResponse, Depends(get_current_active_user)]
    ):
    
    post_query = db.scalars(
        select(Post)
        .where(Post.id == vote.post_id)
    ).first()
    
    if not post_query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="How did you vote on a non-existant post??")

    vote_query = db.scalars(
        select(Vote)
        .where(Vote.post_id == vote.post_id, Vote.user_id == get_current_user.id)
    ).first()
    
    if (vote.direction == 1):
        if vote_query:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"User {get_current_user.id} has already voted on post: {vote.post_id}"
            )
        new_vote = Vote(post_id = vote.post_id, user_id=get_current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "Success!!"}
    else:
        if not vote_query:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vote do no Exist"
            )
        db.delete(vote_query)
        db.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)


