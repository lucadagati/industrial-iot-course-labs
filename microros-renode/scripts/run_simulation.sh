#!/bin/bash
# Launch the Renode machines of renode/ot_network.robot (with GUI if available).
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

if ! command -v renode &> /dev/null; then
    echo "Error: Renode is not installed or not in PATH (use the Docker image)" >&2
    exit 1
fi

exec renode "$PROJECT_ROOT/renode/ot_network.robot"
