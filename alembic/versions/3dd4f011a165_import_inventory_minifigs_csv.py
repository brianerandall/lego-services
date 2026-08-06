"""Import Inventory Minifigs.csv

Revision ID: 3dd4f011a165
Revises: aa1bcff9a87f
Create Date: 2026-08-05 22:14:32.162491

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3dd4f011a165'
down_revision: Union[str, Sequence[str], None] = 'aa1bcff9a87f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/inventory_minifigs.csv')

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
        'inventory_minifigs', 
        metadata, 
        sa.Column('inventory_id', sa.Integer),
        sa.Column('fig_num', sa.String),
        sa.Column('quantity', sa.Integer)
    )

    op.bulk_insert(target_table, rows)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM inventory_minifigs")
