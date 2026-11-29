# Playground V2 command coverage

This matrix maps all 31 course commands to the committed fixtures actually used by their Detailed and Revision guides, stage READMEs, and challenges. `—` means the command's core purpose does not require a practice fixture; any local file examples still use the listed playground paths.

| Command | Required fixtures | Practical use cases and related content |
|---|---|---|
| `ls` | `playground/projects/organization-lab/`; `playground/projects/atlas/` | Inspect hidden files, nested folders, extensions, and names with spaces; Directory Organization challenge. |
| `pwd` | Working directory `playground/projects/organization-lab/` | Confirm current location and safe relative paths; Stage 01 exercises. |
| `cd` | Nested organization-lab and Atlas directories | Move into and out of nested paths; Stage 01 exercises. |
| `mkdir` | Organization-lab disposable workspace | Create nested work/report folders; Directory Organization challenge. |
| `cp` | `inbox/quarterly report.txt`, `inbox/launch-checklist.txt` | Quote and copy spaced names into a disposable work tree. |
| `mv` | Organization-lab `work/` and inbox samples | Rename and organize copies without changing source files. |
| `rm` | Disposable files created under organization-lab `work/` | Inspect a precise target before deleting; no fixture deletion is practiced. |
| `cat` | `playground/projects/atlas/config/app.conf`; logs for pipeline examples | Read short configuration-like text and connect stdout to another command. |
| `more` | `playground/logs/app.log` (300 lines), `auth.log` (180 lines) | Forward paging, starting at a selected line, and searching in paged logs. |
| `less` | Same long logs | Forward/backward navigation, search, line numbers, and jumping to the end. |
| `head` | Same long logs and CSV datasets | Preview first records and compare output subsets. |
| `tail` | Same long logs and CSV datasets | Inspect recent events, skip CSV headers, and bounded follow behavior. |
| `nl` | Both long logs | Add display-only line numbers and cite records without modifying files. |
| `which` | — | Resolve an installed command through the learner's PATH; uses host command metadata. |
| `whereis` | — | Locate standard executable/manual paths; uses host installation metadata. |
| `find` | `playground/projects/atlas/`, `organization-lab/`, `logs/`, and `data/` | Search by name, type, extension, depth, size, age, and unusual filename; Critical Resource Discovery. |
| `grep` | `app.log`, `auth.log`, `app.conf`, and other text fixtures | Filter levels, errors, auth events, and literal strings; Log Triage and Needle in the Haystack. |
| `wc` | Logs, CSVs, and `atlas/src/tasks.txt` | Count lines, words, bytes, and filtered records; Word Count and Sorting. |
| `cut` | Employee and transaction CSVs; structured logs | Extract simple comma-delimited fields; skip headers before counting. |
| `sort` | Log fields and employee/transaction CSVs | Sort fields and numeric amounts, establish deterministic grouping order. |
| `uniq` | Sorted employee departments, transaction statuses, and log fields | Count repeated adjacent values and summarize levels/statuses. |
| `tr` | CSV record lines and simple text streams | Translate separators or character classes; sample line uses a synthetic employee-linked transaction. |
| `diff` | `atlas/src/README.txt`, project notes/config copies, or learner-created scratch files | Compare text versions; source fixtures remain read-only. |
| `join` | `employees.csv` and `departments.csv` | Join all 60 employee rows to one of 8 department records by department name after sorting. |
| `xargs` | Nested project files, `.txt` names with spaces, and NUL-delimited `find` output | Build safe batched read-only commands; Stage 04 tests also use a shell-punctuation filename. |
| `awk` | Logs plus all three CSV datasets | Filter, count, group, and calculate; complete transaction total is 4908.21. Simple `-F,` examples do not parse full CSV quoting rules. |
| `top` | — | Inspect a live host process snapshot; values vary and no fixture is required. |
| `free` | — | Inspect live host memory; values vary and no fixture is required. |
| `df` | — (path argument can be `.` or `playground/`) | Report filesystem capacity for the filesystem containing the selected path; this is host state. |
| `du` | `playground/` and `playground/projects/atlas/` | Compare directory/file usage and stable apparent bytes for unchanged fixtures. |
| `time` | Read-only fixture commands such as `grep` or `du` | Observe command duration without expecting fixed measurements; the command itself needs no added fixture. |

## Challenge and assessment dependencies

- [Directory Organization](../content/challenges/directory-organization.md) uses the marked `organization-lab/` inbox/reference tree, including a hidden file and a report name with spaces.
- [Log Inspection](../content/challenges/log-inspection.md) uses both long logs; it cites the first app error (line 5), latest warning (line 299), final DEBUG line (300), first accepted key (auth line 2), and 36 failed-password records.
- [Critical Resource Discovery](../content/challenges/critical-resource-discovery.md) searches the Atlas mixed-extension tree, both logs, CSVs, and the spaced report name; size-result order is deliberately unspecified.
- [Log Triage](../content/challenges/log-triage.md) expects 60 WARN, 30 ERROR, and 210 non-DEBUG app events.
- [Needle in the Haystack](../content/challenges/needle-in-the-haystack.md) searches both logs and expects 60 WARN, 30 ERROR, and 36 case-insensitive failed-auth matches.
- [Word Count and Sorting](../content/challenges/word-count-and-sorting.md) uses 60 employee and 120 transaction rows, eight department values, four status values, a zero amount, and a complete amount total of 4908.21.
- [Processing Employees Data](../content/challenges/processing-employees-data.md) checks the 60 employee-to-department relationships, 52 active employees, and transaction total/employee references.
- [Integrated Pipeline Challenge](../content/challenges/integrated-text-pipeline.md) combines level counts, auth count, employee grouping/join, transaction aggregation, log discovery, and safe NUL-delimited file handling.
- [Disk Usage Detective](../content/challenges/disk-usage-detective.md) measures the expanded playground and Atlas tree; file apparent-byte totals remain stable while filesystem capacity and allocated blocks vary.
- The [final assessment](../content/assessments/final-assessment.json) reflects the 36 authentication matches, 52 active employees, 4908.21 completed transaction total, and both project configuration files. It retains its current task scoring.

## Fixture inventory

Approximate file sizes are current UTF-8 byte counts; records are newline-delimited. Directories and placeholder `.gitkeep` files are included to preserve the existing repository structure.

| Relative path | Type / size / records | Data structure and purpose | Consumers / sufficiency |
|---|---|---|---|
| `playground/backups/.gitkeep`, `playground/data/.gitkeep`, `playground/logs/.gitkeep`, `playground/projects/.gitkeep` | Empty placeholders; 0 B | Keep the four existing top-level practice directories in the repository. | Setup/reset contract; no command example consumes the placeholder bytes. |
| `playground/logs/app.log` | Log; ~28.3 KB; 300 events | ISO UTC timestamp, level, service, component, request ID, message; 120 INFO, 90 DEBUG, 60 WARN, 30 ERROR over three dates. | Stage 02, Stage 04, log challenges, assessment; sufficient for paging, search, grouping, and pipelines. Preserved by setup/reset. |
| `playground/logs/auth.log` | Log; ~18.3 KB; 180 events | ISO UTC timestamp, host, synthetic sshd/sudo event, fictional name/IP; 36 failed-password, 54 accepted-key, 18 invalid-user, 72 local-command records over three dates. | Stage 02/04, log challenges, assessment; sufficient for paging, patterns, field extraction, and frequency counts. |
| `playground/data/departments.csv` | CSV; 196 B; 8 records + header | Department ID, department name, manager employee ID. | `join`, `awk`, challenges, assessment; each manager ID resolves to an employee. |
| `playground/data/employees.csv` | CSV; ~3.5 KB; 60 records + header | Employee ID, name, department name, role, status, department ID. Names/departments repeat intentionally; 52 active, 8 inactive. | `cut`, `sort`, `uniq`, `join`, `awk`, challenges; all department IDs/names resolve. |
| `playground/data/transactions.csv` | CSV; ~5.8 KB; 120 records + header | Transaction ID, employee ID, item, quantity, amount, status, date, optional note. Includes 30 dates, repeated groups, blank notes, and a zero amount. | `cut`, `sort`, `uniq`, `awk`, employee-key relationship checks; all employee IDs resolve. |
| `playground/projects/atlas/README.md` | Markdown; 6 lines | Project-tree index and directory descriptions. | `cat`, `find`, `grep`, `diff`; suitable as short readable text. |
| `playground/projects/atlas/.project-index` | Hidden text; 1 line | Hidden-file discovery sample. | `ls -a`, `find`; sufficient. |
| `playground/projects/atlas/src/README.txt` | Text; 5 lines | Small synthetic build/status note. | `cat`, `grep`, `diff`; sufficient. |
| `playground/projects/atlas/src/tasks.txt` | Text; 3 lines | Short task list. | `wc -w`, `cat`, `diff`; sufficient for short-file contrast. |
| `playground/projects/atlas/src/health-check.sh` | Shell-text; 3 lines | Harmless, non-secret source-like sample; not run as a service. | `find` by extension/type, `grep`, `cat`; sufficient for discovery. |
| `playground/projects/atlas/config/app.conf` | Config-like text; 4 lines | Synthetic app settings and reserved `.invalid` endpoint. | `cat`, `find`, `grep`; sufficient. |
| `playground/projects/atlas/config/staging.conf` | Config-like text; 4 lines | Second environment's distinct log level/retry setting. | `find`, `diff`, `grep`, extension searches; sufficient. |
| `playground/projects/atlas/docs/README.md` | Markdown; 2 lines | Release/docs folder guide. | `find`, `ls`, extension searches; sufficient. |
| `playground/projects/atlas/docs/release notes.txt`, `release notes 1.1.txt` | Text with spaces; 4 lines each | Current (1.2.0 staged) and prior (1.1.0 released) synthetic release notes. | `diff`, `find`, `xargs -0`, quoted paths; sufficient for version comparison. |
| `playground/projects/atlas/backups/app.conf.bak` | Backup-like text; 4 lines | Older harmless settings for comparison/search. | `find`, `diff`, `grep`; sufficient. |
| `playground/projects/atlas/archive/.gitkeep` | Placeholder; 1 line | Keeps a reserved archive directory present in Git. | `find -type d`, directory organization; it is intentionally an otherwise unused destination. |
| `playground/backups/atlas-backup-note.txt` | Text; 4 lines | Existing backup note retained. | `find`, `cat`, `grep`, `diff`; sufficient. |
| `playground/projects/organization-lab/inbox/quarterly report.txt` | Text with spaces; 4 lines | Existing report starter for safe copy/rename tasks. | Stage 01, Stage 03/04 `find`/`xargs`, challenges; sufficient. |
| `playground/projects/organization-lab/inbox/launch-checklist.txt` | Text; 3 lines | Existing copy/move/remove starter. | Stage 01 exercises and tests; sufficient. |
| `playground/projects/organization-lab/inbox/.draft-note` | Hidden text; 1 line | Existing hidden-file sample. | `ls -a`, `find`; sufficient. |
| `playground/projects/organization-lab/reference/README.txt` | Text; 2 lines | Workspace reset instructions. | Stage 01 path navigation; sufficient. |
| `playground/projects/organization-lab/.linux-labs-reset-marker` | Marker; 1 line | Fixed marker required before setup/reset replaces this disposable workspace. | Setup/reset safety; not learner data. |

`organization-lab` also contains a marker file and is resettable as a disposable tree. Tests create temporary nested files inside it to exercise modification-time predicates and unusual filenames; these are test-created, not committed fixtures.

## V2 data generation

`setup/generate_fixtures.py` creates fixed synthetic records from integer loops and a fixed UTC start date. It uses no random numbers, current timestamps, external data, or network. It writes named files only below the canonical repository `playground/` directory by creating a temporary file next to each destination and atomically replacing that fixture. A regular existing `app.log` is preserved; if missing, the same deterministic 300-event sample is restored. Rerunning setup yields identical bytes for generated fixtures.

The CSVs intentionally remain simple comma-separated text with no quoted embedded commas/newlines. The text-processing lessons preserve this limitation; use a CSV-aware parser for general CSV data.

## Setup, reset, and safety

- `bash setup/setup.sh` resolves paths from the script location, validates managed directories and the organization workspace marker, and invokes the deterministic generator. It requires Python 3 in addition to the GNU/Linux tools.
- `bash setup/reset-lab.sh [--yes]` removes only enumerated generated files and the marker-validated `organization-lab/` tree. It preserves `app.log`, top-level directories, unknown files, and any non-empty Atlas directory after removing known generated files.
- Both scripts refuse symlinked managed boundaries/files. Atomic replacement prevents writing through a hard link. No `sudo` is used. Runtime fixture writes remain under `playground/`.
- `organization-lab/` is disposable. Keep practice outputs there and do not store personal files in it.

## Playground V2 change summary

Before V2, the logs had 5 and 4 lines; CSVs held 5 employee, 5 transaction, and 3 department data rows; Atlas had only a handful of short text/configuration fixtures. V2 expands them to 300/180 log records, 60/120/8 dataset records, and a nested mixed-extension project tree. Existing fixture paths and the app.log preservation contract remain intact. `docs/COMMAND_COVERAGE.md` contains the full 31-command map and inventory.

## Adding fixtures safely

1. Add only synthetic records with a clear lesson or challenge use.
2. Extend `setup/generate_fixtures.py` with fixed data and a specific relative path; never derive fixture bytes from random values, the current time, production data, or the network.
3. Validate path parents and add each generated file to the explicit reset list in `setup/reset-lab.sh`. Preserve `app.log` and the marker-validated `organization-lab/` behavior.
4. Update `scripts/test_playground_data.py`, the lifecycle regression, the fixture inventory, and `docs/COMMAND_COVERAGE.md`.
5. Search all guides, challenges, cheat sheets, assessment prompts/answers, and examples for affected paths/counts; execute their Bash examples in isolated fixture copies on Linux.

## Validation

Run `python3 scripts/test_playground_data.py`, `bash scripts/test_playground.sh`, and the six stage runners listed in this document. The lifecycle suite checks deterministic reruns, `app.log` preservation/restoration, reset scope, symlink/hardlink defenses, and outside-file preservation. Stage 02 confirms that logs exceed 250/150 lines and that head/tail/pager output matches the committed fixtures. Stage 04 validates dataset calculations, relationships, joins, and NUL-safe `xargs` use.
