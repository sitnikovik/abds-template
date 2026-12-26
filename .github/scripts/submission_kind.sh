#!/bin/bash
set -e

# Detect submission kind from .termrc and .labrc files
# .termrc (term work) has priority over .labrc (lab work)
# Usage: ./submission_kind.sh
# Outputs: submission kind to stdout ("term" or "lab")
# Exit codes: 0 - success, 1 - error

TERMRC_FILE=".termrc"
LABRC_FILE=".labrc"

# Check if .termrc exists: term work has priority over lab work
if [ -f "$TERMRC_FILE" ]; then
    # Read TERM value
    TERM=$(grep -E '^TERM=' "$TERMRC_FILE" | cut -d'=' -f2 | tr -d ' ')

    # Check if TERM variable exists
    if [ -z "$TERM" ]; then
        echo "❌ Error: TERM variable not found in $TERMRC_FILE" >&2
        echo "Add to $TERMRC_FILE: TERM=logging" >&2
        exit 1
    fi

    # Validate TERM value (only the logging term work is supported)
    if [ "$TERM" != "logging" ]; then
        echo "❌ Error: only TERM=logging is supported" >&2
        echo "Current value: TERM=$TERM" >&2
        echo "Fix $TERMRC_FILE: echo 'TERM=logging' > $TERMRC_FILE" >&2
        exit 1
    fi

    # Success - output submission kind
    echo "✅ Running checks for term $TERM" >&2
    echo "term"
elif [ -f "$LABRC_FILE" ]; then
    # Fall back to lab work and validate the lab number as before,
    # lab_number.sh prints its own messages
    .github/scripts/lab_number.sh > /dev/null
    echo "lab"
else
    # Neither .termrc nor .labrc found
    echo "❌ Error: neither $TERMRC_FILE nor $LABRC_FILE found!" >&2
    echo "For labs create $LABRC_FILE: echo 'LAB=1' > $LABRC_FILE" >&2
    echo "For the term work create $TERMRC_FILE: echo 'TERM=logging' > $TERMRC_FILE" >&2
    exit 1
fi
