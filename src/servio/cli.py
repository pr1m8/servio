"""Servio CLI."""
from __future__ import annotations

import argparse
import uvicorn

from servio.settings.models import ServioSettings


def main() -> None:
    """Run the Servio CLI."""
    parser = argparse.ArgumentParser(prog="servio")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run")
    run_parser.add_argument("app")
    run_parser.add_argument("--host", default=None)
    run_parser.add_argument("--port", type=int, default=None)
    run_parser.add_argument("--reload", action="store_true")

    subparsers.add_parser("urls")
    subparsers.add_parser("show-settings")

    args = parser.parse_args()

    if args.command == "run":
        settings = ServioSettings()
        uvicorn.run(
            args.app,
            host=args.host or settings.host,
            port=args.port or settings.port,
            reload=args.reload,
        )
        return

    if args.command == "urls":
        print("App: http://localhost:8000")
        print("Metrics: http://localhost:8000/metrics")
        print("Grafana: http://localhost:3000")
        print("Jaeger: http://localhost:16686")
        print("MinIO: http://localhost:9001")
        return

    if args.command == "show-settings":
        settings = ServioSettings()
        print(settings.model_dump_json(indent=2))
        return
