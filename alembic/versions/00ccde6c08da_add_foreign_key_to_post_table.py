"""add foreign-key to post table

Revision ID: 00ccde6c08da
Revises: f2a34a4820c3
Create Date: 2026-12-10 11:19:26.313915

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '00ccde6c08da'
down_revision: Union[str, Sequence[str], None] = 'f2a34a4820c3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        'posts',
        sa.Column('owner_id', sa.Integer(), nullable=False))
    op.create_foreign_key('fk_post_user', source_table='posts', referent_table='users',
                            local_cols=['owner_id'], remote_cols=['id'], ondelete="CASCADE")
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('fk_post_user', table_name='posts')
    op.drop_column('posts', 'owner_id')
    pass
