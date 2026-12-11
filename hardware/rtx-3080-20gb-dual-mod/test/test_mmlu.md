# MMLU (Multi-Subject Knowledge)

**TL;DR:** **Highest:** Qwen3.8-Flash-Next, 91.0% (455/500) with thinking on. **Fastest at a high score:** Qwen4-35B-A3B Spellbreaker, 86.8% (434/500) at 221.6 tok/s in 24.5 min.

**What it evaluates:** Knowledge retention and recall across STEM, humanities, and social science. Generative answering, 500-item subset, 4-way multiple choice.

## Results

| Model |  Origin |  Accuracy |  Notes |
|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) | China (AT pub.) | **91.0%** (455/500)[†](#fn-thinkon) | thinking-on rerun; thinking-off baseline 90.8% (454/500) — flat, recall does not benefit from reasoning
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) | USA | 76.0% (380/500) | thinking on; 84 cap hits; 54.4 min, 312.6 tok/s |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) | China | 86.4% (432/500) | thinking on; 9 cap hits; 58.5 min, 97.8 tok/s |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) | China | 86.8% (434/500) | thinking on; 5 cap hits; 24.5 min, 221.6 tok/s |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) | China | 85.6% (428/500) | thinking on; 11 cap hits; 25.9 min, 221.9 tok/s |

<a id="fn-thinkon">†</a> Thinking-on rerun; battery default is thinking-off.

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.

