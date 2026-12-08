import argparse
import ast
import sys
from importlib.metadata import version
from pathlib import Path

from bigometer.static.analyzer import analyze_functions


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="bigometer",
        description="Estimate Big O complexity of Python code - and learn why",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {version('big-o-meter')}",
    )
    
    subparsers = parser.add_subparsers(dest="command", required=True)

    analyze_parser = subparsers.add_parser(
        "analyze",
        help="analyze a Python file without running it",
    )
    analyze_parser.add_argument("path", help="path to a .py file")

    args = parser.parse_args()

    if args.command == "analyze":
        path = Path(args.path)
        if not path.is_file():
            print(f"error: file not found: {path}", file=sys.stderr)
            sys.exit(1)

        source = path.read_text(encoding="utf-8")
        try:
            tree = ast.parse(source, filename=str(path))
        except SyntaxError as error:
            print(f"error: {path}:{error.lineno}: {error.msg}", file=sys.stderr)
            sys.exit(1)
        for name, complexity in analyze_functions(tree):
            print(f"def {name}  ->  {complexity}")

