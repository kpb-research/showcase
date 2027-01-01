"""Validate the dated public release index and local documentation links."""
import ipaddress
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


def heading_anchors(text):
    # Scope: ATX headings in these Markdown docs; skip fenced examples.
    anchors = set()
    fence = None
    for line in text.splitlines():
        marker = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if marker:
            char = marker.group(1)[0]
            if fence is None:
                fence = char
            elif fence == char:
                fence = None
            continue
        if fence:
            continue
        heading = re.match(r'^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$', line)
        if not heading:
            continue
        title = heading.group(1)
        title = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', title)
        base = re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-')
        slug = base
        suffix = 1
        while slug in anchors:
            slug = f'{base}-{suffix}'
            suffix += 1
        anchors.add(slug)
    return anchors


def valid_web_target(target):
    try:
        parts = urlsplit(target)
        host = parts.hostname
        if not host or any(c.isspace() for c in target):
            return False
        if host == 'localhost':
            return True
        try:
            ipaddress.ip_address(host)
            return True
        except ValueError:
            labels = host.split('.')
            return len(labels) >= 2 and all(
                re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?', label)
                for label in labels
            )
    except ValueError:
        return False


def document_link_errors(root):
    errors = []
    for md in sorted(root.rglob('*.md')):
        if '.git' in md.parts:
            continue
        targets = re.findall(r'\]\(([^)]+)\)', md.read_text())
        targets += re.findall(r'\bhref=["\']([^"\']+)["\']', md.read_text(), flags=re.I)
        for target in targets:
            if re.match(r'^https?:', target, re.I):
                if not valid_web_target(target):
                    errors.append((md.relative_to(root), target, 'malformed HTTP(S) target'))
                continue
            if re.match(r'^[a-z][a-z0-9+.-]*:', target, re.I):
                continue
            path, _, fragment = target.partition('#')
            local = unquote(path.split('?', 1)[0])
            destination = (md.parent / local).resolve() if local else md.resolve()
            if not destination.is_relative_to(root.resolve()):
                errors.append((md.relative_to(root), target, 'local target outside repository'))
            elif not destination.exists():
                errors.append((md.relative_to(root), target, 'missing local target'))
            elif fragment and destination.suffix.lower() == '.md':
                if unquote(fragment) not in heading_anchors(destination.read_text()):
                    errors.append((md.relative_to(root), target, 'missing Markdown heading anchor'))
    return errors



def source_map_errors(snapshot, inventory, markdown):
    """Check the dated source map against the release pins and rendered links."""
    expected = {row["repository"]: row["main_commit"] for row in snapshot["repositories"]}
    rows = inventory.get("repositories", [])
    got = {}
    errors = []
    for row in rows:
        repo, pin = row["repository"], row["main_commit"]
        if repo in got:
            errors.append(f"duplicate repository: {repo}")
        got[repo] = pin
        base = f"https://github.com/{repo}/blob/{pin}/"
        if not row["source"] or not row["tests"]:
            errors.append(f"missing source or test references: {repo}")
        for item in row["source"]:
            target = base + item["path"]
            matches = [line for line in markdown.splitlines() if f"]({target})" in line]
            if not item["symbols"] or not any(
                all(f"`{symbol}`" in line for symbol in item["symbols"])
                for line in matches
            ):
                errors.append(f"source map missing linked entrypoints: {repo}/{item['path']}")
        for test in row["tests"]:
            if f"]({base}{test})" not in markdown:
                errors.append(f"source map missing linked test: {repo}/{test}")
    if got != expected:
        errors.append("source map repository set or exact pin mismatch")
    return errors


def main():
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
    source_map = json.loads((root / "SOURCE-MAP.json").read_text())
    map_errors = source_map_errors(snapshot, source_map, (root / "SOURCE-MAP.md").read_text())
    assert not map_errors, map_errors
    errors = document_link_errors(root)
    assert not errors, errors
    print("PASS: 10 exact repository/CI references, totals, source map pin and link consistency, local links and Markdown heading anchors; HTTP(S) syntax checked.")
    print("Remote availability and visual rendering are verified separately.")


if __name__ == "__main__":
    main()
