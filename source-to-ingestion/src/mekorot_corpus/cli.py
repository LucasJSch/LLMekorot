from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Callable

from .constants import CATALOG_URL, corpus_root
from .boundaries import align_boundary_map, extract_menachmiyot, finalize_boundary_map
from .discovery import discover, selection_template
from .downloader import download
from .exporter import export
from .preparer import prepare
from .util import read_json
from .validator import validate


def _print(value: Any) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True))


def _root(args: argparse.Namespace) -> Path:
    return corpus_root(args.root)


def cmd_discover(args: argparse.Namespace) -> int:
    output = Path(args.output)
    inventory = discover(
        catalog=args.catalog,
        output=output,
        catalog_cache=Path(args.catalog_cache) if args.catalog_cache else None,
    )
    if args.selection_template:
        selection_template(inventory, Path(args.selection_template))
    counts: dict[str, int] = {}
    for work in inventory["works"]:
        counts[work["corpus"]] = counts.get(work["corpus"], 0) + 1
    _print({"inventory": str(output), "selection_template": args.selection_template, "work_counts": counts})
    return 0


def cmd_download(args: argparse.Namespace) -> int:
    report = download(
        manifest_path=Path(args.manifest).resolve(), root=_root(args), snapshot=args.snapshot,
        attempts=args.attempts, timeout=args.timeout,
    )
    _print(report)
    return 0 if report["complete"] else 2


def cmd_prepare(args: argparse.Namespace) -> int:
    report = prepare(root=_root(args), snapshot=args.snapshot)
    _print(report)
    return 0 if report["complete"] else 2


def cmd_validate(args: argparse.Namespace) -> int:
    report = validate(root=_root(args), snapshot=args.snapshot)
    _print(report)
    return 0 if report["valid"] else 2


def cmd_export(args: argparse.Namespace) -> int:
    package = export(root=_root(args), snapshot=args.snapshot)
    _print(package)
    return 0 if package["complete"] else 2


def cmd_extract_boundaries(args: argparse.Namespace) -> int:
    result = extract_menachmiyot(
        pdf=Path(args.pdf), output=Path(args.output), work=args.work,
        source_title=args.source_title, source_url=args.source_url, license_name=args.license,
    )
    _print({"output": args.output, "boundary_count": len(result["boundaries"]), "status": "draft"})
    return 0


def cmd_align_boundaries(args: argparse.Namespace) -> int:
    result = align_boundary_map(
        boundary_path=Path(args.boundary_map), text_path=Path(args.text),
        output=Path(args.output), report_path=Path(args.report),
        minimum_score=args.minimum_score, minimum_margin=args.minimum_margin,
        ground_truth=args.ground_truth,
    )
    _print({key: result[key] for key in ("work", "total", "aligned", "needs_review")})
    return 0 if result["needs_review"] == 0 else 2


def cmd_finalize_boundaries(args: argparse.Namespace) -> int:
    result = finalize_boundary_map(
        boundary_path=Path(args.boundary_map), text_path=Path(args.text),
        decisions_path=Path(args.decisions), output=Path(args.output),
        report_path=Path(args.report),
    )
    _print({key: result[key] for key in ("work", "input_count", "reviewed", "unresolved")})
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="corpus", description="Prepare explicit Sefaria editions for Mekorot ingestion")
    subparsers = parser.add_subparsers(dest="command", required=True)

    discover_parser = subparsers.add_parser("discover", help="inventory v0.1 Hebrew base-text editions")
    discover_parser.add_argument("--catalog", default=CATALOG_URL, help="Sefaria books.json URL or local path")
    discover_parser.add_argument("--output", default="data/corpus/manifests/inventory.json")
    discover_parser.add_argument("--catalog-cache", default="data/corpus/manifests/books.json")
    discover_parser.add_argument("--selection-template", default="data/corpus/manifests/selection.json")
    discover_parser.set_defaults(func=cmd_discover)

    boundary_parser = subparsers.add_parser("extract-boundaries", help="extract a reviewable sugya boundary draft from a Menachmiyot PDF")
    boundary_parser.add_argument("--pdf", required=True)
    boundary_parser.add_argument("--work", required=True)
    boundary_parser.add_argument("--source-title", required=True)
    boundary_parser.add_argument("--source-url", required=True)
    boundary_parser.add_argument("--license", default="unknown")
    boundary_parser.add_argument("--output", required=True)
    boundary_parser.set_defaults(func=cmd_extract_boundaries)

    align_parser = subparsers.add_parser("align-boundaries", help="align a draft boundary map to an exact Sefaria base text")
    align_parser.add_argument("--boundary-map", required=True)
    align_parser.add_argument("--text", required=True, help="downloaded Sefaria edition JSON")
    align_parser.add_argument("--output", required=True)
    align_parser.add_argument("--report", required=True)
    align_parser.add_argument("--minimum-score", type=float, default=0.68)
    align_parser.add_argument("--minimum-margin", type=float, default=0.02)
    align_parser.add_argument(
        "--ground-truth", action="store_true",
        help="preserve every editorial division and report candidates for collisions or uncertain starts",
    )
    align_parser.set_defaults(func=cmd_align_boundaries)

    finalize_parser = subparsers.add_parser(
        "finalize-boundaries",
        help="apply an explicit review decision for every boundary and emit a reviewed map",
    )
    finalize_parser.add_argument("--boundary-map", required=True)
    finalize_parser.add_argument("--text", required=True, help="downloaded Sefaria edition JSON")
    finalize_parser.add_argument("--decisions", required=True, help="one reviewed source position per boundary")
    finalize_parser.add_argument("--output", required=True)
    finalize_parser.add_argument("--report", required=True)
    finalize_parser.set_defaults(func=cmd_finalize_boundaries)

    for name, function in (("download", cmd_download), ("prepare", cmd_prepare), ("validate", cmd_validate), ("export", cmd_export)):
        child = subparsers.add_parser(name)
        child.add_argument("--root", default="data/corpus", help="corpus data root")
        child.add_argument("--snapshot", required=True, help="immutable snapshot identifier, e.g. 2026-09-14")
        child.set_defaults(func=function)
        if name == "download":
            child.add_argument("--manifest", required=True, help="reviewed selection manifest")
            child.add_argument("--attempts", type=int, default=3)
            child.add_argument("--timeout", type=float, default=60.0)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except (FileNotFoundError, FileExistsError, ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

