# Playground setup and safety

The playground contains synthetic, deterministic practice material. The committed `playground/logs/app.log` is the 300-line application fixture; setup and reset preserve it. Setup generates only paths named in `setup/generate_fixtures.py`; reset removes only paths listed in `setup/reset-lab.sh` plus the marker-validated disposable workspace.

## Prerequisites

- Kali Linux or Ubuntu 22.04 (other GNU/Linux distributions may work).
- Bash, Git, and Python 3.
- The commands checked by `setup/verify-environment.sh`; missing commands are reported, never installed automatically.

## Clone and initialize

```bash
git clone <repository-url>
cd linux-command-labs
bash setup/verify-environment.sh
bash setup/setup.sh
```

Both scripts locate the repository from their own file path, so they can also be invoked by absolute path from another current directory. Setup can be rerun: generated files are atomically replaced with the same fixed contents. It preserves any existing regular `playground/logs/app.log`; if that fixture is missing, setup restores the deterministic 300-line sample. Setup refuses symlinks at managed directory and file paths. Atomic replacement also avoids writing through an unexpected hard link.

## Playground V2 fixtures

- `playground/logs/app.log`: 300 timestamped events over three dates, with four levels, five services/components, request IDs, repeated messages, and 30 ERROR records. Setup/reset preserve this path.
- `playground/logs/auth.log`: 180 synthetic auth/local-command events over three dates, including 36 failed-password and 54 accepted-key records, using three documentation-only IPs. It contains no secrets or credentials.
- `playground/data/departments.csv`: 8 departments and manager IDs.
- `playground/data/employees.csv`: 60 synthetic employees, 52 active and 8 inactive, with repeated roles/departments and valid department IDs.
- `playground/data/transactions.csv`: 120 transaction records referencing valid employee IDs across 30 fixed dates; includes four statuses, repeated items, a zero amount, and blank optional notes. The 60 complete records total 4908.21.
- `playground/projects/atlas/`: nested source, config, docs, backups, and archive folders with `.md`, `.txt`, `.sh`, `.conf`, `.bak`, and hidden files. Two release-note versions support `diff`; filenames with spaces support quoting and NUL-safe pipelines.
- `playground/projects/organization-lab/`: marked disposable workspace for Stage 01; includes existing spaced and hidden names. Reset removes the entire marked workspace and setup rebuilds its starter files.
- `playground/backups/atlas-backup-note.txt`: existing text-only sample backup note.

The complete fixture paths, approximate sizes, record counts, and sufficiency findings are in the [fixture inventory](COMMAND_COVERAGE.md#fixture-inventory); the [coverage matrix](COMMAND_COVERAGE.md) maps all 31 commands to the data and practical tasks they use. `setup/generate_fixtures.py` uses a fixed date and deterministic synthetic algorithms with no network, random values, or production data. The CSV examples intentionally use simple unquoted fields; `cut`, `join`, and `awk -F,` are not full CSV parsers.

## Reset

```bash
bash setup/reset-lab.sh
# For an intentional non-interactive reset:
bash setup/reset-lab.sh --yes
```

The interactive form defaults to cancel. `--yes` is the explicit confirmation for automated use. Reset validates the physical repository and playground paths, rejects symlinked managed paths, unlinks its enumerated generated files, and removes the dedicated `playground/projects/organization-lab/` workspace only when its fixed marker matches. It preserves `app.log`, top-level playground directories, and any unrecognized files elsewhere. The organization workspace is intentionally disposable; do not store personal files there. Reset never uses `sudo` and never targets system paths.

## Safety boundaries

- Keep lab work under this repository's `playground/` tree.
- Do not place credentials, personal logs, or private data in fixtures.
- Do not manually replace managed fixture paths with symlinks; the scripts stop rather than follow them.
- Reset is intentionally conservative: unknown files are left in place under the regular playground tree. The marker-validated `organization-lab/` workspace is wholly disposable and is removed in full.
- Setup/reset depend on GNU `realpath` for canonical path validation, available on Kali and Ubuntu 22.04.

## Validation

The reproducible Ubuntu GitHub Actions job and its equivalent local Linux commands are documented in [Linux validation](LINUX_VALIDATION.md). The workflow runs the environment verifier, setup twice with a fixture hash comparison, lifecycle/data/content checks, all five stage runners, and the web test/lint/typecheck/build steps. The interactive `more`/`less` key checklist remains a manual Linux terminal check.

Run the content metadata checker with Python 3:

```bash
python3 scripts/validate_content.py
```

Run playground lifecycle checks in a disposable temporary copy:

```bash
bash scripts/test_playground.sh
```

Run the fixture scale and data relationship checks against the committed playground:

```bash
python3 scripts/test_playground_data.py
```

Run every Bash-fenced Stage 01 tutorial and challenge solution in isolated fixture copies:

```bash
python3 scripts/test_stage01_examples.py
```

Stage 02 uses `python3 scripts/test_stage02_examples.py`. It captures pager output, bounds each command to five seconds, runs follow examples with a short `timeout`, and compares deterministic `cat`, `head`, `tail`, `more`, `less`, and `nl` output with the synthetic logs. Stage 03 uses `python3 scripts/test_stage03_examples.py`; it validates search results in isolated fixture copies and checks that the source playground remains unchanged. The Milestone 5 text-processing runner is `python3 scripts/test_stage05_examples.py`; each Bash example and challenge solution runs against disposable fixture copies with a five-second limit, deterministic pipeline results are asserted, and filenames with whitespace and shell punctuation are passed using NUL-delimited `xargs`.

Milestone 5 text-processing examples use `python3 scripts/test_stage05_examples.py`. Milestone 6 system-information examples use `python3 scripts/test_stage06_examples.py`; this runner bounds batch `top`, checks only structural fields from live `free`/`df` data, verifies `du` against fixture byte lengths, and checks timing format without asserting durations. Both runners operate on temporary playground copies and verify that the source playground stays unchanged.

The lifecycle test checks two consecutive setup runs, preservation and missing-file restoration of `app.log`, data volume and relationships, reset followed by setup from another working directory, preservation of an unrelated file, removal and restoration of the organization workspace, rejection of symlinked playground/subdirectory/fixture paths, and safe replacement of a hard-linked fixture. It creates and removes only its own temporary test directory.

## Playground V2 change summary

Before V2, the logs had 5 and 4 lines, the CSVs had 5 employees/transactions and 3 departments, and the Atlas tree contained a few short text/configuration fixtures. V2 expands logs to 300/180 events, datasets to 60/120/8 records, and adds a nested mixed-file project tree while preserving existing fixture paths and reset behavior. Fixed expected outputs in the affected tutorials, challenges, and assessment were updated with the new deterministic totals.
