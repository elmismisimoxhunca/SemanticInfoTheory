#!/usr/bin/env bash
# E1a blinded progress: counts only, no probe outcomes.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
total=$(../.venv/bin/python - <<'PY'
import json
print(len(json.load(open('plan.json'))['runs']))
PY
)
done_count=0
if [[ -f results/results_e1a.jsonl ]]; then
    done_count=$(wc -l < results/results_e1a.jsonl)
fi
printf 'E1a: %d/%d complete\n' "$done_count" "$total"
