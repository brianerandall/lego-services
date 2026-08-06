"""Import Themes.csv

Revision ID: 769ab04a361d
Revises: 62d59585745b
Create Date: 2026-08-05 19:57:55.628904

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '769ab04a361d'
down_revision: Union[str, Sequence[str], None] = '62d59585745b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/themes.csv')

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
        'themes', 
        metadata, 
        sa.Column('id', sa.Integer),
        sa.Column('name', sa.String),
        sa.Column('parent_id', sa.Integer)
    )

    op.bulk_insert(target_table, rows)

def downgrade() -> None:
    op.execute("DELETE FROM themes")
