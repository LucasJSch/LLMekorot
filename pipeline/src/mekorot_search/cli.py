import argparse
import json

from . import core


def main():
    parser = argparse.ArgumentParser(prog='mekorot')
    commands = parser.add_subparsers(dest='command', required=True)
    evaluation = commands.add_parser('evaluate')
    evaluation.add_argument('--dataset', required=True)
    evaluation.add_argument('--output', required=True)
    imp = commands.add_parser('import')
    imp.add_argument('--package', required=True)
    find = commands.add_parser('search')
    find.add_argument('query')
    find.add_argument('--mode', choices=['all_terms', 'phrase'], default='all_terms')
    find.add_argument('--limit', type=int, default=10)
    find.add_argument('--corpus')
    find.add_argument('--work')
    find.add_argument('--unit-type')
    find.add_argument('--json', action='store_true')
    unit = commands.add_parser('unit')
    unit.add_argument('id')
    unit.add_argument('--snapshot')
    unit.add_argument('--json', action='store_true')
    serve = commands.add_parser('serve')
    serve.add_argument('--host', default='127.0.0.1')
    serve.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    if args.command == 'evaluate':
        from .evaluation import evaluate
        print(json.dumps(evaluate(args.dataset, args.output), indent=2))
        return
    if args.command == 'serve':
        import uvicorn
        uvicorn.run('mekorot_search.api:app', host=args.host, port=args.port)
        return
    if args.command == 'import':
        result = core.import_package(args.package)
    elif args.command == 'search':
        result = core.search(args.query, args.mode, args.limit, corpus=args.corpus,
                             work=args.work, unit_type=args.unit_type)
    else:
        result = core.get_unit(args.id, args.snapshot)
    if getattr(args, 'json', False) or args.command == 'import':
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.command == 'search':
        for hit in result['results']:
            print(f"{hit['ref']} [{hit['score']:.3f}] {hit['matches'][0]['text'][:180]}")
    elif result:
        print(f"{result['ref']}\n" + '\n'.join(s['text'] for s in result['segments']))
    else:
        parser.error('unit not found')


if __name__ == '__main__':
    main()
