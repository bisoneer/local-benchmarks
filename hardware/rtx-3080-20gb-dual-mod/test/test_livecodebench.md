# LiveCodeBench (Competition Coding)

**TL;DR:** **Highest:** Qwen4-35B-A3B UD-Q4_K_XL, 64.0% (112/175) counting no-code problems wrong. **Fastest at a high score:** Qwen4-35B-A3B FITQ (stock), 63.4% (111/175) at 355.7 tok/s in 4.5 h, against 72.2 tok/s and 9.5 h for UD-Q4_K_XL. Qwen3.8-Flash-Next scored 62.0% on a 100-problem set in 55.6 min.

**What it evaluates:** Hidden tests on fresh problems; the modern pass@1 standard for local coding. The budget-truncated runs on the 3090 card (Bolt 54/100, Arete 75/100, Nanbeige 55/100) make a complete run the first thing to check.

## Results

| Model |  Origin |  Pass@1 |  Details |
|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) | China (AT pub.) | 62.0% (62/100) | 99 scorable (1 no-code, 1 error); 55.6 min, 143.3 tok/s
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) | USA | 90.9% (80/88 scored)[~](../../../models/inkling-2-mini-fitq.md) | 175 problems, not 100: 87 hit the 114,688-token cap without code (80/175 = 45.7% if all count wrong); 5.7 h, 497.8 tok/s |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) | China | 72.7% (112/154 scored)[~](../../../models/qwen4-35b-a3b-ud-q4kxl.md) | 175 problems, not 100: 21 hit the 114,688-token cap without code (112/175 = 64.0% if all count wrong); final pass 9.5 h, 72.2 tok/s |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) | China | 69.7% (99/142 scored)[~](../../../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 175 problems, not 100: 33 hit the 114,688-token cap without code (99/175 = 56.6% if all count wrong); 4.4 h, 331.1 tok/s, one pass |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) | China | 81.6% (111/136 scored)[~](../../../models/qwen4-35b-a3b-fitq.md) | 175 problems, not 100: 39 hit the 114,688-token cap without code (111/175 = 63.4% if all count wrong); 4.5 h, 355.7 tok/s, one pass |

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.

