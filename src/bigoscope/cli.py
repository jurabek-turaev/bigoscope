import argparse
import ast
import sys
from importlib.metadata import version
from pathlib import Path

from bigoscope.dynamic.loader import load_function, takes_one_argument
from bigoscope.dynamic.measure import measure
from bigoscope.static.analyzer import analyze_functions


def read_tree(path: Path) -> ast.Module:
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        sys.exit(1)
    source = path.read_text(encoding="utf-8")
    try:
        return ast.parse(source, filename=str(path))
    except SyntaxError as e:
        print(f"error: {path}:{e.lineno}: {e.msg}", file=sys.stderr)
        sys.exit(1)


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
        tree = read_tree(Path(args.path))
        for name, complexity in analyze_functions(tree):
            print(f"def {name}  ->  {complexity}")

    if args.command == "measure":
        path = Path(args.path)
        tree = read_tree(path)
        try:
            func = load_function(path, args.function)
        except AttributeError:
            print(f"error: no function {args.function!r} in {path}", file=sys.stderr)
            sys.exit(1)
        if not takes_one_argument(func):
            print(f"error: {args.function!r} must take exactly one argument (a list)", file=sys.stderr)
            sys.exit(1)
        static = dict(analyze_functions(tree)).get(args.function)
        static_text = str(static) if static is not None else "unknown"
        measured = measure(func)
        print(f"def {args.function}")
        print(f"  static:    {static_text}")
        print(f"  measured:  {measured}")
        if static is not None and static != measured:
            print("  note: the two estimates differ")
