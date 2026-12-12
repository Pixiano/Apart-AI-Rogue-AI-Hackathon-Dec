#!/bin/bash
# restart the resumable grid after a crash (max 8 tries); stops on completion or cap hit. Key comes from the environment only.
cd "C:/Users/Dhiraj Vatsal/VatsalDaPro/Projects/Yes/Apartresearch/3_Agent_Attribution/.claude/worktrees/j-agents"
export ATTRIB_CAP_CALLS=62400   # ledger was 2398 before this run: 2398 + 60000
export ATTRIB_GEN_DEADLINE=$(date -d "2026-12-12 08:10" +%s)
for i in 1 2 3 4 5 6 7 8; do
  until curl -s -m 15 -o /dev/null https://api.prod.adaptionlabs.ai/; do echo "api unreachable $(date +%H:%M:%S)" >> attrib/out/main/run.log; sleep 60; done
  python -I attrib/replay_attrib.py run --out attrib/out/main --level L1 --rate 42 --threads 48 >> attrib/out/main/run.log 2>&1
  if tail -n 3 attrib/out/main/run.log | grep -q "grid complete"; then break; fi
  if tail -n 5 attrib/out/main/run.log | grep -q "CapHit"; then break; fi
  echo "restart $i $(date)" >> attrib/out/main/run.log; sleep 70
done
echo "loop exit $(date)" >> attrib/out/main/run.log
