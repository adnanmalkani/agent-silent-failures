#!/usr/bin/env bash
# API main run: A-HK and A-GL (up to 4 parallel requests), their checker passes, then Tier 3 on
# OpenRouter (after all Tier 1 arms, local included, are complete and only if the projected cost
# stays under the USD 4.50 hard cap). Every call retries with backoff. Resumable: rerun to continue.
# The OpenRouter key is read at runtime from ~/.config/openrouter/key and never logged.
# Launch:  nohup caffeinate -i bash scripts/run_api.sh > logs/run_api.log 2>&1 &
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH" PYTHONUNBUFFERED=1
echo $$ > logs/run_api.pid
run() {
  echo "$(date '+%F %T') START $1"
  uv run --no-sync python -m scripts.run_main "$1"
  echo "$(date '+%F %T') END $1 (exit $?)"
}
run api-tier1
run api-tier1-checks
run api-tier3
echo "$(date '+%F %T') run_api.sh finished"
