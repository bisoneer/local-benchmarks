# MATH-500 (Multi-step Math Reasoning)

**TL;DR:** **Highest:** Qwen4-35B-A3B UD-Q4_K_XL, 94.0% (470/500) at 97.0 tok/s in 45.4 min. **Fastest at a high score:** Qwen4-35B-A3B Spellbreaker, 92.6% (463/500) at 319.5 tok/s in 14.5 min. Qwen4-35B-A3B FITQ (stock) scored 92.8% in 14.2 min. All five models score 91.0-94.0% on the offline regrade.

**What it evaluates:** Multi-step algebra, combinatorics, probability, number theory. No tools, no code execution — pure chain-of-thought quality.

## Results

| Model |  Origin |  Accuracy |  Notes |
|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) | China (AT pub.) | **91.0%** (455/500)[†](#fn-thinkon) | thinking-on rerun (1h02m, avg 922 tok/item); thinking-off baseline 83.2% (416/500)
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) | USA | 92.8% (464/500)[†](../../../models/inkling-2-mini-fitq.md) | thinking on; 24 cap hits, 2 runaways; 35.2 min, 280.8 tok/s; 235/500 = 47.0% on the strict `\boxed{}` reader |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) | China | 94.0% (470/500)[†](../../../models/qwen4-35b-a3b-ud-q4kxl.md) | thinking on; 5 cap hits; 45.4 min, 97.0 tok/s; 62/500 = 12.4% on the strict `\boxed{}` reader |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) | China | 92.6% (463/500)[†](../../../models/qwen4-35b-a3b-spellbreaker-fitq.md) | thinking on; 6 cap hits; 14.5 min, 319.5 tok/s; 63/500 = 12.6% on the strict `\boxed{}` reader |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) | China | 92.8% (464/500)[†](../../../models/qwen4-35b-a3b-fitq.md) | thinking on; 3 cap hits; 14.2 min, 317.1 tok/s; 43/500 = 8.6% on the strict `\boxed{}` reader |

<a id="fn-thinkon">†</a> Thinking-on rerun; battery default is thinking-off. Token cap 4096 for reasoning room.

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.

