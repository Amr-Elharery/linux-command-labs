---
id: grep
title: "grep"
type: command
stage: 4
category: text-processing
mode: revision
difficulty: beginner
summary: "Search lines of text for fixed strings or regular-expression patterns."
tags: [search, logs, regular-expressions]
related: [wc, awk, find]
---
# `grep` — Revision

> Search lines of text for fixed strings or regular-expression patterns.

**Syntax:** `grep [OPTIONS] PATTERN [FILE...]`

**Useful options:** `-i` ignores case; `-n` numbers matches; `-v` inverts selection; `-c` counts; `-F` treats the pattern literally; `-r` searches a scoped tree; `-E` enables extended regular expressions.

**Remember:** A pattern is interpreted as a basic regular expression (BRE) by default. `.` matches one character, `^` anchors a line start, `$` anchors its end, and `*` repeats the preceding expression. Quote patterns so the shell passes them intact. `-E` enables the more readable extended syntax such as `WARN|ERROR`. Recursive searches should name a bounded playground directory and can use `--include` to restrict file types.

## Examples

```bash
grep -n 'ERROR' playground/logs/app.log
```

5:2025-03-08T08:32:00Z ERROR service=search component=scheduler request=req-00005 request timed out

```bash
grep -i -E 'warn|error' playground/logs/app.log
```

```text
2025-03-08T08:24:00Z WARN service=worker component=database request=req-00004 slow response observed
2025-03-08T08:32:00Z ERROR service=search component=scheduler request=req-00005 request timed out
2025-03-08T09:04:00Z WARN service=worker component=database request=req-00009 cache refresh delayed
```

```bash
grep -Rni --include='*.log' 'failed password' playground/logs
```

Finds synthetic failed-login records in auth.log.

```bash
grep -c 'ERROR' playground/logs/app.log
```

Prints `30` for this fixture.

## Quick recall

1. What does grep status 1 mean?
2. How do `-F` and `-E` change pattern interpretation?
3. Why quote a pattern containing shell metacharacters?

## Pipeline reminder

Quote patterns and paths as needed. A pipe sends stdout to the next command's stdin; redirection writes to files. Check exit status 1 for the normal no-match case. Grep filters lines; it does not parse CSV columns.

[Read the Detailed guide](./grep.detailed.md).
