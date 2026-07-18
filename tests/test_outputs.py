import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected_values():
    """Independently recompute the expected report values from the input log."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_path = paths.most_common(1)[0][0]
    return total, len(ips), top_path


def test_report_exists():
    """instruction.md criterion 1: /app/report.json exists."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"


def test_report_is_valid_json_with_exact_keys():
    """instruction.md criterion 2: valid JSON with exactly the three required keys, no others."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"report.json must contain exactly total_requests, unique_ips, top_path; got {sorted(data.keys())}"
    )


def test_total_requests_correct():
    """instruction.md criterion 3: total_requests equals the number of requests in access.log."""
    expected_total, _, _ = _expected_values()
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert data["total_requests"] == expected_total, (
        f"expected total_requests={expected_total}, got {data['total_requests']}"
    )


def test_unique_ips_correct():
    """instruction.md criterion 4: unique_ips equals the number of distinct client IPs in access.log."""
    _, expected_unique_ips, _ = _expected_values()
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert data["unique_ips"] == expected_unique_ips, (
        f"expected unique_ips={expected_unique_ips}, got {data['unique_ips']}"
    )


def test_top_path_correct():
    """instruction.md criterion 5: top_path equals the most frequently requested path in access.log."""
    _, _, expected_top_path = _expected_values()
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert data["top_path"] == expected_top_path, (
        f"expected top_path={expected_top_path!r}, got {data['top_path']!r}"
    )
