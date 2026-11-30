"""Reproduce the archived 25^3 experiment through the radius-selectable driver."""
from pathlib import Path
import runpy


if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("quenched-volume.py")))["main"](default_radius=12)
