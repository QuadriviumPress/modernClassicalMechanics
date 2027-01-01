#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export MYST_PRINT=full
exec bash node_modules/@quadriviumpress/myst-tools/build-exports.sh --notebook "$@"
