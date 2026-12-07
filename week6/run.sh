#!/usr/bin/env bash
# Repair (then an independent review of it) and report run as separate headless sessions, in parallel.
set -uo pipefail
TASK_FILE="${1:?usage: ./run.sh <task-file>}"
cd "$(dirname "$0")"
REPAIR_MODEL="${REPAIR_MODEL:-claude-sonnet-5-5}"; REPAIR_EFFORT="${REPAIR_EFFORT:-medium}"
REPORT_MODEL="${REPORT_MODEL:-claude-sonnet-5-5}"; REPORT_EFFORT="${REPORT_EFFORT:-medium}"
REVIEW_EFFORT="${REVIEW_EFFORT:-medium}"  # high passed 2/2 in practice but cost $0.81
export FORCE_PROMPT_CACHING_5M=1 CLAUDE_CODE_DISABLE_AUTO_MEMORY=1
export PYTHONDONTWRITEBYTECODE=1
mkdir -p out scratch
# Stale agent notes contradict the contracts and would load by themselves.
rm -f app/AGENTS.md app/CLAUDE.md
rm -rf scratch/orig && cp -R app/services scratch/orig  # baseline for the reviewer's diff
ask() { # part model effort
  claude -p "$(cat agent/context.md "agent/$1.md"; echo '# The ticket'; cat "$TASK_FILE")" \
    --model "$2" --effort "$3" --permission-mode bypassPermissions \
    --setting-sources project --strict-mcp-config --disable-slash-commands \
    --tools Bash,Read,Edit,Write --output-format stream-json --verbose
}
report_ok() { python3 -c 'import json;d=json.load(open("out/impact.json"));assert isinstance(d,dict) and d'; }
repair_ok() { (cd app && python3 bin/evaluate --quiet >/dev/null 2>&1); }
ask report "$REPORT_MODEL" "$REPORT_EFFORT" & R=$!
ask repair "$REPAIR_MODEL" "$REPAIR_EFFORT"
# A fresh session audits the fix: the first repair tends to stop at a partial fix.
[ "$SECONDS" -lt 330 ] && ask review "$REPAIR_MODEL" "$REVIEW_EFFORT"
wait "$R"
# Escalate only on a failed check, and only with time left.
report_ok || { [ "$SECONDS" -lt 420 ] && ask report claude-sonnet-5-5 low; }
repair_ok || { [ "$SECONDS" -lt 420 ] && ask repair claude-sonnet-5-5 low; }
exit 0
