# GPQA-Diamond (Graduate Science Knowledge)

**TL;DR:** **Highest:** Qwen3.8-Flash-Next, 78.3% (155/198) with thinking on. **Fastest at a high score:** Qwen4-35B-A3B FITQ (stock), 76.3% (151/198 counting cap hits wrong) at 243.0 tok/s in 31.7 min. Spellbreaker is close behind at 73.7% and 240.9 tok/s. The table's headline percentages count only items that finished.

**What it evaluates:** Wikipedia-level + research-level science reasoning. Diamond split only; random chance is 25% (4-way).

## Results

| Model |  Origin |  Accuracy |  Notes |
|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) | China (AT pub.) | **78.3%** (155/198)[†](#fn-thinkon) | thinking-on rerun (1h00m, avg 2,181 tok/item — some items past 10K reasoning); thinking-off baseline 50.0% (99/198)
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) | USA | 91.2% (93/102 scored)[‡](../../../models/inkling-2-mini-fitq.md) | thinking on; 96 of 198 hit the 8,192-token cap and are not scored (93/198 = 47.0% if all count wrong); 72.4 min, 242.2 tok/s |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) | China | 91.1% (144/158 scored)[‡](../../../models/qwen4-35b-a3b-ud-q4kxl.md) | thinking on; 40 of 198 hit the 8,192-token cap and are not scored (144/198 = 72.7% if all count wrong); 80.7 min, 98.9 tok/s |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) | China | 90.1% (146/162 scored)[‡](../../../models/qwen4-35b-a3b-spellbreaker-fitq.md) | thinking on; 36 of 198 hit the 8,192-token cap and are not scored (146/198 = 73.7% if all count wrong); 32.4 min, 240.9 tok/s |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) | China | 92.1% (151/164 scored)[‡](../../../models/qwen4-35b-a3b-fitq.md) | thinking on; 34 of 198 hit the 8,192-token cap and are not scored (151/198 = 76.3% if all count wrong); 31.7 min, 243.0 tok/s |

<a id="fn-thinkon">†</a> Thinking-on rerun; battery default is thinking-off. Token cap 4096 for reasoning room.

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.

