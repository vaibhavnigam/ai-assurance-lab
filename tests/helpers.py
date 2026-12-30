"""Shared test helpers."""
import json
from pathlib import Path

EXAMPLE_DIR = Path(__file__).resolve().parent.parent / "datasets" / "reimbursement" / "example-001"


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


def load_example(name: str) -> dict:
    """Load one file of the synthetic example case, for example "employee_lookup.json"."""
    return json.loads((EXAMPLE_DIR / name).read_text(encoding="utf-8"))
