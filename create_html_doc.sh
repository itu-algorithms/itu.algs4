#!/usr/bin/env bash
set -eu

cd "$(dirname "$0")"
exec uv run --locked --no-dev --group docs sphinx-build -b html docs DOC
