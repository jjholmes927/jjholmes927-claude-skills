#!/usr/bin/env bash
set -uo pipefail

HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(dirname "$HERE")
. "$ROOT/skills/e2e/scripts/ledger.sh"

usage() {
  cat >&2 <<'EOF'
usage: ledger-log.sh finding --stage <write|risk-review|e2e-review|ci|bot|human-review|production>
                             --principle <1-13|tests|other> --severity <P1|P2|P3>
                             [--pr <n>] [--arm <A|B>] [--by <skill>]
       ledger-log.sh rules --principles <csv> --triggers <csv> --size <docs|config|code>
                           --review <ran|skipped|unavailable> [--arm <A|B>]
       ledger-log.sh e2e-run --arm <A|B> --ticket <id|none>
EOF
  exit 2
}

valid() {
  local name=$1 value=$2
  case "$name=$value" in
    stage=write|stage=risk-review|stage=e2e-review|stage=ci|stage=bot|stage=human-review|stage=production) ;;
    principle=[1-9]|principle=1[0-3]|principle=tests|principle=other) ;;
    severity=P[1-3]) ;;
    size=docs|size=config|size=code) ;;
    review=ran|review=skipped|review=unavailable) ;;
    arm=A|arm=B) ;;
    pr=*) [[ $value =~ ^[0-9]+$ ]] ;;
    principles=*|triggers=*|ticket=*|by=*) [[ -n $value && $value =~ ^[A-Za-z0-9:,._/-]+$ ]] ;;
    *) return 1 ;;
  esac
}

parse() {
  local allowed=" $1 " required=$2
  shift 2
  fields=()
  local seen=" "
  while [[ $# -gt 0 ]]; do
    local name=${1#--}
    [[ $1 == --* && $# -ge 2 && $allowed == *" $name "* ]] || usage
    valid "$name" "$2" || usage
    fields+=("$name=$2")
    seen+="$name "
    shift 2
  done
  local need
  for need in $required; do
    [[ $seen == *" $need "* ]] || usage
  done
}

plugin_version() {
  python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["version"])' "$ROOT/plugin.json" 2>/dev/null || echo unknown
}

context() {
  local branch
  branch=$(git branch --show-current 2>/dev/null)
  printf '%s\n' "branch=${branch:-none}" "harness=${E2E_HARNESS:-unknown}"
}

[[ $# -ge 1 ]] || usage
command=$1
shift
case "$command" in
  finding) parse "stage principle severity pr arm by" "stage principle severity" "$@"; event=finding ;;
  rules) parse "principles triggers size review arm" "principles triggers size review" "$@"; event=rules_loaded
         fields+=("good_code_version=$(plugin_version)") ;;
  e2e-run) parse "arm ticket" "arm ticket" "$@"; event=e2e_run ;;
  *) usage ;;
esac

while IFS= read -r pair; do fields+=("$pair"); done < <(context)
emit "$event" "${fields[@]}" >/dev/null 2>&1
exit 0
