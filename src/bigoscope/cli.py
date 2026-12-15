import argparse
import ast
import sys
from importlib.metadata import version
from pathlib import Path

from bigoscope.dynamic.loader import load_function, takes_one_argument
from bigoscope.dynamic.measure import measure
from bigoscope.static.analyzer import analyze_functions


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="bigoscope",
        description="Estimate Big O complexity of Python code - and learn why",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {version('bigoscope')}",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    analyze_parser = subparsers.add_parser(
        "analyze",
        help="analyze a Python file without running it",
    )
    analyze_parser.add_argument("path", help="path to a .py file")

    measure_parser = subparsers.add_parser(
        "measure",
        help="run a function on growing lists and time it",
    )
    measure_parser.add_argument("path", help="path to a .py file")
    measure_parser.add_argument("function", help="name of a function that takes a list")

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

    if args.command == "measure":
        path = Path(args.path)
        if not path.is_file():
            print(f"error: file not found: {path}", file=sys.stderr)
            sys.exit(1)
        try:
            func = load_function(path, args.function)
        except AttributeError:
            print(f"error: no function {args.function!r} in {path}", file=sys.stderr)
            sys.exit(1)
        if not takes_one_argument(func):
            print(f"error: {args.function!r} must take exactly one argument (a list)", file=sys.stderr)
            sys.exit(1)
        print(f"def {args.function}  ->  {measure(func)}  (measured)")