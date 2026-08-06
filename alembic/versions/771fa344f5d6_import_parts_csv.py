"""Import Parts.csv

Revision ID: 771fa344f5d6
Revises: f6834c7cba13
Create Date: 2026-08-05 21:09:52.568795

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '771fa344f5d6'
down_revision: Union[str, Sequence[str], None] = 'f6834c7cba13'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/parts.csv')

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
        'parts', 
        metadata, 
        sa.Column('part_num', sa.String),
        sa.Column('name', sa.String),
        sa.Column('part_cat_id', sa.Integer)
    )

    op.bulk_insert(target_table, rows)

def downgrade() -> None:
    op.execute("DELETE FROM parts")
