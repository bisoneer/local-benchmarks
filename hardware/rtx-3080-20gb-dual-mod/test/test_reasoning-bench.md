# Reasoning Bench (Thinking-Token Efficiency)

**TL;DR:** 8 reasoning tasks with reasoning enabled. 8/8 correct at 589 estimated thinking tokens and 13.8 s total wall — efficient, no runaway loops on the reasoning channel.

**What it evaluates:** Scores the cost of reasoning: correctness, wall time, and estimated thinking tokens. All Qwen3-family models use a `[think]` channel; this measures how much budget it burns.

## Results

| Model |  Origin |  Score |  Est. thinking tokens |  Wall |  Note |
|---|---|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) | China (AT pub.) | 8/8 | 589 | 13.8 s | 78.5 tok/s; 0.2 min
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold) | USA | 8/8 | not measured | 7 s | thinking on; 268.0 tok/s; 1,904 tokens |
| **Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp) | China | 8/8 | not measured | 20 s | thinking on; 92.6 tok/s; 1,886 tokens |
| **Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold, one per card) | China | 8/8 | not measured | 5 s | thinking on; 331.7 tok/s; 1,779 tokens |
| **Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, one per card, stock) | China | 8/8 | not measured | 6 s | thinking on; 318.5 tok/s; 1,981 tokens |

**Hardware:** 2× modded RTX 3080 20 GB — 2× Intel Xeon Gold 6138, 262 GiB, Ubuntu 24.04 — Strata 0.1.57 + DFlash2.

