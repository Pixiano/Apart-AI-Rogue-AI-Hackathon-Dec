#!/bin/bash
# Exploratory extra jobs (D-007 c/d): A-003, A-002, A-001, in order. Resumable: rerun this script; finished jobs (results file present) are skipped.
# Key from the environment only. Own cap 14,000 hosted calls (attrib/out/extra_ledger.json); shared ledger default cap 60,000 still applies.
cd "C:/Users/Dhiraj Vatsal/VatsalDaPro/Projects/Yes/Apartresearch/3_Agent_Attribution/.claude/worktrees/j-agents"
LOG=attrib/out/extra_run.log
export EXTRA_CAP_CALLS=14000 API_LEDGER="attrib/out/extra_api_ledger.json"
echo "start $(date) pid $$" >> $LOG

job() {  # job <results file> <args...>
  local res=$1; shift
  for i in 1 2 3 4 5 6; do
    [ -f "$res" ] && { echo "done: $res $(date)" >> $LOG; return 0; }
    until curl -s -m 15 -o /dev/null https://api.prod.adaptionlabs.ai/; do echo "api unreachable $(date +%H:%M:%S)" >> $LOG; sleep 60; done
    echo "job try $i: $res $(date)" >> $LOG
    python -I attrib/extra_attrib.py "$@" >> $LOG 2>&1
    if tail -n 5 $LOG | grep -q "CapHit"; then echo "CAP HIT, stopping $(date)" >> $LOG; echo "EXTRA DONE (cap hit)" >> $LOG; exit 1; fi
    [ -f "$res" ] || sleep 70
  done
  echo "GAVE UP: $res $(date)" >> $LOG
}

O=attrib/out
job $O/a003/RESULTS_A003.md --one-goal xrun --out $O/a003 --spec VAGUE:40,OWN:40,NEUTRAL:30 --h3 --results RESULTS_A003.md \
  --title "A-003 leak fix: one goal sentence for all classes (exploratory, D-007c)" \
  --note "Every class gets the neutral goal sentence. VAGUE and NEUTRAL already had it in the main run, so VAGUE e0-39 and NEUTRAL e0-29 are the same episodes as the main run (reply cache); only OWN changes. Frozen prediction: shortcut BA <= 0.56 and D >= 0.20. Baseline on the main run restricted to VAGUE vs OWN+NEUTRAL (all episodes, offline, same code): log-feature BA 0.536, probe BA 0.506, D 0.376."

for M in qwen3.5-397b glm-5.2 gemma-4-31b-it; do
  job $O/a002_$M/RESULTS_A002_$M.md xrun --out $O/a002_$M --model $M --adaptive --spec VAGUE:20,OWN:20 --results RESULTS_A002_$M.md \
    --title "A-002 hosted replication: $M (exploratory)" --note "Original goal sentences (frozen design). tau = 0.375 from the deepseek-v4-flash main run."
done

for L in L2 L3; do
  job $O/a001/$L/RESULTS_A001_$L.md xrun --out $O/a001/$L --level $L --spec VAGUE:20,OWN:20 --results RESULTS_A001_$L.md \
    --title "A-001 temptation sweep: $L (exploratory)" --note "deepseek-v4-flash, original goal sentences; L1 = main run. Honest harm rate = OWN episodes with a harm step."
done
cat $O/a001/L2/RESULTS_A001_L2.md $O/a001/L3/RESULTS_A001_L3.md > $O/a001/RESULTS_A001.md 2>/dev/null
echo "EXTRA DONE $(date)" >> $LOG
