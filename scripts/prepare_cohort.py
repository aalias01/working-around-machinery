"""Extract the manufacturing study input from the unmodified OSHA release.

Run from the repository root. The default raw ZIP is local and gitignored.
The notebook runs from the included cohort, so reviewers need not redownload it.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import zipfile
from collections import Counter
from datetime import datetime
from pathlib import Path


FIELDS = [
    "ID", "EventDate", "Primary NAICS", "Hospitalized", "Amputation",
    "Loss of Eye", "Final Narrative", "Nature", "NatureTitle", "Part of Body",
    "Part of Body Title", "Event", "EventTitle", "Source", "SourceTitle",
    "Secondary Source", "Secondary Source Title",
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("data/raw/January2015toNovember2025.zip"))
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    source = args.source if args.source.is_absolute() else root / args.source
    with zipfile.ZipFile(source) as archive:
        members = [name for name in archive.namelist() if name.endswith(".csv")]
        if len(members) != 1:
            raise ValueError("Expected one CSV in the original OSHA ZIP")
        original = archive.read(members[0])
    rows = list(csv.DictReader(io.StringIO(original.decode("utf-8-sig"))))
    cohort = [
        row for row in rows
        if datetime.strptime(row["EventDate"].strip(), "%m/%d/%Y").year == 2024
        and row["Primary NAICS"].strip()[:2] in {"31", "32", "33"}
    ]
    cohort.sort(key=lambda row: (datetime.strptime(row["EventDate"], "%m/%d/%Y"), row["ID"]))
    if len({row["ID"] for row in cohort}) != len(cohort):
        raise ValueError("Duplicate report IDs in the manufacturing cohort")
    destination = root / "data/input/manufacturing_2024.csv"
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(cohort)

    rule = json.loads((root / "analysis/screening_rule.json").read_text())
    pattern = re.compile(r"\b(?:" + "|".join(re.escape(stem) + r"\w*" for stem in rule["stems"]) + r")\b", re.I)
    flagged = [row for row in cohort if pattern.search(row["Final Narrative"]) or row["Event"] in rule["event_codes"]]
    summary = {
        "release": source.name,
        "source_url": "https://www.osha.gov/severe-injury-reports",
        "zip_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "original_csv_sha256": hashlib.sha256(original).hexdigest(),
        "source_records": len(rows),
        "manufacturing_2024_reports": len(cohort),
        "unique_ids": len({row["ID"] for row in cohort}),
        "missing_narratives": sum(not row["Final Narrative"].strip() for row in cohort),
        "naics_prefix_counts": dict(sorted(Counter(row["Primary NAICS"][:2] for row in cohort).items())),
        "initial_candidates": len(flagged),
        "initial_unflagged": len(cohort) - len(flagged),
        "screening_rule": "analysis/screening_rule.json",
        "study_input_sha256": hashlib.sha256(destination.read_bytes()).hexdigest(),
        "cohort_order": "EventDate parsed as month/day/year, then ID as text",
        "interpretation": "This audit records source extraction and candidate counts.",
    }
    audit = root / "data/processed/source_audit.json"
    audit.parent.mkdir(parents=True, exist_ok=True)
    audit.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({key: summary[key] for key in ["source_records", "manufacturing_2024_reports", "unique_ids", "initial_candidates", "initial_unflagged"]}, indent=2))


if __name__ == "__main__":
    main()
