#!/usr/bin/env python3
"""Write deterministic synthetic Linux Labs fixtures inside playground/."""
from __future__ import annotations

import datetime as dt
import os
import sys
import tempfile
from pathlib import Path


def fail(message: str) -> None:
    raise SystemExit(f"fixture generator: {message}")


def records() -> dict[str, str]:
    departments = [
        ("D10", "Engineering"), ("D20", "Support"), ("D30", "Finance"),
        ("D40", "Operations"), ("D50", "Security"), ("D60", "Research"),
        ("D70", "Marketing"), ("D80", "Quality"),
    ]
    app: list[str] = []
    levels = ("INFO", "DEBUG", "INFO", "WARN", "ERROR", "INFO", "DEBUG", "INFO", "WARN", "DEBUG")
    services = ("gateway", "catalog", "billing", "worker", "search")
    components = ("http", "cache", "queue", "database", "scheduler")
    messages = {
        "INFO": ("request completed", "health check passed", "job acknowledged", "cache refreshed"),
        "DEBUG": ("cache lookup complete", "retry budget checked", "route selected", "payload validated"),
        "WARN": ("cache refresh delayed", "retry limit approaching", "queue depth elevated", "slow response observed"),
        "ERROR": ("request timed out", "upstream connection refused", "transaction rejected", "worker task failed"),
    }
    base = dt.datetime(2025, 3, 8, 8, 0, tzinfo=dt.timezone.utc)
    for n in range(1, 301):
        stamp = base + dt.timedelta(days=(n - 1) // 100, minutes=((n - 1) % 100) * 8)
        level = levels[(n - 1) % len(levels)]
        message = messages[level][(n - 1) % len(messages[level])]
        app.append(f"{stamp:%Y-%m-%dT%H:%M:%SZ} {level} service={services[(n-1)%5]} component={components[(n-1)%5]} request=req-{n:05d} {message}")

    auth: list[str] = []
    auth_base = dt.datetime(2025, 3, 8, 9, 0, tzinfo=dt.timezone.utc)
    users = ("learner", "guest", "operator", "build-agent")
    ips = ("192.0.2.10", "198.51.100.23", "203.0.113.42")
    for n in range(1, 181):
        stamp = auth_base + dt.timedelta(days=(n - 1) // 60, minutes=((n - 1) % 60) * 12)
        slot = (n - 1) % 10
        pid = 4100 + n
        user = users[(n - 1) % len(users)]
        if slot in (0, 5):
            auth.append(f"{stamp:%Y-%m-%dT%H:%M:%SZ} lab-host sshd[{pid}]: Failed password for {user} from {ips[((n - 1) // 10) % len(ips)]} port {2200+n} ssh2")
        elif slot in (1, 6, 8):
            auth.append(f"{stamp:%Y-%m-%dT%H:%M:%SZ} lab-host sshd[{pid}]: Accepted publickey for {user} from {ips[(n // 10) % len(ips)]} port {2200+n} ssh2")
        elif slot == 3:
            auth.append(f"{stamp:%Y-%m-%dT%H:%M:%SZ} lab-host sshd[{pid}]: Invalid user {user} from {ips[(n // 10) % len(ips)]} port {2200+n}")
        else:
            auth.append(f"{stamp:%Y-%m-%dT%H:%M:%SZ} lab-host sudo[{pid}]: synthetic-user command=inspect status=allowed request=auth-{n:04d}")

    employee_rows = ["employee_id,name,department,role,status,department_id"]
    names = ("Avery Sample", "Blake Example", "Casey Demo", "Drew Fiction", "Emery Practice", "Finley Sample")
    roles = ("Analyst", "Technician", "Developer", "Coordinator", "Researcher", "Reviewer")
    for n in range(1, 61):
        dept_id, dept_name = departments[(n - 1) % len(departments)]
        name = names[n - 1] if n <= len(names) else f"Synthetic Colleague {n:02d}"
        status = "inactive" if n % 7 == 0 else "active"
        employee_rows.append(f"E{1000+n},{name},{dept_name},{roles[(n-1)%len(roles)]},{status},{dept_id}")

    department_rows = ["department_id,department_name,manager_id"]
    for i, (dept_id, dept_name) in enumerate(departments):
        department_rows.append(f"{dept_id},{dept_name},E{1001+i}")

    transaction_rows = ["transaction_id,employee_id,item,quantity,amount,status,transaction_date,note"]
    items = ("notebook", "adapter", "pen", "headset", "cable", "mug", "case", "label")
    transaction_start = dt.date(2025, 3, 8)
    for n in range(1, 121):
        employee = 1001 + ((n - 1) % 60)
        item = items[(n - 1) % len(items)]
        quantity = (n % 9) + 1
        cents = 0 if n == 60 else ((n * 137) % 25000) + 99
        amount = f"{cents // 100}.{cents % 100:02d}"
        status = ("complete", "complete", "pending", "failed", "refunded", "complete")[(n - 1) % 6]
        transaction_date = transaction_start + dt.timedelta(days=(n - 1) % 30)
        note = "" if n % 4 else "review"
        transaction_rows.append(f"T{5000+n},E{employee},{item},{quantity},{amount},{status},{transaction_date:%Y-%m-%d},{note}")

    return {
        "logs/app.log": "\n".join(app) + "\n",
        "logs/auth.log": "\n".join(auth) + "\n",
        "data/departments.csv": "\n".join(department_rows) + "\n",
        "data/employees.csv": "\n".join(employee_rows) + "\n",
        "data/transactions.csv": "\n".join(transaction_rows) + "\n",
        "projects/atlas/docs/README.md": "# Atlas project documents\n\nSynthetic release notes and operational references for file search and comparison exercises.\n",
        "projects/atlas/docs/release notes.txt": "Atlas release notes\nVersion: 1.2.0\nStatus: staged\nOwner: synthetic release team\n",
        "projects/atlas/docs/release notes 1.1.txt": "Atlas release notes\nVersion: 1.1.0\nStatus: released\nOwner: synthetic release team\n",
        "projects/atlas/src/health-check.sh": "#!/usr/bin/env bash\n# Harmless sample script; do not run as a service.\nprintf 'atlas sample health: ok\\n'\n",
        "projects/atlas/config/staging.conf": "app_name=atlas-demo\nlog_level=WARN\nretry_limit=5\nendpoint=https://staging.example.invalid/api\n",
        "projects/atlas/backups/app.conf.bak": "# Synthetic archived configuration\napp_name=atlas-demo\nlog_level=DEBUG\nretry_limit=2\n",
        "projects/atlas/.project-index": "Synthetic Atlas project index.\n",
        "projects/atlas/archive/.gitkeep": "Empty archive directory for find and directory-organization practice.\n",
        "projects/organization-lab/.linux-labs-reset-marker": "linux-command-labs: organization-lab: disposable\n",
        "projects/organization-lab/inbox/quarterly report.txt": "Quarterly report — synthetic sample\nProject: atlas-demo\nStatus: draft\nNext step: review the launch checklist\n",
        "projects/organization-lab/inbox/launch-checklist.txt": "Confirm project folder is organized\nReview synthetic sample report\nArchive the approved copy\n",
        "projects/organization-lab/inbox/.draft-note": "Hidden practice file: inspect with ls -a.\n",
        "projects/organization-lab/reference/README.txt": "Disposable filesystem practice workspace.\nReset it with: bash setup/reset-lab.sh --yes && bash setup/setup.sh\n",
        "projects/atlas/README.md": "# Atlas Sample Project\n\nA synthetic project tree for Linux Labs filesystem exercises. All names and data are fictional.\n\n- `src/`: harmless source-like text fixtures.\n- `config/`: configuration-like sample text; it contains no secrets.\n- `docs/`: synthetic release notes for search and comparison.\n- `backups/`: a sample archived configuration.\n",
        "projects/atlas/src/README.txt": "Atlas source notes\n------------------\nBuild: local-demo\nOwner: Synthetic User One\nStatus: prototype\n",
        "projects/atlas/src/tasks.txt": "1. inspect the sample configuration\n2. summarize synthetic transactions\n3. compare the two release notes\n",
        "projects/atlas/config/app.conf": "app_name=atlas-demo\nlog_level=INFO\nretry_limit=3\nendpoint=https://service.example.invalid/api\n",
        "backups/atlas-backup-note.txt": "Synthetic backup note\nProject: atlas-demo\nSnapshot: sample-01\nContents: text fixtures only\n",
    }


def main() -> None:
    if len(sys.argv) != 2:
        fail("usage: generate_fixtures.py /absolute/path/to/playground")
    supplied_root = Path(sys.argv[1])
    if supplied_root.is_symlink():
        fail("refusing symlinked playground")
    root = supplied_root.resolve(strict=True)
    expected_root = Path(__file__).resolve().parents[1] / "playground"
    if root != expected_root.resolve(strict=True) or root.name != "playground" or not root.is_dir():
        fail("target must be this setup script's repository playground directory")
    contents = records()
    for relative, value in contents.items():
        destination = root / relative
        parent = destination.parent
        try:
            parent.relative_to(root)
        except ValueError:
            fail(f"fixture path escaped playground: {destination}")
        current = parent
        while current != root:
            if current.is_symlink() or not current.is_dir():
                fail(f"missing or unsafe fixture directory: {current}")
            current = current.parent
        if current != root:
            fail(f"fixture path escaped playground: {destination}")
        if destination.is_symlink():
            fail(f"refusing symlinked fixture: {destination}")
        if relative == "logs/app.log" and destination.exists():
            if not destination.is_file():
                fail(f"expected a regular app.log: {destination}")
            continue
        fd, temporary_name = tempfile.mkstemp(prefix=f".{destination.name}.", dir=parent)
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
                stream.write(value)
            os.replace(temporary_name, destination)
        except BaseException:
            try:
                os.unlink(temporary_name)
            except FileNotFoundError:
                pass
            raise


if __name__ == "__main__":
    main()
