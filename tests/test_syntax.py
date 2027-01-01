import py_compile
from pathlib import Path

def test_python_modules_compile():
    for name in ("main.py", "scoring.py", "cv_generator.py"):
        py_compile.compile(name, doraise=True)
