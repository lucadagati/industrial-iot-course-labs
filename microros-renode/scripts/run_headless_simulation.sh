#!/bin/bash
# Launch the Renode machines of renode/ot_network.robot in console (headless) mode.
# No firmware is loaded: see README "Limitations".
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

if ! command -v renode &> /dev/null; then
    echo "Error: Renode is not installed or not in PATH (use the Docker image)" >&2
    exit 1
fi

exec renode --console --disable-xwt -e "s @$PROJECT_ROOT/renode/ot_network.robot"
