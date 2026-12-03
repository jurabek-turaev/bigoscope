import argparse
from importlib.metadata import version


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="bigometer",
        description="Estimate Big O complexity of Python code - and learn why",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {version('bigometer')}",
    )
    parser.parse_args()