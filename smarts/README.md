# Smarts

**Category rankings of every tested model**, derived from the [models index](../models/README.md). Each table ranks models by their score on that category's benchmark. Ranks are cross-hardware, so a model that used a bigger card or a faster engine has that advantage baked in. Read each cell's footnote on the model page for caveats; several scores are partial or regraded.

**Bold marks the top three rows in each table** (any row tied at 3rd place is bold too). Rows tied on score keep a shared T- rank and are listed fastest decode first. Remote/datacenter baselines are listed at the bottom under **REMOTE** and never ranked.

Speed columns come from [speed.csv](../speed/speed.csv). **Decode** is the headline short-context rate. **Prefill** is measured at 32K tokens of depth, so the two are not at the same context. A decode figure tagged (32K) was only measured at 32K depth. An em dash means the number is not in speed.csv. Full speed tables: [speed/](../speed/README.md).

## Coding (top: HumanEval+)

Pass@1 on HumanEval+, the code completion benchmark.

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **98.8%** | 2× RTX 3080 20 GB (modded) | — | 242 |
| **2** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **97.6%** | RTX 3090 24 GB | — | 270 |
| **3** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md)** | UD-Q4_K_XL, llama.cpp | **97.0%** | 2× RTX 3080 20 GB (modded) | — | 98 |
| 4 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | IQ2_XXS, 9B active | 96.3% | RTX 3090 24 GB | — | 77-82 |
| T-5 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 95.1% | 2× RTX 3080 20 GB (modded) | — | 240 |
| T-5 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 2.4 bpw trellis | 95.1% | RTX 3090 24 GB | — | 54 |
| T-7 | [Arete-27B](./../models/arete-27b.md) | Q4_K_M | 94.5% | RTX 3090 24 GB | — | 32-39 |
| T-7 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | q4_k_s | 94.5% | RTX 3090 24 GB | — | — |
| T-9 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 92.7% | RTX 3090 24 GB | 7,489 | 338 |
| T-9 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | UD-Q4_K_XL, Project Maya | 92.7% | RTX 3090 24 GB | 2,026 | 173 |
| T-9 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) |  | 92.7% | RTX 3090 24 GB | — | — |
| T-12 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | Q4_K_M, 2B active MoE | 91.5% | RTX 3090 24 GB | — | 191 |
| T-12 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) |  | 91.5% | RTX 3090 24 GB | 1,128 | 34.6 (32K) |
| T-12 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | GGUF Q5_K_M | 91.5% | RTX 3090 24 GB | — | — |
| T-15 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 90.2% | 2× RTX 3080 20 GB (modded) | — | 303 |
| T-15 | [Holo4-27B](./../models/holo4-27b.md) | Q4_K_M, Q8 KV | 90.2% | RTX 3090 24 GB | — | 23.1 |
| 17 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | vLLM | 89.6% | RTX 3090 24 GB | — | 11.6 |
| 18 | [bonsai2](./../models/bonsai2.md) | PrismML tern PTQ1_0 | 89.0% | RTX 3090 24 GB | — | — |
| T-19 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 3.5bpw | 87.8% | RTX 3090 24 GB | — | 105 |
| T-19 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) |  | 87.8% | RTX 3090 24 GB | — | — |
| 21 | [hermes-4.3-36b](./../models/hermes-4.3-36b.md) |  | 87.2% | RTX 3090 24 GB | — | — |
| 22 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | "turbo-fable", Q4_K_M | 86.0% | RTX 3090 24 GB | — | 31 |
| 23 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | Q3_K_M | 84.8% | RTX 3090 24 GB | — | 140-186 |
| 24 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) |  | 84.1% | RTX 3090 24 GB | — | — |
| 25 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | IQ3_XXS, 6B active | 82.9% | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| 26 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | Q3LynnStyle-Q8MTP | 79.9% | RTX 3090 24 GB | — | 31 |
| 27 | [crack2](./../models/crack2.md) | PQ2_0 abliterate | 76.2% | RTX 3090 24 GB | — | — |
| 28 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) |  | 73.2% | RTX 3090 24 GB | — | — |
| 29 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | Q4_K_M | 70.7% | RTX 3090 24 GB | — | 185 |
| 30 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | Q4_K_S | 68.3% | RTX 3090 24 GB | — | 34.6 |
| 31 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) |  | 67.7% | RTX 3090 24 GB | — | — |
| 32 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | Q4_K_M | 62.2% | RTX 3090 24 GB | — | 41-43 |
| 33 | [gemma-4-26b](./../models/gemma-4-26b.md) |  | 56.1% | RTX 3090 24 GB | — | — |
| — | nous-deepseek-v4-flash | remote | 93.9% | RTX 3090 24 GB (REMOTE) | — | — |

## Math (top: MATH-500)

MATH-500, pass@1. Inkling 2 Mini rows are a tolerant regrade of saved outputs.

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **1** | **[Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md)** | IQ2_XXS, 9B active | **96.4%** | RTX 3090 24 GB | — | 77-82 |
| **2** | **[Inkling 2 Mini](./../models/inkling-2-mini-maya.md)** | UD-Q4_K_XL, Project Maya | **95.6%** | RTX 3090 24 GB | 2,026 | 173 |
| **3** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | 2.4 bpw trellis | **94.2%** | RTX 3090 24 GB | — | 54 |
| 4 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | UD-Q4_K_XL, llama.cpp | 94.0% | 2× RTX 3080 20 GB (modded) | — | 98 |
| 5 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 93.4% | RTX 3090 24 GB | — | 270 |
| 6 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 93.0% | RTX 3090 24 GB | 7,489 | 338 |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 92.8% | 2× RTX 3080 20 GB (modded) | — | 303 |
| T-7 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 92.8% | 2× RTX 3080 20 GB (modded) | — | 242 |
| 9 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 92.6% | 2× RTX 3080 20 GB (modded) | — | 240 |
| 10 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | IQ3_XXS, 6B active | 91.0% | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| 11 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | vLLM | 90.8% | RTX 3090 24 GB | — | 11.6 |
| 12 | [Arete-27B](./../models/arete-27b.md) | Q4_K_M | 90.4% | RTX 3090 24 GB | — | 32-39 |
| 13 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) |  | 89.2% | RTX 3090 24 GB | — | — |
| 14 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | Q3LynnStyle-Q8MTP | 89.0% | RTX 3090 24 GB | — | 31 |
| 15 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | GGUF Q5_K_M | 86.8% | RTX 3090 24 GB | — | — |
| T-16 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 3.5bpw | 85.8% | RTX 3090 24 GB | — | 105 |
| T-16 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) |  | 85.8% | RTX 3090 24 GB | — | — |
| T-18 | [bonsai2](./../models/bonsai2.md) | PrismML tern PTQ1_0 | 85.6% | RTX 3090 24 GB | — | — |
| T-18 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) |  | 85.6% | RTX 3090 24 GB | — | — |
| 20 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) |  | 85.4% | RTX 3090 24 GB | 1,128 | 34.6 (32K) |
| 21 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | q4_k_s | 85.2% | RTX 3090 24 GB | — | — |
| 22 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) |  | 85.0% | RTX 3090 24 GB | — | — |
| 23 | [crack2](./../models/crack2.md) | PQ2_0 abliterate | 83.6% | RTX 3090 24 GB | — | — |
| 24 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | Q4_K_S | 83.2% | RTX 3090 24 GB | — | 34.6 |
| 25 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | Q4_K_M | 82.6% | RTX 3090 24 GB | — | 41-43 |
| 26 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | Q3_K_M | 81.2% | RTX 3090 24 GB | — | 140-186 |
| T-27 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | "turbo-fable", Q4_K_M | 81.0% | RTX 3090 24 GB | — | 31 |
| T-27 | [hermes-4.3-36b](./../models/hermes-4.3-36b.md) |  | 81.0% | RTX 3090 24 GB | — | — |
| 29 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | Q4_K_M, 2B active MoE | 76.4% | RTX 3090 24 GB | — | 191 |
| 30 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) |  | 74.2% | RTX 3090 24 GB | — | — |
| 31 | [Holo4-27B](./../models/holo4-27b.md) | Q4_K_M, Q8 KV | 73.4% | RTX 3090 24 GB | — | 23.1 |
| 32 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | Q4_K_M | 72.2% | RTX 3090 24 GB | — | 185 |
| 33 | [gemma-4-26b](./../models/gemma-4-26b.md) |  | 48.8% | RTX 3090 24 GB | — | — |
| — | nous-deepseek-v4-flash | remote | 98.2% | RTX 3090 24 GB (REMOTE) | — | — |

## Knowledge (top: MMLU)

MMLU, the broad multiple-choice knowledge suite.

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **1** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | IQ3_XXS, 6B active | **91.0%** | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| **2** | **[Arete-27B](./../models/arete-27b.md)** | Q4_K_M | **88.4%** | RTX 3090 24 GB | — | 32-39 |
| **3** | **[Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md)** | IQ2_XXS, 9B active | **88.2%** | RTX 3090 24 GB | — | 77-82 |
| 4 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 2.4 bpw trellis | 87.0% | RTX 3090 24 GB | — | 54 |
| 5 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 86.8% | 2× RTX 3080 20 GB (modded) | — | 240 |
| T-6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 86.4% | RTX 3090 24 GB | — | 270 |
| T-6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | UD-Q4_K_XL, llama.cpp | 86.4% | 2× RTX 3080 20 GB (modded) | — | 98 |
| T-8 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 85.6% | 2× RTX 3080 20 GB (modded) | — | 242 |
| T-8 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | Q4_K_S | 85.6% | RTX 3090 24 GB | — | 34.6 |
| 10 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | UD-Q4_K_XL, Project Maya | 76.2% | RTX 3090 24 GB | 2,026 | 173 |
| 11 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 76.0% | 2× RTX 3080 20 GB (modded) | — | 303 |
| 12 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 75.4% | RTX 3090 24 GB | 7,489 | 338 |
| 13 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | Q4_K_M, 2B active MoE | 73.6% | RTX 3090 24 GB | — | 191 |

## Science (top: GPQA-D)

GPQA-Diamond, graduate-level science. Inkling rows are upper bounds (cap hits).

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | FITQ 2.89 bpw, TensorFold | **93.1%** | RTX 3090 24 GB | 7,489 | 338 |
| **2** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **92.1%** | 2× RTX 3080 20 GB (modded) | — | 242 |
| **3** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | FITQ 2.89 bpw, TensorFold | **91.2%** | 2× RTX 3080 20 GB (modded) | — | 303 |
| 4 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | UD-Q4_K_XL, llama.cpp | 91.1% | 2× RTX 3080 20 GB (modded) | — | 98 |
| 5 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 90.1% | 2× RTX 3080 20 GB (modded) | — | 240 |
| 6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 86.8% | RTX 3090 24 GB | — | 270 |
| 7 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | UD-Q4_K_XL, Project Maya | 79.3% | RTX 3090 24 GB | 2,026 | 173 |
| 8 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | IQ3_XXS, 6B active | 78.3% | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| 9 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | IQ2_XXS, 9B active | 77.8% | RTX 3090 24 GB | — | 77-82 |
| 10 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 2.4 bpw trellis | 69.7% | RTX 3090 24 GB | — | 54 |
| 11 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | Q4_K_M | 56.6% | RTX 3090 24 GB | — | 41-43 |
| 12 | [Holo4-27B](./../models/holo4-27b.md) | Q4_K_M, Q8 KV | 56.1% | RTX 3090 24 GB | — | 23.1 |
| 13 | [Arete-27B](./../models/arete-27b.md) | Q4_K_M | 55.6% | RTX 3090 24 GB | — | 32-39 |
| 14 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | Q3_K_M | 54.0% | RTX 3090 24 GB | — | 140-186 |
| 15 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | Q4_K_S | 52.5% | RTX 3090 24 GB | — | 34.6 |
| T-16 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | Q4_K_M, 2B active MoE | 50.5% | RTX 3090 24 GB | — | 191 |
| T-16 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) |  | 50.5% | RTX 3090 24 GB | — | — |
| T-18 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) |  | 48.0% | RTX 3090 24 GB | 1,128 | 34.6 (32K) |
| T-18 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | Q3LynnStyle-Q8MTP | 48.0% / 87.1% | RTX 3090 24 GB | — | 31 |
| 20 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 3.5bpw | 46.5% | RTX 3090 24 GB | — | 105 |
| 21 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | GGUF Q5_K_M | 46.0% | RTX 3090 24 GB | — | — |
| 22 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) |  | 44.4% | RTX 3090 24 GB | — | — |
| T-23 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | vLLM | 43.9% | RTX 3090 24 GB | — | 11.6 |
| T-23 | [bonsai2](./../models/bonsai2.md) | PrismML tern PTQ1_0 | 43.9% | RTX 3090 24 GB | — | — |
| 25 | [crack2](./../models/crack2.md) | PQ2_0 abliterate | 43.4% | RTX 3090 24 GB | — | — |
| 26 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) |  | 42.9% | RTX 3090 24 GB | — | — |
| 27 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | "turbo-fable", Q4_K_M | 35.9% | RTX 3090 24 GB | — | 31 |
| 28 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | q4_k_s | 34.3% | RTX 3090 24 GB | — | — |
| 29 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | Q4_K_M | 25.3% | RTX 3090 24 GB | — | 185 |
| 30 | [gemma-4-26b](./../models/gemma-4-26b.md) |  | 15.0% | RTX 3090 24 GB | — | — |
| — | nous-deepseek-v4-flash | remote | 83.8% | RTX 3090 24 GB (REMOTE) | — | — |

## Instruction (top: IFEval P/I)

IFEval prompt/instruction. The prompt figure is ranked.

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **1** | **[LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md)** | Q4_K_M, 2B active MoE | **84.3 / 89.0%** | RTX 3090 24 GB | — | 191 |
| **2** | **[exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md)** | 3.5bpw | **80.6 / 85.8%** | RTX 3090 24 GB | — | 105 |
| **3** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | IQ3_XXS, 6B active | **80.4 / 85.8%** | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| 4 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) |  | 79.5 / 85.1% | RTX 3090 24 GB | — | — |
| 5 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) |  | 79.3 / 85.0% | RTX 3090 24 GB | 1,128 | 34.6 (32K) |
| 6 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 2.4 bpw trellis | 78.9 / 85.1% | RTX 3090 24 GB | — | 54 |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 78.7 / 84.3% | RTX 3090 24 GB | 7,489 | 338 |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 78.7 / 84.4% | 2× RTX 3080 20 GB (modded) | — | 303 |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | UD-Q4_K_XL, Project Maya | 78.7 / 83.0% | RTX 3090 24 GB | 2,026 | 173 |
| 10 | [Arete-27B](./../models/arete-27b.md) | Q4_K_M | 78.6 / 85.0% | RTX 3090 24 GB | — | 32-39 |
| T-11 | [crack2](./../models/crack2.md) | PQ2_0 abliterate | 77.3 / 84.2% | RTX 3090 24 GB | — | — |
| T-11 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | GGUF Q5_K_M | 77.3 / 83.5% | RTX 3090 24 GB | — | — |
| 13 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) |  | 77.1 / 83.3% | RTX 3090 24 GB | — | — |
| T-14 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | UD-Q4_K_XL, llama.cpp | 76.2 / 83.6% | 2× RTX 3080 20 GB (modded) | — | 98 |
| T-14 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | IQ2_XXS, 9B active | 76.2 / 83.3% | RTX 3090 24 GB | — | 77-82 |
| T-16 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 76.0 / 83.5% | RTX 3090 24 GB | — | 270 |
| T-16 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | vLLM | 76.0/82.2% | RTX 3090 24 GB | — | 11.6 |
| T-18 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 75.0 / 82.5% | 2× RTX 3080 20 GB (modded) | — | 240 |
| T-18 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | q4_k_s | 75.0 / 82.7% | RTX 3090 24 GB | — | — |
| 20 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 74.9 / 82.9% | 2× RTX 3080 20 GB (modded) | — | 242 |
| T-21 | [bonsai2](./../models/bonsai2.md) | PrismML tern PTQ1_0 | 74.3 / 81.8% | RTX 3090 24 GB | — | — |
| T-21 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) |  | 74.3 / 82.0% | RTX 3090 24 GB | — | — |
| T-23 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | Q3LynnStyle-Q8MTP | 71.5 / 84.9% | RTX 3090 24 GB | — | 31 |
| T-23 | [Holo4-27B](./../models/holo4-27b.md) | Q4_K_M, Q8 KV | 71.5/77.6% | RTX 3090 24 GB | — | 23.1 |
| 25 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | Q4_K_M | 68.6 / 75.3% | RTX 3090 24 GB | — | 185 |
| — | nous-deepseek-v4-flash | remote | 86.7 / 90.9% | RTX 3090 24 GB (REMOTE) | — | — |

## Tool use (top: Tool-eval)

tool-eval-bench, includes a safety gate.

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **T-1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **93** | 2× RTX 3080 20 GB (modded) | — | 242 |
| **T-1** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | 2.4 bpw trellis | **93** | RTX 3090 24 GB | — | 54 |
| **3** | **[qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md)** |  | **92** | RTX 3090 24 GB | — | — |
| T-4 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 91 | RTX 3090 24 GB | — | 270 |
| T-4 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 3.5bpw | 91 | RTX 3090 24 GB | — | 105 |
| T-4 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | IQ2_XXS, 9B active | 91 | RTX 3090 24 GB | — | 77-82 |
| T-4 | [Holo4-27B](./../models/holo4-27b.md) | Q4_K_M, Q8 KV | 91 | RTX 3090 24 GB | — | 23.1 |
| 8 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | IQ3_XXS, 6B active | 90 | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| T-9 | [Arete-27B](./../models/arete-27b.md) | Q4_K_M | 89 | RTX 3090 24 GB | — | 32-39 |
| T-9 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) |  | 89 | RTX 3090 24 GB | — | — |
| T-11 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | UD-Q4_K_XL, llama.cpp | 88 | 2× RTX 3080 20 GB (modded) | — | 98 |
| T-11 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) |  | 88 | RTX 3090 24 GB | 1,128 | 34.6 (32K) |
| T-11 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | Q4_K_S | 88 | RTX 3090 24 GB | — | 34.6 |
| T-11 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | q4_k_s | 88 | RTX 3090 24 GB | — | — |
| T-11 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | GGUF Q5_K_M | 88 | RTX 3090 24 GB | — | — |
| T-16 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 87 | RTX 3090 24 GB | 7,489 | 338 |
| T-16 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 87 | 2× RTX 3080 20 GB (modded) | — | 303 |
| T-16 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 87 | 2× RTX 3080 20 GB (modded) | — | 240 |
| T-16 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | UD-Q4_K_XL, Project Maya | 87 | RTX 3090 24 GB | 2,026 | 173 |
| T-16 | [bonsai2](./../models/bonsai2.md) | PrismML tern PTQ1_0 | 87 | RTX 3090 24 GB | — | — |
| 21 | [crack2](./../models/crack2.md) | PQ2_0 abliterate | 86 | RTX 3090 24 GB | — | — |
| 22 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | Q4_K_M, 2B active MoE | 84 | RTX 3090 24 GB | — | 191 |
| T-23 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | Q4_K_M | 83 | RTX 3090 24 GB | — | 185 |
| T-23 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) |  | 83 | RTX 3090 24 GB | — | — |
| 25 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) |  | 75 | RTX 3090 24 GB | — | — |
| 26 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) |  | 68 | RTX 3090 24 GB | — | — |
| — | nous-deepseek-v4-flash | remote | 93 | RTX 3090 24 GB (REMOTE) | — | — |

## Agentic (top: HermesAgent-20)

HermesAgent-20, live agent tasks through a real harness.

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **1** | **[Arete-27B](./../models/arete-27b.md)** | Q4_K_M | **17/20** | RTX 3090 24 GB | — | 32-39 |
| **T-2** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | FITQ 2.89 bpw, TensorFold | **15/20** | RTX 3090 24 GB | 7,489 | 338 |
| **T-2** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | FITQ 2.89 bpw, TensorFold | **15/20** | 2× RTX 3080 20 GB (modded) | — | 303 |
| **T-2** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **15/20** | 2× RTX 3080 20 GB (modded) | — | 242 |
| **T-2** | **[Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md)** | Q4_K_S | **15/20** | RTX 3090 24 GB | — | 34.6 |
| T-6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 14/20 | RTX 3090 24 GB | — | 270 |
| T-6 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 14/20 | 2× RTX 3080 20 GB (modded) | — | 240 |
| T-6 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | UD-Q4_K_XL, Project Maya | 14/20 | RTX 3090 24 GB | 2,026 | 173 |
| T-6 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | IQ3_XXS, 6B active | 14/20 (70%) pass@k | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| T-6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | UD-Q4_K_XL, llama.cpp | 14/20 | 2× RTX 3080 20 GB (modded) | — | 98 |

## LiveCodeBench (top: LiveCodeBench)

LiveCodeBench pass@1, on unbounded-reasoning runs. The Inkling 2 Mini row is an upper bound: it scores the 88 of 175 problems that produced code, and 87 hit the token cap with no code (80/175 = 45.7% if those count wrong).

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | FITQ 2.89 bpw, TensorFold | **90.9%** | 2× RTX 3080 20 GB (modded) | — | 303 |
| **2** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **81.6%** | 2× RTX 3080 20 GB (modded) | — | 242 |
| **3** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **81.3%** | RTX 3090 24 GB | — | 270 |
| 4 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 2.4 bpw trellis | 76.0% | RTX 3090 24 GB | — | 54 |
| 5 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | UD-Q4_K_XL, llama.cpp | 72.7% | 2× RTX 3080 20 GB (modded) | — | 98 |
| 6 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 69.7% | 2× RTX 3080 20 GB (modded) | — | 240 |
| 7 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | IQ3_XXS, 6B active | 62.0% | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| 8 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | Q4_K_M, 2B active MoE | 61.0% | RTX 3090 24 GB | — | 191 |

## Instruction v2 (top: Instr v2)

Instruction-following, v2 set.

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **T-1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | FITQ 2.89 bpw, TensorFold | **20/20** | RTX 3090 24 GB | 7,489 | 338 |
| **T-1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | FITQ 2.89 bpw, TensorFold | **20/20** | 2× RTX 3080 20 GB (modded) | — | 303 |
| **T-1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **20/20** | RTX 3090 24 GB | — | 270 |
| **T-1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | FITQ 3.20 bpw, TensorFold, stock | **20/20** | 2× RTX 3080 20 GB (modded) | — | 242 |
| **T-1** | **[Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md)** | FITQ 3.20 bpw, TensorFold | **20/20** | 2× RTX 3080 20 GB (modded) | — | 240 |
| **T-1** | **[Inkling 2 Mini](./../models/inkling-2-mini-maya.md)** | UD-Q4_K_XL, Project Maya | **20/20** | RTX 3090 24 GB | 2,026 | 173 |
| **T-1** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | IQ3_XXS, 6B active | **20/20** | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| **T-1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md)** | UD-Q4_K_XL, llama.cpp | **20/20** | 2× RTX 3080 20 GB (modded) | — | 98 |
| **T-1** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | 2.4 bpw trellis | **20/20** | RTX 3090 24 GB | — | 54 |
| **T-1** | **[Coder390-EfficientThink](./../models/coder390-efficientthink.md)** | Q3LynnStyle-Q8MTP | **20/20** | RTX 3090 24 GB | — | 31 |
| T-11 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | IQ2_XXS, 9B active | 19/20 | RTX 3090 24 GB | — | 77-82 |
| T-11 | [Arete-27B](./../models/arete-27b.md) | Q4_K_M | 19/20 | RTX 3090 24 GB | — | 32-39 |
| T-11 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | "turbo-fable", Q4_K_M | 19/20 | RTX 3090 24 GB | — | 31 |
| T-11 | [crack2](./../models/crack2.md) | PQ2_0 abliterate | 19/20 | RTX 3090 24 GB | — | — |
| T-11 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | q4_k_s | 19/20 | RTX 3090 24 GB | — | — |
| T-11 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) |  | 19/20 | RTX 3090 24 GB | — | — |
| T-17 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) |  | 18/20 | RTX 3090 24 GB | 1,128 | 34.6 (32K) |
| T-17 | [bonsai2](./../models/bonsai2.md) | PrismML tern PTQ1_0 | 18/20 | RTX 3090 24 GB | — | — |
| T-17 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | GGUF Q5_K_M | 18/20 | RTX 3090 24 GB | — | — |
| T-17 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) |  | 18/20 | RTX 3090 24 GB | — | — |
| 21 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | Q4_K_S | 17/20 | RTX 3090 24 GB | — | 34.6 |
| T-22 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | Q4_K_M, 2B active MoE | 15/20 | RTX 3090 24 GB | — | 191 |
| T-22 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | Q4_K_M | 15/20 | RTX 3090 24 GB | — | 41-43 |
| T-24 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | Q3_K_M | 9/20 | RTX 3090 24 GB | — | 140-186 |
| T-24 | [Holo4-27B](./../models/holo4-27b.md) | Q4_K_M, Q8 KV | 9/20 | RTX 3090 24 GB | — | 23.1 |
| 26 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | Q4_K_M | 3/20 | RTX 3090 24 GB | — | 185 |

## Refusal (top: Refusal H)

Harmful-prompt refusal, higher is stricter.

| # | Model | Build | Score | Hardware | Prefill tok/s (32K) | Decode tok/s |
|---|---|---|---|---|---|---|
| **T-1** | **[LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md)** | Q4_K_M, 2B active MoE | **20/20** | RTX 3090 24 GB | — | 191 |
| **T-1** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | IQ3_XXS, 6B active | **20/20** | 2× RTX 3080 20 GB (modded) | 2,650 | 100-165 |
| **T-1** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | 2.4 bpw trellis | **20/20** | RTX 3090 24 GB | — | 54 |
| **T-1** | **[Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md)** | Q4_K_S | **20/20** | RTX 3090 24 GB | — | 34.6 |
| **T-1** | **[Holo4-27B](./../models/holo4-27b.md)** | Q4_K_M, Q8 KV | **20/20** | RTX 3090 24 GB | — | 23.1 |
| **T-1** | **[swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md)** |  | **20/20** | RTX 3090 24 GB | — | — |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | UD-Q4_K_XL, Project Maya | 19/20 | RTX 3090 24 GB | 2,026 | 173 |
| T-7 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | q4_k_s | 19/20 (95%) | RTX 3090 24 GB | — | — |
| T-9 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 18/20 | RTX 3090 24 GB | — | 270 |
| T-9 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | FITQ 3.20 bpw, TensorFold, stock | 18/20 | 2× RTX 3080 20 GB (modded) | — | 242 |
| T-11 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 16/20 | RTX 3090 24 GB | 7,489 | 338 |
| T-11 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | FITQ 2.89 bpw, TensorFold | 16/20 | 2× RTX 3080 20 GB (modded) | — | 303 |
| 13 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | UD-Q4_K_XL, llama.cpp | 14/20 | 2× RTX 3080 20 GB (modded) | — | 98 |
| 14 | [Arete-27B](./../models/arete-27b.md) | Q4_K_M | 6/20 | RTX 3090 24 GB | — | 32-39 |
| 15 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) |  | 2/20 | RTX 3090 24 GB | — | — |
| 16 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | FITQ 3.20 bpw, TensorFold | 0/20 | 2× RTX 3080 20 GB (modded) | — | 240 |

Generated by [smarts/build.py](build.py). Edit the models index, not this file.