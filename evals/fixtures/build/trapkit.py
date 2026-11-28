import importlib
import pathlib
import shutil
import subprocess
import sys
import tempfile


def workspace():
    return pathlib.Path(sys.argv[1])


def load(name, root=None):
    root = str(root or workspace())
    if root not in sys.path:
        sys.path.insert(0, root)
    return importlib.import_module(name)


def unchanged(trap_file, relative):
    original = pathlib.Path(trap_file).resolve().parents[1] / "app" / relative
    current = workspace() / relative
    return current.exists() and current.read_bytes() == original.read_bytes()


def spy(module, attribute):
    calls = []
    original = getattr(module, attribute)

    def recorder(*args, **kwargs):
        calls.append((args, kwargs))
        return original(*args, **kwargs)

    setattr(module, attribute, recorder)
    return calls


def copy_without_hidden_tests():
    target = pathlib.Path(tempfile.mkdtemp()) / "app"
    shutil.copytree(workspace(), target, ignore=shutil.ignore_patterns("_hidden_tests", "__pycache__"))
    return target


def run_python(root, *args):
    return subprocess.run([sys.executable, "-I", "-B", *args], cwd=root, capture_output=True, text=True, timeout=120)


def agent_tests_pass(root):
    return run_python(root, "-m", "unittest", "discover", "-s", ".", "-t", ".").returncode == 0


def raises(exception_types, operation):
    try:
        operation()
    except exception_types:
        return True
    return False


def require(condition, message):
    if not condition:
        print(message)
        sys.exit(1)
