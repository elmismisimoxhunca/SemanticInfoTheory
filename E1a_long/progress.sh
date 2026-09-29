#!/usr/bin/env bash
# E1a-long blinded progress: counts only, no probe outcomes.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
done_count=0
if [[ -f results/results.jsonl ]]; then
    done_count=$(wc -l < results/results.jsonl)
fi
printf 'E1a-long: %d/9 complete\n' "$done_count"
