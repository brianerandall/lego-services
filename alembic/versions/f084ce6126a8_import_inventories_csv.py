"""Import Inventories.csv

Revision ID: f084ce6126a8
Revises: ce54a775b66d
Create Date: 2026-08-05 21:39:32.226573

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f084ce6126a8'
down_revision: Union[str, Sequence[str], None] = 'ce54a775b66d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/inventories.csv')

    # Read and parse the file
    rows = []
    with open(themes_csv_path, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            rows.append(row)

    if not rows:
        return

    # Insert the data into the themes table
    metadata = sa.MetaData()
    target_table = sa.Table(
        'inventories', 
        metadata, 
        sa.Column('id', sa.Integer),
        sa.Column('version', sa.Integer),
        sa.Column('set_num', sa.String)
    )

    op.bulk_insert(target_table, rows)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM inventories")
