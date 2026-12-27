"""Validate the dated public release index and local documentation links."""
import json
import re
from pathlib import Path
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
snapshot = json.loads((root / "RELEASES.json").read_text())
rows = snapshot["repositories"]
assert len(rows) == len({row["repository"] for row in rows}) == 10
assert sum(row["merged_reviewer_prs"] for row in rows) == snapshot["merged_reviewer_prs"]
assert sum(row["main_ci_conclusion"] == "success" for row in rows) == snapshot["repositories_with_green_main"] == 10
table = (root / "RELEASE-EVIDENCE.md").read_text()
overview = (root / "README.md").read_text()
assert f'{snapshot["merged_reviewer_prs"]} merged reviewer PRs' in overview
assert "all ten repositories with passing hosted CI" in overview
for row in rows:
    repo = row["repository"]
    sha = row["main_commit"]
    assert repo.startswith("kpb-research/") and re.fullmatch(r"[0-9a-f]{40}", sha)
    assert row["main_ci_url"] == f'https://github.com/{repo}/actions/runs/{row["main_ci_run"]}'
    assert f'https://github.com/{repo}/commit/{sha}' in table
    assert row["main_ci_url"] in table
for md in root.rglob("*.md"):
    if ".git" in md.parts:
        continue
    for target in re.findall(r'\]\(([^)]+)\)', md.read_text()):
        if re.match(r"^[a-z]+:", target, re.I) or target.startswith("#"):
            continue
        local = unquote(target.split("#", 1)[0].split("?", 1)[0])
        assert (md.parent / local).exists(), (md.relative_to(root), target)
print("PASS: 10 distinct exact repository/CI references, totals and local documentation links.")
print("The dated remote CI snapshot is verified separately against GitHub before publication.")
