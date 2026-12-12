"""Check your dev environment is ready for this curriculum."""
import platform
import shutil
import sys

MIN_PYTHON = (3, 10)


def check():
    ok = True
    print(f"Python      : {platform.python_version()} ({sys.executable})")
    if sys.version_info < MIN_PYTHON:
        print(f"  ! Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ required")
        ok = False
    for tool in ("git", "pip"):
        path = shutil.which(tool)
        print(f"{tool:<12}: {path or 'NOT FOUND'}")
        ok = ok and bool(path)
    print("Ready." if ok else "Fix the items above, then run again.")
    return ok


if __name__ == "__main__":
    sys.exit(0 if check() else 1)
