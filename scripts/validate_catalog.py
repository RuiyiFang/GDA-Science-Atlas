#!/usr/bin/env python3
"""Validate the GDA paper catalog using only the Python standard library."""

from __future__ import annotations

import csv
import datetime as dt
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "papers" / "core_gda.csv"

REQUIRED_COLUMNS = {
    "year",
    "title",
    "venue",
    "status",
    "task_level",
    "setting",
    "primary_shift",
    "method_family",
    "scientific_domain",
    "code",
    "url",
    "last_verified",
    "notes",
}
ALLOWED_STATUS = {"accepted", "preprint", "submitted", "withdrawn"}


def valid_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def main() -> int:
    errors: list[str] = []
    seen_titles: set[str] = set()

    with CATALOG.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        if missing:
            errors.append(f"Missing columns: {sorted(missing)}")

        for row_number, row in enumerate(reader, start=2):
            title = row.get("title", "").strip()
            status = row.get("status", "").strip()
            url = row.get("url", "").strip()
            verified = row.get("last_verified", "").strip()
            year = row.get("year", "").strip()

            if not title:
                errors.append(f"Row {row_number}: empty title")
            elif title.casefold() in seen_titles:
                errors.append(f"Row {row_number}: duplicate title: {title}")
            else:
                seen_titles.add(title.casefold())

            if status not in ALLOWED_STATUS:
                errors.append(f"Row {row_number}: invalid status: {status}")

            try:
                parsed_year = int(year)
                if not 1990 <= parsed_year <= dt.date.today().year + 1:
                    raise ValueError
            except ValueError:
                errors.append(f"Row {row_number}: invalid year: {year}")

            if not valid_url(url):
                errors.append(f"Row {row_number}: invalid URL: {url}")

            try:
                dt.date.fromisoformat(verified)
            except ValueError:
                errors.append(
                    f"Row {row_number}: last_verified must be YYYY-MM-DD: {verified}"
                )

    if errors:
        print("Catalog validation failed:\n")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Catalog validation passed: {len(seen_titles)} unique papers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
