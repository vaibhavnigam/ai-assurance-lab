import re
from pathlib import Path

POLICY_DIR = Path(__file__).resolve().parent.parent / "policies"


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


def test_policy_header_matches_file_name():
    policy_files = sorted(POLICY_DIR.glob("*.md"))
    # Guard: with no files the loop below would pass without checking anything.
    assert policy_files, f"no policy files found in {POLICY_DIR}"

    for path in policy_files:
        header = read_front_matter(path)
        for required in ("policy_id", "version", "effective_date"):
            assert header.get(required), f"{path.name}: missing {required} in front matter"
        assert path.name == f"{header['policy_id']}-{header['version']}.md", (
            f"{path.name}: file name does not match header "
            f"({header['policy_id']}-{header['version']}.md)"
        )


REQUIRED_CLAUSES = ["P-01", "P-02", "P-03", "P-04", "P-05", "P-06"]


def test_policy_defines_each_required_clause_exactly_once():
    policy_files = sorted(POLICY_DIR.glob("*.md"))
    assert policy_files, f"no policy files found in {POLICY_DIR}"

    for path in policy_files:
        # Clause rows look like "| P-03 | Annual reimbursement cap ... |".
        clause_ids = re.findall(r"^\| (P-\d{2}) \|", path.read_text(encoding="utf-8"), re.MULTILINE)
        for clause in REQUIRED_CLAUSES:
            assert clause in clause_ids, f"{path.name}: missing clause {clause}"
        duplicates = sorted({c for c in clause_ids if clause_ids.count(c) > 1})
        assert not duplicates, f"{path.name}: clause defined more than once: {duplicates}"
