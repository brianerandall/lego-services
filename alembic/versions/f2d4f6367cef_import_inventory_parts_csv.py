"""Import Inventory Parts.csv

Revision ID: f2d4f6367cef
Revises: f084ce6126a8
Create Date: 2026-08-05 21:43:42.639789

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f2d4f6367cef'
down_revision: Union[str, Sequence[str], None] = 'f084ce6126a8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/inventory_parts.csv')

    # Read and parse the file
    rows = []
    with open(themes_csv_path, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if row['is_spare'].lower() == 'true' or row['is_spare'] == '1':
                row['is_spare'] = 1
            else:
                row['is_spare'] = 0

            rows.append(row)

    if not rows:
        return

    # Insert the data into the themes table
    metadata = sa.MetaData()
    target_table = sa.Table(
        'inventory_parts', 
        metadata, 
        sa.Column('inventory_id', sa.Integer),
        sa.Column('part_num', sa.String),
        sa.Column('color_id', sa.Integer),
        sa.Column('quantity', sa.Integer),
        sa.Column('is_spare', sa.Boolean)
    )

    op.bulk_insert(target_table, rows)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM inventory_parts")
