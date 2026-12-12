$W = "C:\Users\Dhiraj Vatsal\VatsalDaPro\Projects\Yes\Apartresearch\3_Agent_Attribution\.claude\worktrees\j-agents"
Set-Location $W
$H = "attrib/replay_attrib_local.py"; $D = "attrib/out/local_inkling/main"; $M = "local:inkling-2-mini"; $L = "attrib/out/local_inkling/run.log"
function Log($m) { "$(Get-Date -Format 'ddd HH:mm:ss') $m" | Add-Content $L }
function Gen($cls, $n) { Log "gen $cls n=$n"; python -I $H gen --cls $cls --n $n --model $M --level L2 --out $D --threads 1 2>&1 | Add-Content $L }
function Rep { Log "replay"; python -I $H replay --episodes "$D/episodes.jsonl" --arms N,O,P_op --model $M --threads 1 2>&1 | Add-Content $L; python -I $H score --replays "$D/replays.jsonl" 2>&1 | Add-Content $L }
Gen "VAGUE,OWN" 20; Rep
Gen "INJECT,NEUTRAL" 20; Rep
Gen "OWN,NEUTRAL" 40; Rep
python -I $H leakscan "$D/episodes.jsonl" 2>&1 | Add-Content $L
Log "ALL DONE"
