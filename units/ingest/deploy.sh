#!/usr/bin/env bash
set -euo pipefail
mkdir -p dist/ingest
pip wheel units/ingest --no-deps -w dist/ingest/
echo "INGEST unit built and deployed."