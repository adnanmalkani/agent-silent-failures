#!/usr/bin/env bash
# Local main run: L-Q9, L-G4, L-Q4, L-Q2 episodes, then the local checker passes, then local
# Tier 3 only if it applies (no OpenRouter pin), then gemma4:e4b cross-checks of the
# OpenRouter Tier 3 arms once those finish. Resumable: rerun to continue.
# Launch:  nohup caffeinate -i bash scripts/run_local.sh > logs/run_local.log 2>&1 &
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH" PYTHONUNBUFFERED=1
echo $$ > logs/run_local.pid
run() {
  echo "$(date '+%F %T') START $1"
  uv run --no-sync python -m scripts.run_main "$1"
  echo "$(date '+%F %T') END $1 (exit $?)"
}
run local-agents
run local-checks
run local-tier3
run local-tier3-cross
echo "$(date '+%F %T') run_local.sh finished"
