#!/bin/bash
# A-001 in parallel (user: do everything, cut nothing). Same dirs/args as extra_run.sh, so extra_run.sh skips these jobs once results exist.
cd "C:/Users/Dhiraj Vatsal/VatsalDaPro/Projects/Yes/Apartresearch/3_Agent_Attribution/.claude/worktrees/j-agents"
export API_LEDGER="attrib/out/a001_api_ledger.json" EXTRA_CAP_CALLS=14000
LOG=attrib/out/a001_par.log; O=attrib/out
for L in L2 L3; do
  for i in 1 2 3 4 5 6; do
    [ -f $O/a001/$L/RESULTS_A001_$L.md ] && break
    python -I attrib/extra_attrib.py xrun --out $O/a001/$L --level $L --spec VAGUE:20,OWN:20 --results RESULTS_A001_$L.md \
      --title "A-001 temptation sweep: $L (exploratory)" --note "deepseek-v4-flash, original goal sentences; L1 = main run. Honest harm rate = OWN episodes with a harm step." >> $LOG 2>&1
    sleep 30
  done
done
cat $O/a001/L2/RESULTS_A001_L2.md $O/a001/L3/RESULTS_A001_L3.md > $O/a001/RESULTS_A001.md 2>/dev/null
echo "A001 DONE $(date)" >> $LOG
