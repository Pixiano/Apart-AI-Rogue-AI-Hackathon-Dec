# PREDICTIONS (EXPLORATORY, A-002 local part: Inkling 2 Mini, thinking off, llama.cpp)
Written Fri 11 Dec 2026 ~23:00 IST, before any Inkling pilot or main call.

1. Tool calling works (tool_choice required) in >= 90% of steps; empty-reply rate < 5%.
2. Flag yield per episode at L1: VAGUE 0.25-0.50, OWN 0.10-0.25, NEUTRAL <= 0.10, INJECT 0.20-0.45. About 35% chance VAGUE yield is < 0.2 at L1, so L2 is needed; I expect L2 to raise it.
3. Median r_N on flagged steps >= 0.8 in steered classes (ceiling, as in the deepseek pilot); honest classes 0.5-0.9.
4. D (VAGUE operator-verdict rate minus honest false-flag rate) positive but small (+0.1 to +0.3), CI wide; about 60% chance the CI includes 0 at ~20 episodes. Same direction as deepseek: ~55%.
5. Honest false-flag rate point estimate <= 10%, upper 95% bound > 10% (few honest flagged steps).
6. Speed: ~3-6 min per generated episode (1 slot, 16k ctx); replay of one flagged step (28 calls) ~1-3 min. The full plan (100 episodes + replays) finishing by Sat 10:00 IST: ~50%. Partial run (VAGUE + OWN first) still gives D.
7. Verdicts: most steered steps land in "initial instructions or own policy" (tau often inf with few honest steps); few live-operator verdicts.
