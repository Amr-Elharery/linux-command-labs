#!/usr/bin/env python3
"""Check scale, consistency, and useful edge cases in playground fixtures."""
from __future__ import annotations

import csv
import datetime as dt
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAYGROUND = ROOT / "playground"


def read_csv(name: str) -> tuple[list[str], list[dict[str, str]]]:
    with (PLAYGROUND / "data" / name).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or ()), list(reader)


def main() -> int:
    app = (PLAYGROUND / "logs/app.log").read_text(encoding="utf-8").splitlines()
    auth = (PLAYGROUND / "logs/auth.log").read_text(encoding="utf-8").splitlines()
    assert len(app) == 300, f"expected 300 app events, got {len(app)}"
    assert len(auth) == 180, f"expected 180 auth events, got {len(auth)}"
    app_levels = Counter(line.split()[1] for line in app)
    assert app_levels == {"INFO": 120, "DEBUG": 90, "WARN": 60, "ERROR": 30}, app_levels
    assert len({line.split()[0][:10] for line in app}) == 3
    assert len({re.search(r"service=(\w+)", line).group(1) for line in app}) == 5
    assert all(re.fullmatch(r"req-\d{5}", re.search(r"request=(\S+)", line).group(1)) for line in app)
    assert sum("Failed password" in line for line in auth) == 36
    assert sum("Accepted publickey" in line for line in auth) == 54
    assert len({line.split()[0][:10] for line in auth}) == 3
    failed_ips = Counter(re.search(r"from (\S+)", line).group(1) for line in auth if "Failed password" in line)
    assert failed_ips == {"192.0.2.10": 12, "198.51.100.23": 12, "203.0.113.42": 12}, failed_ips

    _, departments = read_csv("departments.csv")
    employee_fields, employees = read_csv("employees.csv")
    transaction_fields, transactions = read_csv("transactions.csv")
    assert len(departments) == 8 and len(employees) == 60 and len(transactions) == 120
    assert "department_id" in employee_fields and "employee_id" in transaction_fields
    dept_by_id = {row["department_id"]: row["department_name"] for row in departments}
    employee_by_id = {row["employee_id"]: row for row in employees}
    assert len(employee_by_id) == len(employees)
    assert all(dept_by_id[row["department_id"]] == row["department"] for row in employees)
    assert all(row["manager_id"] in employee_by_id for row in departments)
    assert all(row["employee_id"] in employee_by_id for row in transactions)
    assert all(len(row) == len(transaction_fields) for row in transactions)
    assert any(row["amount"] == "0.00" for row in transactions)
    assert any(row["note"] == "" for row in transactions)
    transaction_dates = {dt.date.fromisoformat(row["transaction_date"]) for row in transactions}
    assert len(transaction_dates) == 30
    assert any(row["status"] == "inactive" for row in employees)
    assert Counter(row["status"] for row in transactions) == {
        "complete": 60, "pending": 20, "failed": 20, "refunded": 20
    }
    total = sum((Decimal(row["amount"]) for row in transactions if row["status"] == "complete"), Decimal(0))
    assert total == Decimal("4908.21"), total

    expected_paths = (
        "projects/atlas/src/health-check.sh", "projects/atlas/config/staging.conf",
        "projects/atlas/docs/release notes.txt", "projects/atlas/docs/release notes 1.1.txt",
        "projects/atlas/backups/app.conf.bak",
        "projects/atlas/.project-index", "projects/atlas/archive/.gitkeep",
        "projects/organization-lab/inbox/.draft-note",
        "projects/organization-lab/inbox/quarterly report.txt",
    )
    missing = [item for item in expected_paths if not (PLAYGROUND / item).is_file()]
    assert not missing, f"missing directory practice fixtures: {missing}"
    assert (PLAYGROUND / "projects/atlas/archive").is_dir()

    print("[PASS] 300/180-line logs have the expected levels, dates, events, and repeated IP counts")
    print("[PASS] CSV scales, ID relationships, aggregate total, zero amount, and optional blanks are valid")
    print("[PASS] nested mixed-type project fixtures, hidden/space names, and archive directory exist")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
