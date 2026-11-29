---
id: log-inspection
title: "Log Inspection"
type: challenge
stage: 2
difficulty: beginner
summary: "Investigate synthetic application and authentication logs using safe read-only commands."
objectives: ["Inspect log beginnings and endings", "Navigate a log with a pager", "Use line numbers to cite records", "Distinguish synthetic application and authentication events"]
prerequisites: [cat, more, less, head, tail, nl]
starting_files: [playground/logs/app.log, playground/logs/auth.log]
---

# Log Inspection

## Scenario

A teammate reports a delayed service request and asks whether the synthetic authentication log shows related activity. Inspect the repository's two sample logs and prepare a short, line-referenced summary. These files contain fictional records only; do not inspect host authentication logs.

## Task requirements

1. Confirm you are at the repository root with `pwd`, then use `ls -l playground/logs` to identify the available fixtures.
2. Use `head` to inspect the first two application events and `tail` to inspect the latest three.
3. Use `nl -ba playground/logs/app.log` to identify an error line, the latest warning, and the final record's severity.
4. Page through `auth.log` with `less` or `more`; use `nl -ba` to cite the first accepted-key and failed-login records.
5. Use a pipeline such as `cat playground/logs/auth.log | tail -n 2` to inspect the final two records.
6. Report the first error line, latest warning line, final application severity, failed-password count, and first accepted public-key line.

## Constraints

- Read only `playground/logs/app.log` and `playground/logs/auth.log`.
- Do not edit, append to, or redirect output over either file.
- Do not read `/var/log/auth.log`, `/var/log/secure`, or other host logs.
- In an interactive pager, quit with `q`; stop any live follower with Ctrl+C. The supplied logs are static, so no follow mode is required here.

## Progressive hints

<details>
<summary>Hint 1 — inspect the application timeline</summary>

`head -n 2` shows the first events. `tail -n 3` shows the final records. Use `nl -ba` on the full file if you need original line numbers.
</details>

<details>
<summary>Hint 2 — inspect authentication records</summary>

`auth.log` has 180 lines. Number them with `nl -ba`; look for the literal phrases `Failed password` and `Accepted publickey`.
</details>

<details>
<summary>Hint 3 — summarize without changing files</summary>

The first application warning is line 4 and the first error is line 5; the latest warning is line 299 and line 300 is DEBUG. There are 36 failed-password records. The first accepted public key is line 2.
</details>

## Expected result

The first application error says `request timed out` on line 5; the latest warning is line 299, and the last record is DEBUG on line 300. The authentication log has 36 failed-password records and its first accepted-publickey record is line 2. The source files remain unchanged.

## Solution

<details>
<summary>Show solution</summary>

Run from the repository root:

```bash
pwd
ls -l playground/logs
head -n 2 playground/logs/app.log
tail -n 3 playground/logs/app.log
nl -ba playground/logs/app.log
less -F -X playground/logs/auth.log
nl -ba playground/logs/auth.log
cat playground/logs/auth.log | tail -n 2
```

The long file requires pagination in an ordinary terminal. In an interactive session, `less playground/logs/auth.log` lets you search and move around; press `q` to leave. The first failed-password entry is line 1 and the first accepted key is line 2. There are 36 failed-password records. The app error on line 5 is followed by a warning on line 9; the latest warning is line 299, and line 300 is DEBUG.
</details>

## Reset

This challenge is read-only and needs no reset. If another practice task modified generated fixtures, restore them from the repository root with `bash setup/reset-lab.sh --yes && bash setup/setup.sh`.
