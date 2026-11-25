"""Smoke tests for the declared package structure."""

from importlib import import_module


def test_architecture_modules_are_importable():
    modules = (
        "src.models",
        "src.services",
        "src.parser",
        "src.repositories",
        "src.validation",
        "src.reports",
        "src.config",
        "src.utils",
    )

    for module in modules:
        import_module(module)
