#!/bin/bash
set -euo pipefail

# Run solve.py from wherever the solution directory is mounted.
python3 "$(dirname "$0")/solve.py"
