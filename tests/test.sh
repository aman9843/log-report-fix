#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

pytest \
  /tests/test_outputs.py \
  --json-report \
  --json-report-file=/logs/verifier/ctrf.json

STATUS=$?

if [ $STATUS -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit $STATUS