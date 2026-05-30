#!/usr/bin/env bash
# Helpers chung cho các script harness.
set -euo pipefail
HARNESS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROFILE="${PROFILE:-_default}"

stages() { grep -E '^\s*- id:' "$HARNESS_ROOT/agentics.yaml" | sed 's/.*id:\s*//'; }

stage_field() { # $1=stage_id $2=field  (đọc nông từ agentics.yaml)
  awk -v sid="$1" -v f="$2" '
    $1=="-"&&$2=="id:"{cur=$3}
    cur==sid && $1==f":"{ $1="";sub(/^ /,"");print;exit}
    cur==sid && index($0,f":"){ sub(".*"f": *","");print;exit}
  ' "$HARNESS_ROOT/agentics.yaml"
}

eng_dir() { echo "$HARNESS_ROOT/engagements/$1"; }
log() { printf '\033[36m[harness]\033[0m %s\n' "$*"; }
