"""Tests for the aiolichess package public export surface.

These guard against ``__all__`` listing a name that isn't actually
imported into the package namespace — which raises ImportError only when
the symbol is imported explicitly (or via ``from aiolichess import *``),
not on a plain ``import aiolichess``.
"""

from __future__ import annotations

import importlib

import aiolichess


def test_all_names_are_importable() -> None:
    """Every name advertised in ``__all__`` is a real package attribute."""
    missing = [name for name in aiolichess.__all__ if not hasattr(aiolichess, name)]
    assert not missing, f"names in __all__ but not importable: {missing}"


def test_lichess_statistics_is_exported() -> None:
    """LichessStatistics is importable from the top-level package."""
    from aiolichess import LichessStatistics
    from aiolichess.models import LichessStatistics as ModelStatistics

    assert LichessStatistics is ModelStatistics


def test_star_import_succeeds() -> None:
    """``from aiolichess import *`` binds every name in __all__."""
    namespace: dict = {}
    exec("from aiolichess import *", namespace)
    for name in aiolichess.__all__:
        assert name in namespace, f"{name} not bound by star import"


def test_reimport_is_clean() -> None:
    """Reloading the package raises no ImportError for missing exports."""
    importlib.reload(aiolichess)
