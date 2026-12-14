"""Import helper for loading hyphenated protocol directory modules in tests."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Callable


def load_analyzer() -> Callable:
    module_path = (
        Path(__file__).resolve().parent.parent
        / "protocols"
        / "ap-research-stroop"
        / "analysis_template.py"
    )
    spec = importlib.util.spec_from_file_location("stroop_analysis_template", module_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.analyze_csv
