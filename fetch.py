#!/usr/bin/env python3
"""Fetch and print the top 10 busiest NSW councils from CouncilRadar's live CC BY JSON feed."""
import json
import urllib.request

URL = "https://councilradar.com.au/council.json"
req = urllib.request.Request(URL, headers={"User-Agent": "nsw-council-approvals-example/1.0"})
with urllib.request.urlopen(req, timeout=20) as resp:
    data = json.loads(resp.read().decode("utf-8"))

print(f"Window: {data['window_start']} to {data['window_end']} ({data['council_count']} NSW councils)")
rows = sorted(
    data["councils"],
    key=lambda r: (
        r["development_applications_lodged"]
        + r["complying_development_certificates_approved"]
        + r["construction_certificates_determined"]
    ),
    reverse=True,
)
for row in rows[:10]:
    print(
        f"{row['council']:<36} "
        f"DA={row['development_applications_lodged']:>4}  "
        f"CDC={row['complying_development_certificates_approved']:>4}  "
        f"CC={row['construction_certificates_determined']:>4}"
    )
