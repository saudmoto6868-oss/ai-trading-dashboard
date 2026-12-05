"""Lazy engine registry: name -> "module:attr", imported only when asked."""
import importlib

_ENGINES = {}


def register(name, target):
    if ":" not in target:
        raise ValueError("target must be 'module:attr'")
    _ENGINES[name] = target


def load(name):
    try:
        target = _ENGINES[name]
    except KeyError:
        raise KeyError(f"engine not registered: {name}") from None
    module, attr = target.split(":", 1)
    return getattr(importlib.import_module(module), attr)


register("cvd", "engines.cvd:cvd")
register("gex_levels", "engines.gex_levels:gex_levels")
register("orderflow_profile", "engines.orderflow_profile:orderflow_profile")
register("okx_cvd", "engines.okx_cvd:okx_cvd")
