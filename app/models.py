"""PostGreSQL table models"""

from sqlalchemy import text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP
from datetime import datetime

from app.database import Base


class Post(Base):
    """Posts table"""
    __tablename__ = "posts"

    # Primary Key
    id: Mapped[int] = mapped_column(
        primary_key=True, nullable=False, autoincrement=True)
    
    title: Mapped[str] = mapped_column(nullable=False)
    content: Mapped[str] = mapped_column(nullable=False)
    published: Mapped[bool] = mapped_column(
        nullable=False, server_default=text("true"))
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), nullable=False, server_default=text("now()"))

    # Foreign Key(s)
    owner_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), nullable=False)

    # Relationship(s)
    owner: Mapped["User"] = relationship(back_populates="posts")

    # id = Column(Integer, primary_key=True, nullable=False, autoincrement=True)
    # title = Column(String, nullable=False)
    # content = Column(String, nullable=False)
    # published = Column(Boolean, default=True, nullable=True)


class User(Base):
    """User table"""
    __tablename__ = "users"

    # Primary Key
    id: Mapped[int] = mapped_column(
        primary_key=True, nullable=False, autoincrement=True)

    email: Mapped[str] = mapped_column(nullable=False, unique=True)
    password: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), nullable=False, server_default=text("now()"))
    disabled: Mapped[bool] = mapped_column(
        nullable=False, server_default=text("false"))
    phone_number: Mapped[str] = mapped_column(nullable=True)

    # Relationship(s)
    posts: Mapped[list["Post"]] = relationship(
        back_populates="owner", cascade="all, delete-orphan", passive_deletes=True)


class Vote(Base):
    """Vote table for keeping track of votes by user"""

    __tablename__ = "votes"

    user_id: Mapped[int] = mapped_column(ForeignKey(
        "users.id", ondelete="CASCADE"), nullable=False, primary_key=True)
    post_id: Mapped[int] = mapped_column(ForeignKey(
        "posts.id", ondelete="CASCADE"), nullable=False, primary_key=True)

