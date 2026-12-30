"""Shared test helpers."""
from pathlib import Path


def read_front_matter(path: Path) -> dict[str, str]:
    """Parse the `key: value` lines between the opening and closing `---` fences."""
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines and lines[0] == "---", f"{path.name}: file must start with a --- front matter fence"
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise AssertionError(f"{path.name}: front matter is never closed with ---")
    fields = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields
