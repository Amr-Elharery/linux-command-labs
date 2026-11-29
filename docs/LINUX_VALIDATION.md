# Automated Linux validation

The GitHub Actions workflow at `.github/workflows/linux-validation.yml` runs on `ubuntu-latest` for pushes, pull requests, and manual dispatches. It uses Python 3.12 and Node.js 22; the latter meets the web app's `node >=20.9.0` engine requirement. Web dependencies are installed with `npm ci` from the committed `apps/web/package-lock.json`.

## What CI checks

The job verifies the required Linux commands, initializes the playground, captures fixture hashes, runs setup again, and compares the hashes to check deterministic/idempotent generated content. It then runs the lifecycle/safety suite, data-quality checks, content validator, all five stage example runners, and the web test/lint/typecheck/build commands. Steps use GitHub Actions' default fail-fast behavior: any nonzero required command fails the job and subsequent steps do not run.

The stage runner filenames reflect the repository's historical numbering: Stage 04 is `scripts/test_stage05_examples.py`, and Stage 05 is `scripts/test_stage06_examples.py`.

The job runs only in the disposable GitHub Actions checkout. It has read-only repository permissions, does not install or invoke `sudo`, does not upload secrets or artifacts, and does not publish or deploy the app. Setup and lifecycle scripts themselves remain responsible for restricting fixture writes and reset behavior to the playground.

Linux script dependencies are Bash and Python's standard library; `setup/verify-environment.sh` checks the required shell commands, including the GNU/Linux file, text-processing, pager, search, system-information, `realpath`, `mktemp`, and `timeout` tools. The lifecycle suite also uses standard Ubuntu utilities such as `sha256sum`, `cmp`, `ln`, and `rmdir`. The web app requires Node.js `>=20.9.0`; CI pins the supported Node 22 line and uses the lockfile's npm dependency tree.

## Run the same checks locally on Linux

From the repository root, use a Linux terminal with the commands reported by `setup/verify-environment.sh` and Python 3 available:

```bash
bash setup/verify-environment.sh
bash setup/setup.sh
find playground -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > /tmp/playground-first.sha256
bash setup/setup.sh
find playground -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > /tmp/playground-second.sha256
diff -u /tmp/playground-first.sha256 /tmp/playground-second.sha256
bash scripts/test_playground.sh
python3 scripts/test_playground_data.py
python3 scripts/validate_content.py
python3 scripts/test_stage01_examples.py
python3 scripts/test_stage02_examples.py
python3 scripts/test_stage03_examples.py
python3 scripts/test_stage05_examples.py
python3 scripts/test_stage06_examples.py
cd apps/web
npm ci
npm test
npm run lint
npm run typecheck
npm run build
```

Do not interpret a WindowsApps Python/Bash alias failure or an inaccessible WSL instance as a Linux test result. Each command above must exit successfully in Linux.

## Interpreting failures

- `verify-environment.sh` reports missing executables before the labs run; use a supported Ubuntu/Kali environment with the listed commands installed.
- Setup or hash comparison failures indicate fixture generation, preservation, or idempotency issues. `test_playground.sh` reports lifecycle, reset-scope, unrelated-file, symlink, and hardlink failures.
- `test_playground_data.py` reports fixture counts, schema/relationship, repeated-value, edge-case, or total mismatches. `validate_content.py` reports bad metadata, missing challenge fixtures, broken links, or incomplete stage/cheat-sheet coverage.
- A stage runner reports the failing content page and Bash block (or its fixture assertion). The workflow stops at that failure.
- `npm ci` failures indicate a lockfile/install or runtime problem. Test, lint, and typecheck failures report application issues. Build failures prevent confirming the generated app routes.

## Manual interactive pager check

Automated runners capture pager output and therefore do not prove interactive key behavior. In an interactive Linux terminal at the repository root, verify these separately after setup:

1. Run `more playground/logs/app.log`. Press Space to move forward one page, Enter to advance one line, then `q` to exit.
2. Run `less playground/logs/app.log`. Press Space to move forward, Enter to advance one line, type `/ERROR` and press Enter to search, press `n` for the next match, then `q` to exit.

Record this manual check separately from the GitHub Actions result. CI cannot perform it.
