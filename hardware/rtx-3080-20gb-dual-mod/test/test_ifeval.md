# IFEval (Instruction Following)

**TL;DR:** **Highest:** Qwen3.8-Flash-Next, 80.4% prompt / 85.8% instruction accuracy (435/541), 105.4 tok/s in 32.3 min. **Fastest at a high score:** Inkling 2 Mini, 78.7% / 84.4% at 322.5 tok/s (thinking on, 62.3 min).

**What it evaluates:** Prompt-instruction scores measure whether the model follows formatting constraints exactly (length, format, keyword) when asked to write.

## Results

| Model (Origin) | Prompt Accuracy | Instruction Accuracy | Notes |
|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) (China (AT pub.)) | 80.4% [◊](#fn-ifeval) | 85.8% [◊](#fn-ifeval) | 435/541, 716/834; 32.3 min, 105.4 tok/s |
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) (USA) | 78.7% | 84.4% | 426/541, 704/834; thinking on; 0 cap hits; 62.3 min, 322.5 tok/s |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) (China) | 76.2% | 83.6% | 412/541, 697/834; thinking on; 0 cap hits; 157.5 min, 104.2 tok/s |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) (China) | 75.0% | 82.5% | 406/541, 688/834; thinking on; 0 cap hits; 73.4 min, 213.9 tok/s |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) (China) | 74.9% | 82.9% | 405/541, 691/834; thinking on; 0 cap hits; 72.0 min, 214.8 tok/s |

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.


<a id="fn-ifeval">◊</a> Read from the battery driver log — the harness wrote no separate IFEval artifact this run.
