#!/usr/bin/env bash
# E1 blinded progress: count result lines only; never inspect choices or hits.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

read -r total0 total1 < <(.venv/bin/python - <<'PY'
import json
from pathlib import Path
root = Path.cwd()
plan = json.loads((root / 'plan.json').read_text())['runs']
weights = json.loads((root / 'config.json').read_text())['shard_weights']
counts = [0] * len(weights)
for i in range(len(plan)):
    pos = i % sum(weights)
    for shard, weight in enumerate(weights):
        if pos < weight:
            counts[shard] += 1
            break
        pos -= weight
print(*counts)
PY
)

count() {
    if [[ -f "results/results_shard$1.jsonl" ]]; then
        wc -l < "results/results_shard$1.jsonl"
    else
        printf '0\n'
    fi
}
done0=$(count 0)
done1=$(count 1)
printf 'Shard 0: %d/%d complete\n' "$done0" "$total0"
printf 'Shard 1: %d/%d complete\n' "$done1" "$total1"
printf 'Total:   %d/%d complete\n' "$((done0 + done1))" "$((total0 + total1))"
