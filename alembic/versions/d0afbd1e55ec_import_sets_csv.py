"""Import Sets.csv

Revision ID: d0afbd1e55ec
Revises: e4d5d9c33518
Create Date: 2026-08-05 21:32:21.139121

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd0afbd1e55ec'
down_revision: Union[str, Sequence[str], None] = 'e4d5d9c33518'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/sets.csv')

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
        'sets', 
        metadata, 
        sa.Column('set_num', sa.String),
        sa.Column('name', sa.String),
        sa.Column('year', sa.Integer),
        sa.Column('theme_id', sa.Integer),
        sa.Column('num_parts', sa.Integer)
    )

    op.bulk_insert(target_table, rows)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM sets")
