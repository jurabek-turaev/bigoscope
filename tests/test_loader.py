from pathlib import Path
import pytest
from bigoscope.dynamic.loader import load_function


def test_load_function_from_file(tmp_path: Path) -> None:
    source = tmp_path / "sample.py"
    source.write_text("def double(x):\n    return x * 2\n")
    double = load_function(source, "double")
    assert double(21) == 42


def test_load_function_missing_name(tmp_path: Path) -> None:
    source = tmp_path / "sample.py"
    source.write_text("def double(x):\n    return x * 2\n")
    with pytest.raises(AttributeError):
        load_function(source, "triple")
