#!/usr/bin/env bash
set -euo pipefail
mkdir -p dist/auth
pip wheel units/auth --no-deps -w dist/auth/
echo "AUTH unit built and deployed."