"""Import Colors.csv

Revision ID: 45aa0f6ad652
Revises: 769ab04a361d
Create Date: 2026-08-05 20:30:14.028691

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '45aa0f6ad652'
down_revision: Union[str, Sequence[str], None] = '769ab04a361d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/colors.csv')

    # Read and parse the file
    rows = []
    with open(themes_csv_path, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if row['is_trans'].lower() == 'true':
                    row['is_trans'] = 1
            else:
                    row['is_trans'] = 0
        
            rows.append(row)

    if not rows:
        return

    # Insert the data into the themes table
    metadata = sa.MetaData()
    target_table = sa.Table(
        'colors', 
        metadata, 
        sa.Column('id', sa.Integer),
        sa.Column('name', sa.String),
        sa.Column('rgb', sa.Integer),
        sa.Column('is_trans', sa.Boolean)
    )

    op.bulk_insert(target_table, rows)


def downgrade() -> None:
    op.execute("DELETE FROM colors")
