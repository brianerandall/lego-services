"""Import Part Categories.csv

Revision ID: f6834c7cba13
Revises: 45aa0f6ad652
Create Date: 2026-08-05 20:55:27.255956

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f6834c7cba13'
down_revision: Union[str, Sequence[str], None] = '45aa0f6ad652'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/part_categories.csv')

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
        'part_categories', 
        metadata, 
        sa.Column('id', sa.Integer),
        sa.Column('name', sa.String)
    )

    op.bulk_insert(target_table, rows)

def downgrade() -> None:
    op.execute("DELETE FROM part_categories")
