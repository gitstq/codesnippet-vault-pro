"""Command-line interface for CodeSnippet Vault Pro."""

import argparse
import sys
from pathlib import Path

import uvicorn

from codesnippet_vault_pro.core.config import get_settings


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="codesnippet-vault",
        description="CodeSnippet Vault Pro - AI-powered code snippet manager",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Server command
    server_parser = subparsers.add_parser("server", help="Run the API server")
    server_parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Host to bind to (default: 0.0.0.0)",
    )
    server_parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port to bind to (default: 8000)",
    )
    server_parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable auto-reload for development",
    )
    server_parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help="Number of worker processes (default: 1)",
    )

    # Init command
    init_parser = subparsers.add_parser("init", help="Initialize the application")
    init_parser.add_argument(
        "--database-url",
        help="Database URL",
    )

    # Version command
    subparsers.add_parser("version", help="Show version information")

    args = parser.parse_args()

    if args.command == "server":
        run_server(args)
    elif args.command == "init":
        init_app(args)
    elif args.command == "version":
        show_version()
    else:
        parser.print_help()
        sys.exit(1)


def run_server(args):
    """Run the API server."""
    settings = get_settings()

    uvicorn.run(
        "codesnippet_vault_pro.api.main:app",
        host=args.host,
        port=args.port,
        reload=args.reload,
        workers=args.workers if not args.reload else 1,
        log_level="info",
    )


def init_app(args):
    """Initialize the application."""
    from codesnippet_vault_pro.db.base import Base, engine

    print("Initializing CodeSnippet Vault Pro...")

    # Create database tables
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created")

    print("\nInitialization complete!")
    print(f"Run 'codesnippet-vault server' to start the server")


def show_version():
    """Show version information."""
    from codesnippet_vault_pro import __version__

    print(f"CodeSnippet Vault Pro v{__version__}")


if __name__ == "__main__":
    main()
