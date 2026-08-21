import importlib.util
from pathlib import Path

import pytest


ROOT = Path(__file__).parents[1] / "python_mini_projeler-master"


def load(relative_path):
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_factorial():
    module = load("06 - Faktoriyel Alma/main.py")
    assert module.fact(0) == 1
    assert module.fact(5) == 120
    with pytest.raises(ValueError):
        module.fact(-1)


def test_hanoi_rejects_invalid_disk_count():
    module = load("05 - Hanoi Kuleleri Oyunu/main.py")
    with pytest.raises(ValueError):
        module.hanoi(0, 1, 3, 2)


def test_calculator_supports_only_arithmetic():
    module = load("27 - Tk-Calculator/main.py")
    assert module.calculate("2+3*4") == 14
    assert module.calculate("-8/2") == -4
    with pytest.raises(ValueError):
        module.calculate("__import__('os').getcwd()")
