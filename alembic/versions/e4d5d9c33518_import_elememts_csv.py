"""Import Elememts.csv

Revision ID: e4d5d9c33518
Revises: 8e2171f5fd8b
Create Date: 2026-08-05 21:28:30.049257

"""
from typing import Sequence, Union
import csv
import os

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e4d5d9c33518'
down_revision: Union[str, Sequence[str], None] = '8e2171f5fd8b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Find the data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    themes_csv_path = os.path.join(current_dir, '../../app/datafiles/elements.csv')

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
        'elements', 
        metadata, 
        sa.Column('element_id', sa.String),
        sa.Column('part_num', sa.String),
        sa.Column('color_id', sa.Integer)
    )

    op.bulk_insert(target_table, rows)

def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM elements")
