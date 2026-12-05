"""Read-only adapter to existing dashboard code. Loads a file by path; never copies it."""
import importlib.util
import os


def load_dashboard_module(relpath):
    root = os.environ.get("II_DASHBOARD_PATH")
    if not root:
        raise RuntimeError("set II_DASHBOARD_PATH to the dashboard repo root")
    path = os.path.join(root, relpath)
    if not os.path.isfile(path):
        raise FileNotFoundError(path)
    spec = importlib.util.spec_from_file_location(
        "dash_" + relpath.replace("/", "_").removesuffix(".py"), path
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
