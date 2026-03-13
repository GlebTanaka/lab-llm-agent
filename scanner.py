"""
scanner.py — File discovery for the coding agent.

Walks a directory and returns a filtered list of relevant file paths.
This becomes the input to repo_map.py.
"""

import os

# Directories to skip entirely (prune the whole subtree)
IGNORE_DIRS = {
    ".git", "__pycache__", "node_modules", ".venv", "venv",
    ".mypy_cache", ".pytest_cache", "dist", "build", ".next",
}

# File suffixes to skip
IGNORE_SUFFIXES = {
    ".pyc", ".pyo", ".lock", ".png", ".jpg", ".jpeg", ".gif",
    ".ico", ".pdf", ".zip", ".tar", ".gz", ".exe", ".bin",
}


def scan(root: str) -> list[str]:
    """
    Walk root and return a sorted list of relative file paths,
    excluding noise files and directories.
    """
    results = []

    for dirpath, dirnames, filenames in os.walk(root):
        # Prune ignored directories in-place so os.walk skips them
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]

        for filename in filenames:
            if any(filename.endswith(suffix) for suffix in IGNORE_SUFFIXES):
                continue

            full_path = os.path.join(dirpath, filename)
            relative_path = os.path.relpath(full_path, root)
            results.append(relative_path)

    return sorted(results)


if __name__ == "__main__":
    import sys

    root = sys.argv[1] if len(sys.argv) > 1 else "."
    files = scan(root)
    for f in files:
        print(f)
