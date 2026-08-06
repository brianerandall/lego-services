"""Import Inventory Sets.csv

Revision ID: aa1bcff9a87f
Revises: f2d4f6367cef
Create Date: 2026-08-05 22:10:42.294743

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'aa1bcff9a87f'
down_revision: Union[str, Sequence[str], None] = 'f2d4f6367cef'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/inventory_sets.csv')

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
        'inventory_sets', 
        metadata, 
        sa.Column('inventory_id', sa.Integer),
        sa.Column('set_num', sa.String),
        sa.Column('quantity', sa.Integer)
    )

    op.bulk_insert(target_table, rows)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM inventory_sets")
