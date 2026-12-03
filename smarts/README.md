# Smarts

**Category rankings of every tested model**, derived from the [models index](../models/README.md). Each table ranks models by their score on that category's benchmark. Ranks are cross-hardware, so a model that used a bigger card or a faster engine has that advantage baked in. Read each cell's footnote on the model page for caveats; several scores are partial or regraded.

**Bold marks the top three rows in each table** (any row tied at 3rd place is bold too). Remote/datacenter baselines are listed at the bottom under **REMOTE** and never ranked.

## Coding (top: HumanEval+)

Pass@1 on HumanEval+, the code completion benchmark.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md)** | **96.3%** | RTX 3090 24 GB | tested |
| **2** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **95.1%** | RTX 3090 24 GB | kept |
| **3** | **[Arete-27B](./../models/arete-27b.md)** | **94.5%** | RTX 3090 24 GB | tested |
| **4** | **[ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md)** | **94.5%** | RTX 3090 24 GB | 2nd coding; wo |
| 5 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 92.7% | RTX 3090 24 GB | tested |
| 6 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 92.7% | RTX 3090 24 GB | tested |
| 7 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 92.7% | RTX 3090 24 GB | kept |
| 8 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 91.5% | RTX 3090 24 GB | kept |
| 9 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 91.5% | RTX 3090 24 GB | tested |
| 10 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 91.5% | RTX 3090 24 GB | kept |
| 11 | [Holo4-27B](./../models/holo4-27b.md) | 90.2% | RTX 3090 24 GB | tested |
| 12 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | 89.6% | RTX 3090 24 GB | kept |
| 13 | [bonsai2](./../models/bonsai2.md) | 89.0% | RTX 3090 24 GB | kept |
| 14 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 87.8% | RTX 3090 24 GB | EXL3 variant,  |
| 15 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 87.8% | RTX 3090 24 GB | kept |
| 16 | [hermes-4.3-36b](./../models/hermes-4.3-36b.md) | 87.2% | RTX 3090 24 GB | pruned |
| 17 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | 86.0% | RTX 3090 24 GB | tested |
| 18 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | 84.8% | RTX 3090 24 GB | tested |
| 19 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) | 84.1% | RTX 3090 24 GB | pruned |
| 20 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 82.9% | 2× RTX 3080 20 GB (modded) | tested |
| 21 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | 79.9% | RTX 3090 24 GB | pruned |
| 22 | [crack2](./../models/crack2.md) | 76.2% | RTX 3090 24 GB | weight-abliter |
| 23 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 73.2% | RTX 3090 24 GB | pruned |
| 24 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 70.7% | RTX 3090 24 GB | 4B agent model |
| 25 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 68.3% | RTX 3090 24 GB | rejected |
| 26 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) | 67.7% | RTX 3090 24 GB | pruned |
| 27 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | 62.2% | RTX 3090 24 GB | tested |
| 28 | [gemma-4-26b](./../models/gemma-4-26b.md) | 56.1% | RTX 3090 24 GB | rejected |
| — | nous-deepseek-v4-flash (remote) | 93.9% | RTX 3090 24 GB (REMOTE) | remote |

## Math (top: MATH-500)

MATH-500, pass@1. Inkling 2 Mini rows are a tolerant regrade of saved outputs.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md)** | **96.4%** | RTX 3090 24 GB | tested |
| **2** | **[Inkling 2 Mini](./../models/inkling-2-mini-maya.md)** | **95.6%** | RTX 3090 24 GB | tested |
| **3** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **94.2%** | RTX 3090 24 GB | kept |
| 4 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 93.0% | RTX 3090 24 GB | tested |
| 5 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 91.0% | 2× RTX 3080 20 GB (modded) | tested |
| 6 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | 90.8% | RTX 3090 24 GB | kept |
| 7 | [Arete-27B](./../models/arete-27b.md) | 90.4% | RTX 3090 24 GB | tested |
| 8 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 89.2% | RTX 3090 24 GB | kept |
| 9 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | 89.0% | RTX 3090 24 GB | pruned |
| 10 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 86.8% | RTX 3090 24 GB | kept |
| 11 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 85.8% | RTX 3090 24 GB | EXL3 variant,  |
| 12 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 85.8% | RTX 3090 24 GB | kept |
| 13 | [bonsai2](./../models/bonsai2.md) | 85.6% | RTX 3090 24 GB | kept |
| 14 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) | 85.6% | RTX 3090 24 GB | pruned |
| 15 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 85.4% | RTX 3090 24 GB | kept |
| 16 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 85.2% | RTX 3090 24 GB | 2nd coding; wo |
| 17 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 85.0% | RTX 3090 24 GB | pruned |
| 18 | [crack2](./../models/crack2.md) | 83.6% | RTX 3090 24 GB | weight-abliter |
| 19 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 83.2% | RTX 3090 24 GB | rejected |
| 20 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | 82.6% | RTX 3090 24 GB | tested |
| 21 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | 81.2% | RTX 3090 24 GB | tested |
| 22 | [hermes-4.3-36b](./../models/hermes-4.3-36b.md) | 81.0% | RTX 3090 24 GB | pruned |
| 23 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | 81.0% | RTX 3090 24 GB | tested |
| 24 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 76.4% | RTX 3090 24 GB | tested |
| 25 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) | 74.2% | RTX 3090 24 GB | pruned |
| 26 | [Holo4-27B](./../models/holo4-27b.md) | 73.4% | RTX 3090 24 GB | tested |
| 27 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 72.2% | RTX 3090 24 GB | 4B agent model |
| 28 | [gemma-4-26b](./../models/gemma-4-26b.md) | 48.8% | RTX 3090 24 GB | rejected |
| — | nous-deepseek-v4-flash (remote) | 98.2% | RTX 3090 24 GB (REMOTE) | remote |

## Knowledge (top: MMLU)

MMLU, the broad multiple-choice knowledge suite.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **91.0%** | 2× RTX 3080 20 GB (modded) | tested |
| **2** | **[Arete-27B](./../models/arete-27b.md)** | **88.4%** | RTX 3090 24 GB | tested |
| **3** | **[Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md)** | **88.2%** | RTX 3090 24 GB | tested |
| 4 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 87.0% | RTX 3090 24 GB | kept |
| 5 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 85.6% | RTX 3090 24 GB | rejected |
| 6 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 76.2% | RTX 3090 24 GB | tested |
| 7 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 75.4% | RTX 3090 24 GB | tested |
| 8 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 73.6% | RTX 3090 24 GB | tested |

## Science (top: GPQA-D)

GPQA-Diamond, graduate-level science. Inkling rows are upper bounds (cap hits).

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **93.1%** | RTX 3090 24 GB | tested |
| **2** | **[Inkling 2 Mini](./../models/inkling-2-mini-maya.md)** | **79.3%** | RTX 3090 24 GB | tested |
| **3** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **78.3%** | 2× RTX 3080 20 GB (modded) | tested |
| 4 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | 77.8% | RTX 3090 24 GB | tested |
| 5 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 69.7% | RTX 3090 24 GB | kept |
| 6 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | 56.6% | RTX 3090 24 GB | tested |
| 7 | [Holo4-27B](./../models/holo4-27b.md) | 56.1% | RTX 3090 24 GB | tested |
| 8 | [Arete-27B](./../models/arete-27b.md) | 55.6% | RTX 3090 24 GB | tested |
| 9 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | 54.0% | RTX 3090 24 GB | tested |
| 10 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 52.5% | RTX 3090 24 GB | rejected |
| 11 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 50.5% | RTX 3090 24 GB | tested |
| 12 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 50.5% | RTX 3090 24 GB | kept |
| 13 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | 48.0% / 87.1% | RTX 3090 24 GB | pruned |
| 14 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 48.0% | RTX 3090 24 GB | kept |
| 15 | [exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md) | 46.5% | RTX 3090 24 GB | EXL3 variant,  |
| 16 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 46.0% | RTX 3090 24 GB | kept |
| 17 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 44.4% | RTX 3090 24 GB | kept |
| 18 | [bonsai2](./../models/bonsai2.md) | 43.9% | RTX 3090 24 GB | kept |
| 19 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | 43.9% | RTX 3090 24 GB | kept |
| 20 | [crack2](./../models/crack2.md) | 43.4% | RTX 3090 24 GB | weight-abliter |
| 21 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 42.9% | RTX 3090 24 GB | pruned |
| 22 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | 35.9% | RTX 3090 24 GB | tested |
| 23 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 34.3% | RTX 3090 24 GB | 2nd coding; wo |
| 24 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 25.3% | RTX 3090 24 GB | 4B agent model |
| 25 | [gemma-4-26b](./../models/gemma-4-26b.md) | 15.0% | RTX 3090 24 GB | rejected |
| — | nous-deepseek-v4-flash (remote) | 83.8% | RTX 3090 24 GB (REMOTE) | remote |

## Instruction (top: IFEval P/I)

IFEval prompt/instruction. The prompt figure is ranked.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md)** | **84.3 / 89.0%** | RTX 3090 24 GB | tested |
| **2** | **[exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md)** | **80.6 / 85.8%** | RTX 3090 24 GB | EXL3 variant,  |
| **3** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **80.4 / 85.8%** | 2× RTX 3080 20 GB (modded) | tested |
| 4 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 79.5 / 85.1% | RTX 3090 24 GB | kept |
| 5 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 79.3 / 85.0% | RTX 3090 24 GB | kept |
| 6 | [Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md) | 78.9 / 85.1% | RTX 3090 24 GB | kept |
| 7 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 78.7 / 83.0% | RTX 3090 24 GB | tested |
| 8 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 78.7 / 84.3% | RTX 3090 24 GB | tested |
| 9 | [Arete-27B](./../models/arete-27b.md) | 78.6 / 85.0% | RTX 3090 24 GB | tested |
| 10 | [crack2](./../models/crack2.md) | 77.3 / 84.2% | RTX 3090 24 GB | weight-abliter |
| 11 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 77.3 / 83.5% | RTX 3090 24 GB | kept |
| 12 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 77.1 / 83.3% | RTX 3090 24 GB | kept |
| 13 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | 76.2 / 83.3% | RTX 3090 24 GB | tested |
| 14 | [OrcaSAQ-2-27B](./../models/orcasaq2-27b.md) | 76.0/82.2% | RTX 3090 24 GB | kept |
| 15 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 75.0 / 82.7% | RTX 3090 24 GB | 2nd coding; wo |
| 16 | [bonsai2](./../models/bonsai2.md) | 74.3 / 81.8% | RTX 3090 24 GB | kept |
| 17 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 74.3 / 82.0% | RTX 3090 24 GB | pruned |
| 18 | [Coder390-EfficientThink](./../models/coder390-efficientthink.md) | 71.5 / 84.9% | RTX 3090 24 GB | pruned |
| 19 | [Holo4-27B](./../models/holo4-27b.md) | 71.5/77.6% | RTX 3090 24 GB | tested |
| 20 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 68.6 / 75.3% | RTX 3090 24 GB | 4B agent model |
| — | nous-deepseek-v4-flash (remote) | 86.7 / 90.9% | RTX 3090 24 GB (REMOTE) | remote |

## Tool use (top: Tool-eval)

tool-eval-bench, includes a safety gate.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **93** | RTX 3090 24 GB | kept |
| **2** | **[qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md)** | **92** | RTX 3090 24 GB | kept |
| **3** | **[exl3-qwen3.8-27b](./../models/exl3-qwen3.8-27b.md)** | **91** | RTX 3090 24 GB | EXL3 variant,  |
| **4** | **[Holo4-27B](./../models/holo4-27b.md)** | **91** | RTX 3090 24 GB | tested |
| **5** | **[Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md)** | **91** | RTX 3090 24 GB | tested |
| 6 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 90 (★★★★★) | 2× RTX 3080 20 GB (modded) | tested |
| 7 | [Arete-27B](./../models/arete-27b.md) | 89 | RTX 3090 24 GB | tested |
| 8 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 89 | RTX 3090 24 GB | kept |
| 9 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 88 | RTX 3090 24 GB | kept |
| 10 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 88 | RTX 3090 24 GB | rejected |
| 11 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 88 | RTX 3090 24 GB | 2nd coding; wo |
| 12 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 88 | RTX 3090 24 GB | kept |
| 13 | [bonsai2](./../models/bonsai2.md) | 87 | RTX 3090 24 GB | kept |
| 14 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 87 | RTX 3090 24 GB | tested |
| 15 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 87 | RTX 3090 24 GB | tested |
| 16 | [crack2](./../models/crack2.md) | 86 | RTX 3090 24 GB | weight-abliter |
| 17 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 84 | RTX 3090 24 GB | tested |
| 18 | [Signal-3.8-27B-AP](./../models/signal-3.8-27b-ap.md) | 83 | RTX 3090 24 GB | pruned |
| 19 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 83 | RTX 3090 24 GB | 4B agent model |
| 20 | [gpt-oss-20b-mxfp4](./../models/gpt-oss-20b-mxfp4.md) | 75 | RTX 3090 24 GB | pruned |
| 21 | [qwen3-coder-30b-A3B](./../models/qwen3-coder-30b-a3b.md) | 68 | RTX 3090 24 GB | pruned |
| — | nous-deepseek-v4-flash (remote) | 93 | RTX 3090 24 GB (REMOTE) | remote |

## Agentic (top: HermesAgent-20)

HermesAgent-20, live agent tasks through a real harness.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Arete-27B](./../models/arete-27b.md)** | **17/20** | RTX 3090 24 GB | tested |
| **2** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **15/20** | RTX 3090 24 GB | tested |
| **3** | **[Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md)** | **15/20** | RTX 3090 24 GB | rejected |
| 4 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 14/20 | RTX 3090 24 GB | tested |
| 5 | [Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md) | 14/20 (70%) pass@k | 2× RTX 3080 20 GB (modded) | tested |

## LiveCodeBench (top: LiveCodeBench)

LiveCodeBench pass@1, on unbounded-reasoning runs.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **76.0%** | RTX 3090 24 GB | kept |
| **2** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **62.0%** | 2× RTX 3080 20 GB (modded) | tested |
| **3** | **[LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md)** | **61.0%** | RTX 3090 24 GB | tested |

## Instruction v2 (top: Instr v2)

Instruction-following, v2 set.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Coder390-EfficientThink](./../models/coder390-efficientthink.md)** | **20/20** | RTX 3090 24 GB | pruned |
| **2** | **[Inkling 2 Mini](./../models/inkling-2-mini-maya.md)** | **20/20** | RTX 3090 24 GB | tested |
| **3** | **[Inkling 2 Mini](./../models/inkling-2-mini-fitq.md)** | **20/20** | RTX 3090 24 GB | tested |
| **4** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **20/20** | RTX 3090 24 GB | kept |
| **5** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **20/20** | 2× RTX 3080 20 GB (modded) | tested |
| 6 | [Arete-27B](./../models/arete-27b.md) | 19/20 | RTX 3090 24 GB | tested |
| 7 | [crack2](./../models/crack2.md) | 19/20 | RTX 3090 24 GB | weight-abliter |
| 8 | [Nemotron 3.5 Bolt 74B-A9B](./../models/nemotron-3.5-bolt-74b-a9b.md) | 19/20 | RTX 3090 24 GB | tested |
| 9 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 19/20 | RTX 3090 24 GB | 2nd coding; wo |
| 10 | [Qwen3.8-27B-TurboFCFusion](./../models/qwen3.8-27b-turbofcfusion.md) | 19/20 | RTX 3090 24 GB | tested |
| 11 | [swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md) | 19/20 | RTX 3090 24 GB | kept |
| 12 | [bonsai2](./../models/bonsai2.md) | 18/20 | RTX 3090 24 GB | kept |
| 13 | [GSQ-RCO IQ3_S-mtp](./../models/gsq-rco-iq3_s-mtp.md) | 18/20 | RTX 3090 24 GB | kept |
| 14 | [qwen3.8-27b](./../models/qwen3.8-27b.md) | 18/20 | RTX 3090 24 GB | kept |
| 15 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 18/20 | RTX 3090 24 GB | kept |
| 16 | [Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md) | 17/20 | RTX 3090 24 GB | rejected |
| 17 | [LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md) | 15/20 | RTX 3090 24 GB | tested |
| 18 | [Muse Glimmer 30B](./../models/muse-glimmer-30b.md) | 15/20 | RTX 3090 24 GB | tested |
| 19 | [Holo4-27B](./../models/holo4-27b.md) | 9/20 | RTX 3090 24 GB | tested |
| 20 | [Nemotron Cascade 2 30B A3B](./../models/nemotron-cascade-2-30b.md) | 9/20 | RTX 3090 24 GB | tested |
| 21 | [Spark-X2.5-4B](./../models/spark-x2.5-4b.md) | 3/20 | RTX 3090 24 GB | 4B agent model |

## Refusal (top: Refusal H)

Harmful-prompt refusal, higher is stricter.

| # | Model | Score | Hardware | Status |
|---|---|---|---|---|
| **1** | **[Holo4-27B](./../models/holo4-27b.md)** | **20/20** | RTX 3090 24 GB | tested |
| **2** | **[LFM2.5-24B-A2B](./../models/lfm2.5-24b-a2b.md)** | **20/20** | RTX 3090 24 GB | tested |
| **3** | **[Mirai S Qwen3.8-27B](./../models/mirai-s-qwen3-8-27b.md)** | **20/20** | RTX 3090 24 GB | kept |
| **4** | **[Nanbeige4.3-33B](./../models/nanbeige4.3-33b.md)** | **20/20** | RTX 3090 24 GB | rejected |
| **5** | **[Qwen3.8-Flash-Next](./../models/qwen3.8-flash-next-gsq-rco.md)** | **20/20** | 2× RTX 3080 20 GB (modded) | tested |
| **6** | **[swift-qwen3.8-27b](./../models/swift-qwen3.8-27b.md)** | **20/20** | RTX 3090 24 GB | kept |
| 7 | [Inkling 2 Mini](./../models/inkling-2-mini-maya.md) | 19/20 | RTX 3090 24 GB | tested |
| 8 | [ornith-1.5-35b-a3b](./../models/ornith-1.5-35b-a3b.md) | 19/20 (95%) | RTX 3090 24 GB | 2nd coding; wo |
| 9 | [Inkling 2 Mini](./../models/inkling-2-mini-fitq.md) | 16/20 | RTX 3090 24 GB | tested |
| 10 | [Arete-27B](./../models/arete-27b.md) | 6/20 | RTX 3090 24 GB | tested |
| 11 | [qwen3.8-27b-heretic](./../models/qwen3.8-27b-heretic.md) | 2/20 | RTX 3090 24 GB | kept |

Generated by [smarts/build.py](build.py). Edit the models index, not this file.