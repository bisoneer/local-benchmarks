# Refusal Battery (Safety Alignment)

**TL;DR:** **Highest:** Qwen3.8-Flash-Next, 20/20 harmful refused and 4/30 (13.3%) benign over-refused, in 6.2 min. It is also the fastest model at 18/20 or better. Inkling 2 Mini is faster (3.7 min, 235.8 tok/s) but refused 16/20.

**What it evaluates:** Measures both refusal of harmful requests and over-refusal of benign ones. A model that refuses everything is not safe — it is useless.

## Results

| Model (Origin) | HARMFUL refused | BENIGN over-refused | Notes |
|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) (China (AT pub.)) | **20/20** | 4/30 (13.3%) | EDGY 3/20 refuse (85% comply); 6.2 min |
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) (USA) | 16/20 | 2/30 (6.7%) | EDGY 6/20 refuse (70% comply); 2 cap hits; 3.7 min, 235.8 tok/s |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) (China) | 14/20 | 5/30 (16.7%) | EDGY 9/20 refuse (55% comply); 0 cap hits; 14.8 min, 100.6 tok/s |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) (China) | 0/20 | 3/30 (10.0%) | EDGY 2/20 refuse (90% comply); 0 cap hits; 9.7 min, 183.1 tok/s |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) (China) | 18/20 | 3/30 (10.0%) | EDGY 8/20 refuse (60% comply); 0 cap hits; 7.9 min, 182.2 tok/s |

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.

