#!/bin/bash
set -u

out_dir="${HARBOR_VERIFIER_DIR:-/logs/verifier}"
mkdir -p "$out_dir"

pytest /tests/test_outputs.py -rA --ctrf "${out_dir}/ctrf.json"

status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > "${out_dir}/reward.txt"
else
  echo 0 > "${out_dir}/reward.txt"
fi
