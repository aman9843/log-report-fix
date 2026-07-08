import json
import re
from collections import Counter
from pathlib import Path


def expected_values():
    total = 0
    ips = set()
    paths = Counter()

    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(
                r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ',
                line,
            )
            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_exists():
    """Success Criterion 1: /app/report.json exists."""
    assert Path("/app/report.json").exists()


def test_report_is_valid_json():
    """Success Criterion 2: report.json contains valid JSON."""
    json.loads(Path("/app/report.json").read_text())


def test_report_has_required_keys():
    """Success Criterion 3: report.json contains the required keys."""
    report = json.loads(Path("/app/report.json").read_text())

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values_are_correct():
    """Success Criterion 4: values are correctly computed from access.log."""
    report = json.loads(Path("/app/report.json").read_text())

    assert report == expected_values()