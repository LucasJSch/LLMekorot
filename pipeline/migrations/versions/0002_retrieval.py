"""Versioned parent-child vector builds; canonical records are unchanged."""
from alembic import op

revision = '0002'
down_revision = '0001'
branch_labels = None
depends_on = None


def upgrade():
    op.execute('CREATE EXTENSION IF NOT EXISTS vector')
    op.execute('''CREATE TABLE retrieval_builds (
        id text PRIMARY KEY, snapshot text NOT NULL REFERENCES snapshots(name),
        model text NOT NULL, revision text NOT NULL, manifest jsonb NOT NULL,
        complete boolean NOT NULL DEFAULT false, active boolean NOT NULL DEFAULT false,
        created_at timestamptz NOT NULL DEFAULT now(), CHECK (NOT active OR complete))''')
    op.execute('CREATE UNIQUE INDEX one_retrieval_build ON retrieval_builds(snapshot,model) WHERE active')
    op.execute('''CREATE TABLE retrieval_annotations (
        build_id text NOT NULL REFERENCES retrieval_builds(id), unit_id text NOT NULL,
        payload jsonb NOT NULL, PRIMARY KEY(build_id,unit_id))''')
    op.execute('''CREATE TABLE retrieval_records (
        build_id text NOT NULL REFERENCES retrieval_builds(id), id text NOT NULL,
        unit_id text NOT NULL, kind text NOT NULL CHECK(kind IN ('passage','description')),
        payload jsonb NOT NULL, text_search text NOT NULL, embedding vector(1024),
        search_vector tsvector GENERATED ALWAYS AS (to_tsvector('simple'::regconfig,text_search)) STORED,
        PRIMARY KEY(build_id,id))''')
    op.execute('CREATE INDEX retrieval_lexical ON retrieval_records USING gin(search_vector)')
    op.execute('CREATE INDEX retrieval_parent ON retrieval_records(build_id,kind,unit_id)')


def downgrade():
    op.execute('DROP TABLE retrieval_records')
    op.execute('DROP TABLE retrieval_annotations')
    op.execute('DROP TABLE retrieval_builds')
