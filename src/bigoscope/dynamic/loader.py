import inspect
import importlib.util
from collections.abc import Callable
from pathlib import Path
from typing import Any


def load_function(path: Path, name: str) -> Callable[[Any], Any]:
    spec = importlib.util.spec_from_file_location("measurable_module", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, name)


def takes_one_argument(func: Callable[..., Any]):
    try:
        inspect.signature(func).bind(None)
    except TypeError:
        return False
    return True
