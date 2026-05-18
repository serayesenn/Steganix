"""Geçici dosyalar — çalışma dizininden bağımsız."""

import os
import tempfile
from contextlib import contextmanager


@contextmanager
def temp_png_path(suffix: str = ".png"):
    fd, path = tempfile.mkstemp(suffix=suffix, prefix="steganix_")
    os.close(fd)
    try:
        yield path
    finally:
        try:
            os.remove(path)
        except OSError:
            pass
