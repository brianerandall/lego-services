"""Import Part Relationships.csv

Revision ID: 8e2171f5fd8b
Revises: 771fa344f5d6
Create Date: 2026-08-05 21:19:45.307740

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8e2171f5fd8b'
down_revision: Union[str, Sequence[str], None] = '771fa344f5d6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/part_relationships.csv')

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
        'part_relationships', 
        metadata, 
        sa.Column('rel_type', sa.String),
        sa.Column('parent_part_num', sa.String),
        sa.Column('child_part_num', sa.String)
    )

    op.bulk_insert(target_table, rows)

def downgrade() -> None:
    op.execute("DELETE FROM part_relationships")