# HumanEval+ (Python Code Generation)

**TL;DR:** **Highest:** Qwen4-35B-A3B FITQ (stock), 98.8% (162/164) in 4.3 min at 310.5 tok/s. **Fastest at a high score:** Qwen4-35B-A3B Spellbreaker, 95.1% (156/164) at 325.8 tok/s in 3.4 min.

**What it evaluates:** Function-level code generation; hidden test cases catch subtle correctness. Measures raw code-writing, not tool use.

## Results

| Model |  Origin |  Pass@1 |  Notes |
|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) | China (AT pub.) | 82.9% (136/164) | thinking off; part of the shared math+code 46.4 min phase
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) | USA | 90.2% (148/164) | thinking on; 15 cap hits, 2 runaways; 14.5 min, 293.8 tok/s |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) | China | 97.0% (159/164) | thinking on; 3 cap hits; 14.9 min, 96.4 tok/s |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) | China | 95.1% (156/164) | thinking on; 0 cap hits; 3.4 min, 325.8 tok/s |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) | China | 98.8% (162/164) | thinking on; 1 cap hit; 4.3 min, 310.5 tok/s |

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.

