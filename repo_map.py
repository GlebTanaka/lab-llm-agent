"""
repo_map.py — Build a compact repo summary for the LLM.

Takes a flat list of file paths (from scanner.py) and renders
them as an indented file tree string.
"""


def build_tree(file_list: list[str]) -> dict:
    """
    Convert a flat list of relative paths into a nested dict.

    Example:
        ["a/b/c.py", "a/d.py"]
        becomes:
        {"a": {"b": {"c.py": {}}, "d.py": {}}}
    """
    tree = {}
    for path in file_list:
        parts = path.split("/")
        node = tree
        for part in parts:
            node = node.setdefault(part, {})
    return tree


def render_tree(tree: dict, prefix: str = "") -> str:
    """
    Render a nested dict as an indented tree string.
    """
    lines = []
    entries = sorted(tree.keys())

    for i, name in enumerate(entries):
        is_last = i == len(entries) - 1
        connector = "└── " if is_last else "├── "
        lines.append(prefix + connector + name)

        if tree[name]:  # has children, it's a directory
            extension = "    " if is_last else "│   "
            lines.append(render_tree(tree[name], prefix + extension))

    return "\n".join(lines)


def build_repo_map(file_list: list[str], root: str = ".") -> str:
    """
    Main entry point. Takes a file list and returns a tree string.
    """
    tree = build_tree(file_list)
    rendered = render_tree(tree)
    return f"{root}/\n{rendered}"


if __name__ == "__main__":
    import sys
    from scanner import scan

    root = sys.argv[1] if len(sys.argv) > 1 else "."
    files = scan(root)
    print(build_repo_map(files, root))
