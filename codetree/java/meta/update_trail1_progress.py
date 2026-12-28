#!/usr/bin/env python3
"""호환용: 루트 update_progress.py를 실행한다."""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[3] / "update_progress.py"), run_name="__main__")
