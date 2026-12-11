# HermesAgent-20 (Agentic Harness Behavior)

**TL;DR:** **Highest and fastest:** Qwen4-35B-A3B FITQ (stock), 15/20 (75%) pass@1 and 16/20 (80%) pass@k, in 8.7 min at 75.8 tok/s. Qwen4-35B-A3B UD-Q4_K_XL also reached 16/20 pass@k, in 10.5 min. No model had a runaway loop.

**What it evaluates:** Whether the model runs a loop to a correct end state — writes memory, patches a skill, schedules a job, walks an approval, delegates — not whether it answers well. Artifact-graded: memory state, files on disk, cron entries, delivery logs.

## Results

**Qwen3.8-Flash-Next (IQ3_XXS, 6B active)**

- Origin: China (AT pub.)
- Score: 13/20 (65%) pass@1; 14/20 (70%) pass@k[‡](#fn-dagger)
- Scenarios: 20
- Runaway: 0
- Tokens: 469,498
- Wall: 13.2 min
- Notes: thinking forced off; p50 turn 21.6 s; 1 flaky credited, 7 retried

**Inkling 2 Mini (FITQ 2.89 bpw, TensorFold)**

- Origin: USA
- Score: 15/20 (75%) pass@k (k=3); 14/20 (70%) pass@1
- Scenarios: 20
- Runaway: 0
- Tokens: 38,165 completion / 552,577 total
- Wall: 9.5 min
- Notes: thinking forced on; 106.1 tok/s; HA-05, HA-13, HA-16, HA-17 and HA-19 failed all three attempts, one other scenario passed on retry

**Qwen4-35B-A3B (UD-Q4_K_XL, llama.cpp)**

- Origin: China
- Score: 14/20 (70%) pass@1; 16/20 (80%) pass@k (k=3)
- Scenarios: 20
- Runaway: 0
- Tokens: 39,308
- Wall: 10.5 min
- Notes: thinking forced on; 62.3 tok/s; HA-04, HA-12, HA-13, HA-16, HA-19 and HA-20 missed pass@1; 2 flaky credited, 4 systematic

**Qwen4-35B-A3B Spellbreaker (FITQ 3.20 bpw, TensorFold, one per card)**

- Origin: China
- Score: 14/20 (70%) pass@1; 15/20 (75%) pass@k (k=3)
- Scenarios: 20
- Runaway: 0
- Tokens: 25,255
- Wall: 9.1 min
- Notes: thinking forced on; 77.9 tok/s; HA-12, HA-13, HA-16, HA-17, HA-19 and HA-20 missed pass@1; 1 flaky credited (HA-19), 5 systematic

**Qwen4-35B-A3B (FITQ 3.20 bpw, TensorFold, one per card, stock)**

- Origin: China
- Score: 15/20 (75%) pass@1; 16/20 (80%) pass@k (k=3)
- Scenarios: 20
- Runaway: 0
- Tokens: 24,995
- Wall: 8.7 min
- Notes: thinking forced on; 75.8 tok/s; HA-12, HA-13, HA-16, HA-19 and HA-20 missed pass@1; 1 flaky credited (HA-13), 4 systematic

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.


<a id="fn-dagger">‡</a> Forced `--no-thinking` (thinking_mode `force-off`) though the pack defaults to thinking-enabled — matches the rest of this battery. 451,024 prompt / 18,474 completion tokens; sandbox agent pinned by the runner (upstream commit recorded in the run JSON).
