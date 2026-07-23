#!/usr/bin/env bash
set -euo pipefail

python3 - << 'EOF'
import json
import re
from collections import Counter

log_file = "/var/log/access.log"
output_file = "/app/report.json"

status_codes = Counter()
endpoints = Counter()
total_requests = 0

log_pattern = re.compile(r'^(\S+) \S+ \S+ \[.*?\] "(?:GET|POST|PUT|DELETE|HEAD|OPTIONS|PATCH) (\S+) \S+" (\d{3}) \d+')

with open(log_file, "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total_requests += 1
        match = log_pattern.match(line)
        if match:
            endpoint = match.group(2)
            status = match.group(3)
            status_codes[status] += 1
            endpoints[endpoint] += 1

top_3_endpoints = [ep for ep, _ in endpoints.most_common(3)]

report = {
    "total_requests": total_requests,
    "status_codes": dict(status_codes),
    "top_endpoints": top_3_endpoints
}

with open(output_file, "w") as f:
    json.dump(report, f, indent=2)
EOF
