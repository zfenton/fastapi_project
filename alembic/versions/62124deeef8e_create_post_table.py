"""create post table

Revision ID: 62124deeef8e
Revises: 
Create Date: 2026-12-10 09:12:25.662464

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '62124deeef8e'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'posts',
        sa.Column('id', sa.Integer(), primary_key=True, autoincrement=True, nullable=False),
        sa.Column('title', sa.String(), nullable=False),
        # sa.Column('content', sa.String(), nullable=False),
        # sa.Column('published', sa.Boolean(), nullable=False, server_default=sa.text("true")),
        # sa.Column('created_at', sa.DateTime(), sa.TIMESTAMP(timezone=True), nullable=False, server_default=sa.text("now()")),
        # sa.Column('ower_id', sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table(
        'posts'
    )
    pass
