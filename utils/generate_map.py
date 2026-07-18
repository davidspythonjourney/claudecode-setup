#!/usr/bin/env python3
"""
Utility script to generate a tagged markdown map (map.md) of the repository structure.
This acts as a lightweight AST/dependency tree for agent navigation.
"""
import os

EXCLUDE_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    ".pytest_cache",
    ".mypy_cache",
    "local-dev",  # not part of ship kit
}
EXCLUDE_FILES = {
    ".DS_Store",
    "uv.lock",
    "package-lock.json",
    ".env",
    "settings.local.json",
    "start.sh",  # maintainer wrapper; not part of ship kit
}

def generate_map(root_dir: str) -> str:
    root_dir = os.path.abspath(root_dir)
    lines = [
        "# Repository Map\n",
        "This file provides a tagged directory tree of the repository for agent navigation.\n",
    ]

    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]

        level = os.path.relpath(root, root_dir)
        depth = 0 if level == "." else level.count(os.sep) + 1
        indent = "  " * depth
        folder_name = os.path.basename(root) if root != root_dir else os.path.basename(root_dir) or root_dir

        if folder_name:
            lines.append(f"{indent}- 📁 **{folder_name}/**")

        file_indent = "  " * (depth + 1)
        for f in sorted(files):
            if f in EXCLUDE_FILES:
                continue
            lines.append(f"{file_indent}- 📄 `{f}`")

    return "\n".join(lines)


def write_map(root_dir: str, map_path: str | None = None) -> str:
    root_dir = os.path.abspath(root_dir)
    out = map_path or os.path.join(root_dir, ".claude", "map.md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    content = generate_map(root_dir)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)
    return out


def main() -> None:
    root = os.getcwd()
    map_path = write_map(root)
    print(f"Successfully generated repository map at {map_path}")


if __name__ == "__main__":
    main()
