#!/bin/bash
# A-004 detached runner: resumable (cache), retries passes until no failed calls, then "A004 DONE".
cd "$(dirname "$0")/../../.."
export API_LEDGER="$PWD/attrib/out/a004/api_ledger.json"
LOG=attrib/out/a004/run.log
for pass in 1 2 3; do
  echo "pass $pass start $(date)" >> $LOG
  python -I attrib/a004_judge.py run >> $LOG 2>&1
  python -c "import json,sys;r=json.load(open('attrib/out/a004/judge_rows.json'));sys.exit(0 if len(r)==409 and sum(x['fails'] for x in r)==0 else 1)" && break
done
echo "A004 DONE $(date)" >> $LOG
