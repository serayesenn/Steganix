"""Proje kök dizini ve göreli yollar (tüm platformlarda)."""

import os
import sys

_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_project_root() -> str:
    return _PROJECT_ROOT


def project_path(*parts: str) -> str:
    return os.path.join(_PROJECT_ROOT, *parts)


def ensure_project_on_path() -> str:
    if _PROJECT_ROOT not in sys.path:
        sys.path.insert(0, _PROJECT_ROOT)
    return _PROJECT_ROOT


def chdir_to_project_root() -> str:
    os.chdir(_PROJECT_ROOT)
    return _PROJECT_ROOT
