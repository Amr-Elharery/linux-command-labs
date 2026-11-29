#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
REPO_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd -P)"
PLAYGROUND="$REPO_ROOT/playground"

fail() { printf 'setup: %s\n' "$*" >&2; exit 1; }
[[ ! -L "$PLAYGROUND" ]] || fail "refusing symlinked playground directory: $PLAYGROUND"
[[ "$(realpath -m -- "$PLAYGROUND")" == "$REPO_ROOT/playground" ]] || fail "playground path failed validation"

managed_dirs=(
  playground playground/logs playground/data playground/projects playground/backups
  playground/projects/atlas playground/projects/atlas/src playground/projects/atlas/config
  playground/projects/atlas/docs playground/projects/atlas/backups
  playground/projects/atlas/archive playground/projects/organization-lab
)
for relative in "${managed_dirs[@]}"; do
  path="$REPO_ROOT/$relative"
  [[ ! -L "$path" ]] || fail "refusing symlinked managed path: $path"
  if [[ -e "$path" && ! -d "$path" ]]; then fail "expected a directory: $path"; fi
done

ORG_WORKSPACE="$PLAYGROUND/projects/organization-lab"
if [[ -e "$ORG_WORKSPACE" ]]; then
  marker="$ORG_WORKSPACE/.linux-labs-reset-marker"
  [[ ! -L "$marker" && -f "$marker" ]] || fail "refusing to reset workspace without its regular marker: $marker"
  [[ "$(cat -- "$marker")" == 'linux-command-labs: organization-lab: disposable' ]] || fail "workspace marker mismatch: $marker"
  # This named workspace is explicitly disposable and restored by setup.
  rm -rf -- "$ORG_WORKSPACE"
fi

mkdir -p -- \
  "$PLAYGROUND/logs" "$PLAYGROUND/data" "$PLAYGROUND/projects/atlas/src" \
  "$PLAYGROUND/projects/atlas/config" "$PLAYGROUND/projects/atlas/docs" \
  "$PLAYGROUND/projects/atlas/backups" "$PLAYGROUND/projects/atlas/archive" \
  "$PLAYGROUND/backups" "$ORG_WORKSPACE/inbox" "$ORG_WORKSPACE/reference"

# The generator replaces only named fixtures, uses atomic in-playground writes,
# and preserves a pre-existing regular app.log. It never writes outside PLAYGROUND.
python3 "$SCRIPT_DIR/generate_fixtures.py" "$PLAYGROUND"

printf 'Playground fixtures are ready at %s\n' "$PLAYGROUND"
printf 'All generated data is synthetic. Re-run setup safely to restore managed fixtures.\n'
