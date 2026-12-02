"""Explicit offline workflow commands; network downloads happen only in provision."""
import importlib.util
import json
import os
import subprocess
from pathlib import Path

import httpx

from .models import MODELS, TokenBudget, manifest, model_root, provision
from .preparation import CHUNKER_VERSION, chunk_unit, fingerprint, load_package, write_json
from .generation import DEFAULT_GENERATOR


def doctor():
    from .generation import ollama_url
    from . import core
    checks = {}
    try:
        gpu = subprocess.run(['nvidia-smi', '--query-gpu=name,memory.total,driver_version', '--format=csv'], capture_output=True, text=True, timeout=10)
        checks['gpu'] = {'ready': gpu.returncode == 0, 'details': gpu.stdout.strip() or gpu.stderr.strip()}
    except (OSError, subprocess.TimeoutExpired) as exc:
        checks['gpu'] = {'ready': False, 'details': str(exc)}
    try:
        import torch
        checks['torch'] = {'ready': torch.cuda.is_available(), 'version': torch.__version__, 'cuda': torch.version.cuda}
    except ImportError:
        checks['torch'] = {'ready': False, 'details': 'install the inference extra'}
    try:
        checks['models'] = {'ready': True, 'manifest': manifest()}
    except RuntimeError as exc:
        checks['models'] = {'ready': False, 'details': str(exc)}
    try:
        response = httpx.get(ollama_url() + '/api/tags', timeout=5)
        response.raise_for_status()
        checks['ollama'] = {'ready': True, 'models': response.json()['models']}
    except httpx.HTTPError as exc:
        checks['ollama'] = {'ready': False, 'details': str(exc)}
    try:
        with core.connect() as db:
            extension = db.execute("SELECT extversion FROM pg_extension WHERE extname='vector'").fetchone()
            migration = db.execute('SELECT version_num FROM alembic_version').fetchone()
            collation = db.execute('SELECT datcollversion AS stored,pg_database_collation_actual_version(oid) AS actual FROM pg_database WHERE datname=current_database()').fetchone()
            checks['database'] = {'ready': bool(extension and migration and migration['version_num'] == '0002'
                                               and collation and collation['stored'] == collation['actual']),
                                  'pgvector': extension, 'migration': migration, 'collation': collation}
    except Exception as exc:
        checks['database'] = {'ready': False, 'details': str(exc)}
    return {'ready': all(c['ready'] for c in checks.values()), 'checks': checks}


def prepare(package, output):
    budget = TokenBudget()
    source, units, checksum = load_package(package)
    result = {'snapshot': source['snapshot'], 'package_sha256': checksum,
              'chunker_version': CHUNKER_VERSION, 'budget': 480, 'overlap_budget': 96,
              'models': {a: {k: v for k, v in m.items() if k != 'path'} for a, m in budget.manifest.items()},
              'units': units, 'passages': [p for u in units for p in chunk_unit(source['snapshot'], u, budget.fits, lambda t: budget.fits(t, 96))]}
    write_json(output, result)
    return {'units': len(units), 'passages': len(result['passages']), 'hash': fingerprint(result)}


def register(commands):
    parser = commands.add_parser('retrieval', help='local parent-child indexing and comparison')
    actions = parser.add_subparsers(dest='retrieval_action', required=True)
    actions.add_parser('doctor')
    download = actions.add_parser('provision')
    download.add_argument('--generator', default=DEFAULT_GENERATOR)
    worker = actions.add_parser('worker')
    worker.add_argument('--device', choices=['cuda', 'cpu'], default='cuda')
    worker.add_argument('--port', type=int, default=8001)
    prep = actions.add_parser('prepare')
    prep.add_argument('--package', required=True)
    prep.add_argument('--output', required=True)
    describe = actions.add_parser('describe')
    describe.add_argument('--prepared', required=True)
    describe.add_argument('--output', required=True)
    describe.add_argument('--cache', default='.local/annotations')
    describe.add_argument('--generator', default=DEFAULT_GENERATOR)
    describe.add_argument('--pilot', action='store_true')
    describe.add_argument('--workers', type=int, choices=[1, 2], default=1)
    embed = actions.add_parser('embed')
    embed.add_argument('--prepared', required=True)
    embed.add_argument('--annotations', required=True)
    embed.add_argument('--model', choices=list(MODELS), required=True)
    embed.add_argument('--activate', action='store_true')
    activate = actions.add_parser('activate')
    activate.add_argument('build_id')
    search = actions.add_parser('search')
    search.add_argument('question')
    search.add_argument('--model', choices=list(MODELS), default='bge-m3')
    search.add_argument('--strategy', choices=['direct', 'hierarchy', 'combined'], default='combined')
    search.add_argument('--corpus')
    search.add_argument('--work')
    search.add_argument('--unit-type')
    search.add_argument('--limit', type=int, default=10)
    benchmark = actions.add_parser('benchmark')
    benchmark.add_argument('--dataset', required=True)
    benchmark.add_argument('--output', required=True)


def run(args):
    action = args.retrieval_action
    if action == 'doctor':
        return doctor()
    if action == 'provision':
        from .generation import ollama_url, Generator
        response = httpx.post(ollama_url() + '/api/pull', json={'model': args.generator, 'stream': False}, timeout=1800)
        response.raise_for_status()
        generator = Generator(args.generator)
        write_json(model_root() / 'generator.json', {'model': args.generator, 'digest': generator.digest})
        return {'embeddings': provision(), 'generator_digest': generator.digest}
    if action == 'worker':
        import uvicorn
        from .worker import create_worker
        uvicorn.run(create_worker(args.device), host='127.0.0.1', port=args.port)
        return {'stopped': True}
    if action == 'prepare':
        return prepare(args.package, args.output)
    if action == 'describe':
        from .generation import Generator, generate_package
        pinned = json.loads((model_root() / 'generator.json').read_text())
        if pinned['model'] != args.generator:
            raise ValueError('generator differs from provisioned model')
        return generate_package(json.loads(Path(args.prepared).read_text()), args.output, args.cache,
                                Generator(args.generator, pinned['digest']), args.pilot, args.workers)
    if action == 'embed':
        from .indexing import build, activate
        prepared = json.loads(Path(args.prepared).read_text())
        budget = TokenBudget()
        expected = {a: {k: v for k, v in m.items() if k != 'path'} for a, m in budget.manifest.items()}
        if prepared['models'] != expected:
            raise ValueError('tokenizer/model revisions differ from prepared corpus')
        result = build(prepared, json.loads(Path(args.annotations).read_text()), args.model, budget.fits)
        if args.activate:
            activate(result['build_id'])
        return result
    if action == 'activate':
        from .indexing import activate
        return activate(args.build_id)
    if action == 'search':
        from .retrieval import retrieve
        return retrieve(args.question, args.model, args.strategy, args.limit, args.corpus, args.work, args.unit_type)
    if action == 'benchmark':
        from .comparison import compare
        return compare(args.dataset, args.output)
    raise ValueError('unknown retrieval action')
