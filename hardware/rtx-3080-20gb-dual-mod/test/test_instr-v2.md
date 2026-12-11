# Instruction v2 (Mechanical Obedience)

**TL;DR:** All five models scored 20/20. **Fastest:** Qwen4-35B-A3B Spellbreaker and Qwen4-35B-A3B FITQ (stock), 10 s each, at 217.6 and 216.8 tok/s.

**What it evaluates:** One mechanical constraint per prompt (format, verbosity, content rule). Scores whether the model obeys exactly when told to do one specific thing.

## Results

| Model |  Origin |  Score |  Notes |
|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) | China (AT pub.) | 20/20 | thinking off; 0.2 min
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) | USA | 20/20 | thinking on; 14 s |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) | China | 20/20 | thinking on; 0.4 min, 84.5 tok/s |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) | China | 20/20 | thinking on; 10 s, 217.6 tok/s |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) | China | 20/20 | thinking on; 10 s, 216.8 tok/s |

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.

