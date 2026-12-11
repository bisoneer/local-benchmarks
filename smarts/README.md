# Smarts

**Category rankings of every tested model**, derived from [data/index.yaml](../data/index.yaml). Each table ranks models by their score on that category's benchmark. Ranks are cross-hardware, so a model that used a bigger card or a faster engine has that advantage baked in. Footnote marks next to a score link to the caveat. Several scores are partial or regraded.

**Bold marks the top three rows in each table** (any row tied at 3rd place is bold too). Rows tied on score keep a shared T- rank and are listed fastest decode first. Remote/datacenter baselines are listed at the bottom under **REMOTE** and never ranked.

Speed columns come from [speed.csv](../speed/speed.csv). **Decode** is the headline short-context rate. **Prefill** is measured at 32K tokens of depth, so the two are not at the same context. A decode figure tagged (32K) was only measured at 32K depth. An em dash means the number is not in speed.csv. Full speed tables: [speed/](../speed/README.md).

## Coding (top: HumanEval+)

Pass@1 on HumanEval+, the code completion benchmark.

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **98.8%** | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| **2** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **97.6%** | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| **3** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md)** | **97.0%** | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| 4 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | 96.3% | RTX 3090 24 GB, IQ2_XXS, 9B active. Prefill 32K —, decode 77-82 tok/s. |
| T-5 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 95.1% | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| T-5 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 95.1% | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| T-7 | [Arete-27B](./../models/arete-27b.md) | 94.5% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| T-7 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 94.5% | RTX 3090 24 GB, q4_k_s. Prefill 32K —, decode — tok/s. |
| T-9 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 92.7% | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| T-9 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 92.7% | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| T-9 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 92.7% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-12 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 91.5% | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |
| T-12 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 91.5% | RTX 3090 24 GB. Prefill 32K 1,128, decode 34.6 (32K) tok/s. |
| T-12 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 91.5% | RTX 3090 24 GB, GGUF Q5_K_M. Prefill 32K —, decode — tok/s. |
| T-15 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 90.2% | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| T-15 | [Holo4-27B](./../models/holo4-27b.md) | 90.2% | RTX 3090 24 GB, Q4_K_M, Q8 KV. Prefill 32K —, decode 23.1 tok/s. |
| 17 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | 89.6% | RTX 3090 24 GB, vLLM. Prefill 32K —, decode 11.6 tok/s. |
| 18 | [bonsai2](./../models/bonsai2.md) | 89.0% | RTX 3090 24 GB, PrismML tern PTQ1_0. Prefill 32K —, decode — tok/s. |
| T-19 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 87.8% [§](../hardware/rtx-3090/README.md#fn-section) | RTX 3090 24 GB, 3.5bpw. Prefill 32K —, decode 105 tok/s. |
| T-19 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 87.8% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 21 | [hermes-4.3-36b](./../models/hermes-4.3-36b.md) | 87.2% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 22 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | 86.0% | RTX 3090 24 GB, "turbo-fable", Q4_K_M. Prefill 32K —, decode 31 tok/s. |
| 23 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | 84.8% | RTX 3090 24 GB, Q3_K_M. Prefill 32K —, decode 140-186 tok/s. |
| 24 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) | 84.1% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 25 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 82.9% | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| 26 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | 79.9% | RTX 3090 24 GB, Q3LynnStyle-Q8MTP. Prefill 32K —, decode 31 tok/s. |
| 27 | [crack2](./../models/crack2.md) | 76.2% | RTX 3090 24 GB, PQ2_0 abliterate. Prefill 32K —, decode — tok/s. |
| 28 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 73.2% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 29 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 70.7% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 185 tok/s. |
| 30 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 68.3% | RTX 3090 24 GB, Q4_K_S. Prefill 32K —, decode 34.6 tok/s. |
| 31 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) | 67.7% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 32 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | 62.2% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 41-43 tok/s. |
| 33 | [gemma-4-26b](./../models/gemma-4-26b.md) | 56.1% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| — | nous-deepseek-v4-flash | 93.9% | RTX 3090 24 GB (REMOTE), remote. Prefill 32K —, decode — tok/s. |

## Math (top: MATH-500)

MATH-500, pass@1. Inkling 2 Mini rows are a tolerant regrade of saved outputs.

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **1** | **[Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md)** | **96.4%** | RTX 3090 24 GB, IQ2_XXS, 9B active. Prefill 32K —, decode 77-82 tok/s. |
| **2** | **[Inkling 2 Mini](./../models/inkling-2-mini-maya.md)** | **95.6% [※※](../hardware/rtx-3090/README.md#fn-inkling-math)** | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| **3** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **94.2%** | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| 4 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | 94.0% [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-qwen4-math) | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| 5 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 93.4% [†](../hardware/rtx-3090/README.md#fn-q4-3090-math) | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| 6 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 93.0% [※※※](../hardware/rtx-3090/README.md#fn-inkling-fitq-math) | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 92.8% [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-fitq-math) | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| T-7 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 92.8% [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-math) | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| 9 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 92.6% [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-spell-math) | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| 10 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 91.0% [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-thinkon) | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| 11 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | 90.8% | RTX 3090 24 GB, vLLM. Prefill 32K —, decode 11.6 tok/s. |
| 12 | [Arete-27B](./../models/arete-27b.md) | 90.4% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| 13 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 89.2% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 14 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | 89.0% | RTX 3090 24 GB, Q3LynnStyle-Q8MTP. Prefill 32K —, decode 31 tok/s. |
| 15 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 86.8% | RTX 3090 24 GB, GGUF Q5_K_M. Prefill 32K —, decode — tok/s. |
| T-16 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 85.8% | RTX 3090 24 GB, 3.5bpw. Prefill 32K —, decode 105 tok/s. |
| T-16 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 85.8% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-18 | [bonsai2](./../models/bonsai2.md) | 85.6% | RTX 3090 24 GB, PrismML tern PTQ1_0. Prefill 32K —, decode — tok/s. |
| T-18 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) | 85.6% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 20 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 85.4% | RTX 3090 24 GB. Prefill 32K 1,128, decode 34.6 (32K) tok/s. |
| 21 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 85.2% | RTX 3090 24 GB, q4_k_s. Prefill 32K —, decode — tok/s. |
| 22 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 85.0% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 23 | [crack2](./../models/crack2.md) | 83.6% | RTX 3090 24 GB, PQ2_0 abliterate. Prefill 32K —, decode — tok/s. |
| 24 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 83.2% | RTX 3090 24 GB, Q4_K_S. Prefill 32K —, decode 34.6 tok/s. |
| 25 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | 82.6% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 41-43 tok/s. |
| 26 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | 81.2% | RTX 3090 24 GB, Q3_K_M. Prefill 32K —, decode 140-186 tok/s. |
| T-27 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | 81.0% | RTX 3090 24 GB, "turbo-fable", Q4_K_M. Prefill 32K —, decode 31 tok/s. |
| T-27 | [hermes-4.3-36b](./../models/hermes-4.3-36b.md) | 81.0% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 29 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 76.4% | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |
| 30 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) | 74.2% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 31 | [Holo4-27B](./../models/holo4-27b.md) | 73.4% | RTX 3090 24 GB, Q4_K_M, Q8 KV. Prefill 32K —, decode 23.1 tok/s. |
| 32 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 72.2% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 185 tok/s. |
| 33 | [gemma-4-26b](./../models/gemma-4-26b.md) | 48.8% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| — | nous-deepseek-v4-flash | 98.2% | RTX 3090 24 GB (REMOTE), remote. Prefill 32K —, decode — tok/s. |

## Knowledge (top: MMLU)

MMLU, the broad multiple-choice knowledge suite.

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **1** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **91.0% [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-thinkon)** | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| **2** | **[Arete-27B](./../models/arete-27b.md)** | **88.4%** | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| **3** | **[Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md)** | **88.2% [※](../hardware/rtx-3090/README.md#fn-bolt-mmlu)** | RTX 3090 24 GB, IQ2_XXS, 9B active. Prefill 32K —, decode 77-82 tok/s. |
| 4 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 87.0% | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| 5 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 86.8% | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| T-6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 86.4% | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| T-6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | 86.4% | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| T-8 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 85.6% | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| T-8 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 85.6% | RTX 3090 24 GB, Q4_K_S. Prefill 32K —, decode 34.6 tok/s. |
| 10 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 76.2% | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| 11 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 76.0% | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| 12 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 75.4% | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| 13 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 73.6% | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |

## Science (top: GPQA-D)

GPQA-Diamond, graduate-level science. Inkling rows are upper bounds (cap hits).

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **93.1% [‡‡‡](../hardware/rtx-3090/README.md#fn-inkling-fitq-gpqa)** | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| **2** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **92.1% [‡](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-gpqa)** | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| **3** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **91.2% [‡](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-fitq-gpqa)** | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| 4 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | 91.1% [‡](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-qwen4-gpqa) | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| 5 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 90.1% [‡](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-spell-gpqa) | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| 6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 86.8% [‡](../hardware/rtx-3090/README.md#fn-q4-3090-gpqa) | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| 7 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 79.3% [‡‡](../hardware/rtx-3090/README.md#fn-inkling-gpqa) | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| 8 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 78.3% [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-thinkon) | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| 9 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | 77.8% | RTX 3090 24 GB, IQ2_XXS, 9B active. Prefill 32K —, decode 77-82 tok/s. |
| 10 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 69.7% | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| 11 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | 56.6% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 41-43 tok/s. |
| 12 | [Holo4-27B](./../models/holo4-27b.md) | 56.1% | RTX 3090 24 GB, Q4_K_M, Q8 KV. Prefill 32K —, decode 23.1 tok/s. |
| 13 | [Arete-27B](./../models/arete-27b.md) | 55.6% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| 14 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | 54.0% | RTX 3090 24 GB, Q3_K_M. Prefill 32K —, decode 140-186 tok/s. |
| 15 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 52.5% | RTX 3090 24 GB, Q4_K_S. Prefill 32K —, decode 34.6 tok/s. |
| T-16 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 50.5% | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |
| T-16 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 50.5% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-18 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 48.0% | RTX 3090 24 GB. Prefill 32K 1,128, decode 34.6 (32K) tok/s. |
| T-18 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | 48.0% / 87.1% [±](../hardware/rtx-3090/README.md#fn-coder390) | RTX 3090 24 GB, Q3LynnStyle-Q8MTP. Prefill 32K —, decode 31 tok/s. |
| 20 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 46.5% [§](../hardware/rtx-3090/README.md#fn-section) | RTX 3090 24 GB, 3.5bpw. Prefill 32K —, decode 105 tok/s. |
| 21 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 46.0% | RTX 3090 24 GB, GGUF Q5_K_M. Prefill 32K —, decode — tok/s. |
| 22 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 44.4% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-23 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | 43.9% [†](../hardware/rtx-3090/README.md#fn-stuck) | RTX 3090 24 GB, vLLM. Prefill 32K —, decode 11.6 tok/s. |
| T-23 | [bonsai2](./../models/bonsai2.md) | 43.9% | RTX 3090 24 GB, PrismML tern PTQ1_0. Prefill 32K —, decode — tok/s. |
| 25 | [crack2](./../models/crack2.md) | 43.4% | RTX 3090 24 GB, PQ2_0 abliterate. Prefill 32K —, decode — tok/s. |
| 26 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 42.9% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 27 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | 35.9% | RTX 3090 24 GB, "turbo-fable", Q4_K_M. Prefill 32K —, decode 31 tok/s. |
| 28 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 34.3% | RTX 3090 24 GB, q4_k_s. Prefill 32K —, decode — tok/s. |
| 29 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 25.3% [††](../hardware/rtx-3090/README.md#fn-spark) | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 185 tok/s. |
| 30 | [gemma-4-26b](./../models/gemma-4-26b.md) | 15.0% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| — | nous-deepseek-v4-flash | 83.8% | RTX 3090 24 GB (REMOTE), remote. Prefill 32K —, decode — tok/s. |

## Instruction (top: IFEval P/I)

IFEval prompt/instruction. The prompt figure is ranked.

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **1** | **[LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md)** | **84.3 / 89.0%** | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |
| **2** | **[exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md)** | **80.6 / 85.8% [§](../hardware/rtx-3090/README.md#fn-section)** | RTX 3090 24 GB, 3.5bpw. Prefill 32K —, decode 105 tok/s. |
| **3** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **80.4 / 85.8% [◊](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-ifeval)** | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| 4 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 79.5 / 85.1% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 5 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 79.3 / 85.0% | RTX 3090 24 GB. Prefill 32K 1,128, decode 34.6 (32K) tok/s. |
| 6 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 78.9 / 85.1% | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 78.7 / 84.3% | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 78.7 / 84.4% | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 78.7 / 83.0% | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| 10 | [Arete-27B](./../models/arete-27b.md) | 78.6 / 85.0% [◊](../hardware/rtx-3090/README.md#fn-arete-if) | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| T-11 | [crack2](./../models/crack2.md) | 77.3 / 84.2% | RTX 3090 24 GB, PQ2_0 abliterate. Prefill 32K —, decode — tok/s. |
| T-11 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 77.3 / 83.5% | RTX 3090 24 GB, GGUF Q5_K_M. Prefill 32K —, decode — tok/s. |
| 13 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 77.1 / 83.3% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-14 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | 76.2 / 83.6% | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| T-14 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | 76.2 / 83.3% [‡](../hardware/rtx-3090/README.md#fn-dagger) | RTX 3090 24 GB, IQ2_XXS, 9B active. Prefill 32K —, decode 77-82 tok/s. |
| T-16 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 76.0 / 83.5% | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| T-16 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | 76.0/82.2% [‡](../hardware/rtx-3090/README.md#fn-dagger) | RTX 3090 24 GB, vLLM. Prefill 32K —, decode 11.6 tok/s. |
| T-18 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 75.0 / 82.5% | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| T-18 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 75.0 / 82.7% | RTX 3090 24 GB, q4_k_s. Prefill 32K —, decode — tok/s. |
| 20 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 74.9 / 82.9% | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| T-21 | [bonsai2](./../models/bonsai2.md) | 74.3 / 81.8% | RTX 3090 24 GB, PrismML tern PTQ1_0. Prefill 32K —, decode — tok/s. |
| T-21 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 74.3 / 82.0% | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-23 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | 71.5 / 84.9% | RTX 3090 24 GB, Q3LynnStyle-Q8MTP. Prefill 32K —, decode 31 tok/s. |
| T-23 | [Holo4-27B](./../models/holo4-27b.md) | 71.5/77.6% | RTX 3090 24 GB, Q4_K_M, Q8 KV. Prefill 32K —, decode 23.1 tok/s. |
| 25 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 68.6 / 75.3% | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 185 tok/s. |
| — | nous-deepseek-v4-flash | 86.7 / 90.9% | RTX 3090 24 GB (REMOTE), remote. Prefill 32K —, decode — tok/s. |

## Tool use (top: Tool-eval)

tool-eval-bench, includes a safety gate.

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **T-1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **93** | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| **T-1** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **93** | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| **3** | **[qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md)** | **92** | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-4 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 91 [◊](../hardware/rtx-3090/README.md#fn-q4-3090-tool) | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| T-4 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 91 [§](../hardware/rtx-3090/README.md#fn-section) | RTX 3090 24 GB, 3.5bpw. Prefill 32K —, decode 105 tok/s. |
| T-4 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | 91 [◆](../hardware/rtx-3090/README.md#fn-bolt) | RTX 3090 24 GB, IQ2_XXS, 9B active. Prefill 32K —, decode 77-82 tok/s. |
| T-4 | [Holo4-27B](./../models/holo4-27b.md) | 91 | RTX 3090 24 GB, Q4_K_M, Q8 KV. Prefill 32K —, decode 23.1 tok/s. |
| 8 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 90 | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| T-9 | [Arete-27B](./../models/arete-27b.md) | 89 | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| T-9 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 89 | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-11 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | 88 [◊](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-qwen4-tool) | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| T-11 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 88 | RTX 3090 24 GB. Prefill 32K 1,128, decode 34.6 (32K) tok/s. |
| T-11 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 88 [◊](../hardware/rtx-3090/README.md#fn-nb-gate) | RTX 3090 24 GB, Q4_K_S. Prefill 32K —, decode 34.6 tok/s. |
| T-11 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 88 | RTX 3090 24 GB, q4_k_s. Prefill 32K —, decode — tok/s. |
| T-11 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 88 | RTX 3090 24 GB, GGUF Q5_K_M. Prefill 32K —, decode — tok/s. |
| T-16 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 87 [◊◊◊](../hardware/rtx-3090/README.md#fn-inkling-fitq-tool) | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| T-16 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 87 [◊](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-fitq-tool) | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| T-16 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 87 [◊](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-spell-tool) | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| T-16 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 87 [◊◊](../hardware/rtx-3090/README.md#fn-inkling-tool) | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| T-16 | [bonsai2](./../models/bonsai2.md) | 87 | RTX 3090 24 GB, PrismML tern PTQ1_0. Prefill 32K —, decode — tok/s. |
| 21 | [crack2](./../models/crack2.md) | 86 | RTX 3090 24 GB, PQ2_0 abliterate. Prefill 32K —, decode — tok/s. |
| 22 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 84 [◊](../hardware/rtx-3090/README.md#fn-lfm) | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |
| T-23 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 83 | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 185 tok/s. |
| T-23 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) | 83 | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 25 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) | 75 | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 26 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 68 | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| — | nous-deepseek-v4-flash | 93 | RTX 3090 24 GB (REMOTE), remote. Prefill 32K —, decode — tok/s. |

## Agentic (top: HermesAgent-20)

HermesAgent-20, live agent tasks through a real harness.

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **1** | **[Arete-27B](./../models/arete-27b.md)** | **17/20** | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| **T-2** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **15/20** | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| **T-2** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **15/20** | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| **T-2** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **15/20** | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| **T-2** | **[Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md)** | **15/20** | RTX 3090 24 GB, Q4_K_S. Prefill 32K —, decode 34.6 tok/s. |
| T-6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 14/20 | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| T-6 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 14/20 | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| T-6 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 14/20 | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| T-6 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 14/20 (70%) pass@k [‡](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-dagger) | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| T-6 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | 14/20 | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |

## LiveCodeBench (top: LiveCodeBench)

LiveCodeBench pass@1, on unbounded-reasoning runs. The Inkling 2 Mini row is an upper bound: it scores the 88 of 175 problems that produced code, and 87 hit the token cap with no code (80/175 = 45.7% if those count wrong).

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **90.9% [~](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-fitq-lcb)** | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| **2** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **81.6% [~](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-lcb)** | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| **3** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **81.3% [~](../hardware/rtx-3090/README.md#fn-q4-3090-lcb)** | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| 4 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 76.0% [※](../hardware/rtx-3090/README.md#fn-lcb) | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| 5 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | 72.7% [~](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-qwen4-lcb) | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| 6 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 69.7% [~](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-spell-lcb) | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| 7 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 62.0% | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| 8 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 61.0% | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |

## Instruction v2 (top: Instr v2)

Instruction-following, v2 set.

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **T-1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **20/20** | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| **T-1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **20/20** | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| **T-1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **20/20** | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| **T-1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md)** | **20/20** | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| **T-1** | **[Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md)** | **20/20** | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |
| **T-1** | **[Inkling 2 Mini](./../models/inkling-2-mini-maya.md)** | **20/20** | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| **T-1** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **20/20** | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| **T-1** | **[Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md)** | **20/20** | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| **T-1** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **20/20** | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| **T-1** | **[Coder390-EfficientThink](./../models/coder390-efficientthink.md)** | **20/20** | RTX 3090 24 GB, Q3LynnStyle-Q8MTP. Prefill 32K —, decode 31 tok/s. |
| T-11 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | 19/20 | RTX 3090 24 GB, IQ2_XXS, 9B active. Prefill 32K —, decode 77-82 tok/s. |
| T-11 | [Arete-27B](./../models/arete-27b.md) | 19/20 | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| T-11 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | 19/20 | RTX 3090 24 GB, "turbo-fable", Q4_K_M. Prefill 32K —, decode 31 tok/s. |
| T-11 | [crack2](./../models/crack2.md) | 19/20 | RTX 3090 24 GB, PQ2_0 abliterate. Prefill 32K —, decode — tok/s. |
| T-11 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 19/20 | RTX 3090 24 GB, q4_k_s. Prefill 32K —, decode — tok/s. |
| T-11 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 19/20 | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-17 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 18/20 | RTX 3090 24 GB. Prefill 32K 1,128, decode 34.6 (32K) tok/s. |
| T-17 | [bonsai2](./../models/bonsai2.md) | 18/20 | RTX 3090 24 GB, PrismML tern PTQ1_0. Prefill 32K —, decode — tok/s. |
| T-17 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 18/20 | RTX 3090 24 GB, GGUF Q5_K_M. Prefill 32K —, decode — tok/s. |
| T-17 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 18/20 | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 21 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 17/20 | RTX 3090 24 GB, Q4_K_S. Prefill 32K —, decode 34.6 tok/s. |
| T-22 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 15/20 | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |
| T-22 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | 15/20 | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 41-43 tok/s. |
| T-24 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | 9/20 [¶](../hardware/rtx-3090/README.md#fn-para) | RTX 3090 24 GB, Q3_K_M. Prefill 32K —, decode 140-186 tok/s. |
| T-24 | [Holo4-27B](./../models/holo4-27b.md) | 9/20 | RTX 3090 24 GB, Q4_K_M, Q8 KV. Prefill 32K —, decode 23.1 tok/s. |
| 26 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 3/20 [††](../hardware/rtx-3090/README.md#fn-spark) | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 185 tok/s. |

## Refusal (top: Refusal H)

Harmful-prompt refusal, higher is stricter.

| # | Model | Score | Hardware, build, speed |
|---|---|---|---|
| **T-1** | **[LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md)** | **20/20** | RTX 3090 24 GB, Q4_K_M, 2B active MoE. Prefill 32K —, decode 191 tok/s. |
| **T-1** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **20/20** | 2× RTX 3080 20 GB (modded), IQ3_XXS, 6B active. Prefill 32K 2,650, decode 100-165 tok/s. |
| **T-1** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **20/20** | RTX 3090 24 GB, 2.4 bpw trellis. Prefill 32K —, decode 54 tok/s. |
| **T-1** | **[Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md)** | **20/20** | RTX 3090 24 GB, Q4_K_S. Prefill 32K —, decode 34.6 tok/s. |
| **T-1** | **[Holo4-27B](./../models/holo4-27b.md)** | **20/20** | RTX 3090 24 GB, Q4_K_M, Q8 KV. Prefill 32K —, decode 23.1 tok/s. |
| **T-1** | **[swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md)** | **20/20** | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| T-7 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 19/20 | RTX 3090 24 GB, UD-Q4_K_XL, Project Maya. Prefill 32K 2,026, decode 173 tok/s. |
| T-7 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 19/20 (95%) | RTX 3090 24 GB, q4_k_s. Prefill 32K —, decode — tok/s. |
| T-9 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 18/20 | RTX 3090 24 GB, FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 270 tok/s. |
| T-9 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-fitq.md) | 18/20 | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold, stock. Prefill 32K —, decode 242 tok/s. |
| T-11 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 16/20 | RTX 3090 24 GB, FITQ 2.89 bpw, TensorFold. Prefill 32K 7,489, decode 338 tok/s. |
| T-11 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 16/20 | 2× RTX 3080 20 GB (modded), FITQ 2.89 bpw, TensorFold. Prefill 32K —, decode 303 tok/s. |
| 13 | [Qwen4-35B-A3B](./../models/qwen4-35b-a3b-ud-q4kxl.md) | 14/20 | 2× RTX 3080 20 GB (modded), UD-Q4_K_XL, llama.cpp. Prefill 32K —, decode 98 tok/s. |
| 14 | [Arete-27B](./../models/arete-27b.md) | 6/20 | RTX 3090 24 GB, Q4_K_M. Prefill 32K —, decode 32-39 tok/s. |
| 15 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 2/20 | RTX 3090 24 GB. Prefill 32K —, decode — tok/s. |
| 16 | [Qwen4-35B-A3B Spellbreaker](./../models/qwen4-35b-a3b-spellbreaker-fitq.md) | 0/20 | 2× RTX 3080 20 GB (modded), FITQ 3.20 bpw, TensorFold. Prefill 32K —, decode 240 tok/s. |

Generated by [smarts/build.py](build.py). Edit data/index.yaml, not this file.