import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")

REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected():
    """Independently recompute the ground truth from access.log.

    Deliberately re-implemented here (not imported from solution/) so the
    verifier does not depend on solution code being present in its image.
    """
    paths, ips, total = Counter(), set(), 0
    with open(LOG) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = REQUEST_RE.search(line)
            if m:
                paths[m.group(1)] += 1

    top_count = max(paths.values())
    top_paths = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_paths


def test_criterion_1_report_exists_and_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    with open(REPORT) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_criterion_2_report_has_required_keys():
    """Success criterion 2: JSON object contains total_requests, unique_ips, top_path."""
    with open(REPORT) as f:
        data = json.load(f)
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"report.json missing required key: {key}"


def test_criterion_3_total_requests_correct():
    """Success criterion 3: total_requests exactly matches request lines in access.log."""
    expected_total, _, _ = _expected()
    with open(REPORT) as f:
        data = json.load(f)
    assert data["total_requests"] == expected_total, (
        f"total_requests mismatch: got {data['total_requests']!r}, "
        f"expected {expected_total}"
    )


def test_criterion_4_unique_ips_correct():
    """Success criterion 4: unique_ips exactly matches distinct client IPs in access.log."""
    _, expected_unique_ips, _ = _expected()
    with open(REPORT) as f:
        data = json.load(f)
    assert data["unique_ips"] == expected_unique_ips, (
        f"unique_ips mismatch: got {data['unique_ips']!r}, "
        f"expected {expected_unique_ips}"
    )


def test_criterion_5_top_path_correct():
    """Success criterion 5: top_path matches the actual most-requested path in access.log."""
    _, _, expected_top_paths = _expected()
    with open(REPORT) as f:
        data = json.load(f)
    assert data["top_path"] in expected_top_paths, (
        f"top_path mismatch: got {data['top_path']!r}, "
        f"expected one of {sorted(expected_top_paths)}"
    )
