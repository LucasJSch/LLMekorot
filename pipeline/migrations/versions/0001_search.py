"""Initial lexical index.

Revision ID: 0001
Revises:
"""
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.execute("CREATE TABLE snapshots (name text PRIMARY KEY, manifest jsonb NOT NULL, manifest_sha256 text NOT NULL, normalization_version integer NOT NULL, active boolean NOT NULL DEFAULT false)")
    op.execute("CREATE UNIQUE INDEX one_active_snapshot ON snapshots (active) WHERE active")
    op.execute("CREATE TABLE units (snapshot text NOT NULL REFERENCES snapshots(name), id text NOT NULL, corpus text NOT NULL, work text NOT NULL, edition text NOT NULL, unit_type text NOT NULL, ref text NOT NULL, source_ref text NOT NULL, ordinal integer NOT NULL, content_sha256 text NOT NULL, payload jsonb NOT NULL, PRIMARY KEY(snapshot,id))")
    op.execute("CREATE TABLE segments (snapshot text NOT NULL, unit_id text NOT NULL, ordinal integer NOT NULL, ref text NOT NULL, text_original text NOT NULL, text_search text NOT NULL, search_vector tsvector GENERATED ALWAYS AS (to_tsvector('simple'::regconfig, text_search)) STORED, PRIMARY KEY(snapshot,unit_id,ordinal), FOREIGN KEY(snapshot,unit_id) REFERENCES units(snapshot,id))")
    op.execute("CREATE INDEX segments_lexical ON segments USING gin(search_vector)")
    op.execute("CREATE INDEX units_filters ON units(snapshot,corpus,work,unit_type)")


def downgrade():
    op.execute("DROP TABLE segments")
    op.execute("DROP TABLE units")
    op.execute("DROP TABLE snapshots")
