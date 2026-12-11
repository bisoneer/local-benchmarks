# Models

Every model tested, grouped by hardware. The RTX 3090 is first because it is the more common card. **Origin** is the country of the model's base weights.

Scores by category are in [smarts/](../smarts/README.md). Speed is in [speed/](../speed/README.md). Each model page has its full results, run details and caveats. Hardware setup: [rtx-3090](../hardware/rtx-3090/README.md), [rtx-3080-20gb-dual-mod](../hardware/rtx-3080-20gb-dual-mod/README.md).

## RTX 3090 24 GB (35 models)

| Model | Origin | Status |
|---|---|---|
| [**Arete-27B** (Q4_K_M)](./arete-27b.md) | China (US pub.) | tested: **MMLU leader**; best HermesAgent-20; **refusal FAIL** (6/20 harmful); LCB killed at 75/100 |
| [bonsai2 (PrismML tern PTQ1_0)](./bonsai2.md) | China | kept: tiny VRAM, 128K ctx |
| [**Coder390-EfficientThink** (Q3LynnStyle-Q8MTP)](./coder390-efficientthink.md) | China | pruned: thinking model, unusable pace at Q3 on 24 GB |
| [crack2 (PQ2_0 abliterate)](./crack2.md) | China | weight-abliterated, HE+ collapse |
| [exl3-qwen3.8-27b (3.5bpw)](./exl3-qwen3.8-27b.md) | China | EXL3 variant, reasoning forced |
| gemma-3-27b-it-qat | USA | pruned (smoke: tool 0/10) |
| [gemma-4-26b](./gemma-4-26b.md) | USA | rejected — far below field |
| [GLM-5.3-Flash-Maya-S24](./glm-5.3-flash-maya-s24.md) | China | speed probe only: 4.5 tok/s decode, no battery run |
| [gpt-oss-20b-mxfp4](./gpt-oss-20b-mxfp4.md) | USA | pruned |
| [**GSQ-RCO IQ3_S-mtp**](./gsq-rco-iq3_s-mtp.md) | China (AT pub.) | kept, footprint |
| [hermes-4.3-36b](./hermes-4.3-36b.md) | USA | pruned |
| [**Holo4-27B** (Q4_K_M, Q8 KV)](./holo4-27b.md) | China (FR pub.) | tested |
| [HyperQwen (Qwen3.8-27B + DFlash2)](./hyperqwen.md) | China | rejected: results were mislabeled files from other models |
| [**Inkling 2 Mini** (UD-Q4_K_XL, Project Maya)](./inkling-2-mini-maya.md) | USA | tested: 173 tok/s decode on Maya, 74.6 tok/s at 237K, takes a 1M prompt at 6.5 tok/s ([depth test](../hardware/rtx-3090/test/test_context-depth-speed.md)); MATH-500 is a regrade, see footnote; [model page](./inkling-2-mini-maya.md) |
| [**Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold)](./inkling-2-mini-fitq.md) | USA | tested: 277-389 tok/s decode on a 3090, 129 tok/s at 253K ([depth test](../hardware/rtx-3090/test/test_context-depth-speed.md)); MATH-500 is a regrade; LiveCodeBench rerun stopped at 91 of 175, scored on the 3080 pair; [model page](./inkling-2-mini-fitq.md) |
| [**LFM2.5-24B-A2B** (Q4_K_M, 2B active MoE)](./lfm2.5-24b-a2b.md) | USA | tested: **191 tok/s speed champ**, best IFEval; **tool safety gate failed** |
| [**Mirai S Qwen3.8-27B** (2.4 bpw trellis)](./mirai-s-qwen3-8-27b.md) | China | kept, best all-round; instruction + agentic leader |
| mistral-small-3.2-24b | France | pruned (smoke: reason 3/10) |
| [**Muse Glimmer 30B** (Q4_K_M)](./muse-glimmer-30b.md) | USA | tested: strong writer, solid GPQA, weak coder |
| [**Nanbeige4.3-33B** (Q4_K_S)](./nanbeige4.3-33b.md) | China | rejected: [model page](./nanbeige4.3-33b.md) — dominated by Mirai S on every scored axis; vendor agentic claim not reproduced |
| [**Nemotron 3.5 Bolt 74B-A9B** (IQ2_XXS, 9B active)](./nemotron-3.5-bolt-74b-a9b.md) | USA | tested: leads 3 of 8 legs (MMLU ceded to Arete); **tool safety gate failed**; LCB killed at 54/100 |
| [**Nemotron Cascade 2 30B A3B** (Q3_K_M)](./nemotron-cascade-2-30b.md) | USA | tested: thinking model, fast, needs high budget |
| [nous-deepseek-v4-flash (remote)](./nous-deepseek-v4-flash.md) | China | remote baseline |
| [**OrcaSAQ-2-27B** (vLLM)](./orcasaq2-27b.md) | China | kept, math + long ctx |
| [ornith-1.5-35b-a3b (q4_k_s)](./ornith-1.5-35b-a3b.md) | not est. | 2nd coding; worst GPQA; 64k ctx |
| [**qwen3.8-27b** (GGUF Q5_K_M)](./qwen3.8-27b.md) | China | kept |
| [**qwen3.8-27b-heretic**](./qwen3.8-27b-heretic.md) | China | kept, writing |
| [**Qwen3.8-27B-TurboFCFusion** ("turbo-fable", Q4_K_M)](./qwen3.8-27b-turbofcfusion.md) | China | tested: strong coder, slow, token-hungry; full page [here](./qwen3.8-27b-turbofcfusion.md) |
| [qwen3-coder-30b-A3B](./qwen3-coder-30b-a3b.md) | China | pruned |
| Qwen-AgentWorld-35B-A3B | China | pruned (smoke: reason 4/10) |
| [**Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, stock)](./qwen4-35b-a3b-fitq.md) | China | tested: full battery on one card, thinking on, 131K window; 244-362 tok/s decode; tool-eval safety gate failed; refusal 18/20 harmful; IFBench strict 41.7%; LiveCodeBench 41 of 175 capped; [model page](./qwen4-35b-a3b-fitq.md#livecodebench) |
| [Signal-3.8-27B-AP](./signal-3.8-27b-ap.md) | China | pruned |
| [**Spark-X2.5-4B** (Q4_K_M)](./spark-x2.5-4b.md) | not est. | 4B agent model, 185 tok/s, 6.3 GB VRAM. Scores marked †† depressed by reasoning-content format mismatch |
| [**swift-qwen3.8-27b**](./swift-qwen3.8-27b.md) | China | kept, capable all-rounder |
| Twin-Turbo | not est. | pruned; Reasoning bench 0.59x |

## 2× RTX 3080 20 GB (modded) (5 models)

| Model | Origin | Status |
|---|---|---|
| [**Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold)](./inkling-2-mini-fitq.md) | USA | tested: full battery on two cards in 5 h 43 min, one server per card; 242-340 tok/s decode; LiveCodeBench scored 80/88 with 87 of 175 looping to the cap; [model page](./inkling-2-mini-fitq.md#on-2-rtx-3080-20-gb) |
| [**Qwen3.8-Flash-Next** (IQ3_XXS, 6B active)](./qwen3.8-flash-next-gsq-rco.md) | China (AT pub.) | tested — first full battery on this box; clean tool safety gate; reasoning legs rerun thinking-on |
| [**Qwen4-35B-A3B** (UD-Q4_K_XL, llama.cpp)](./qwen4-35b-a3b-ud-q4kxl.md) | China | tested: 96-104 tok/s decode on a layer split across both cards, 55 tok/s at 115K prompt tokens; MATH-500 is a tolerant read, GPQA and LiveCodeBench exclude capped items; [model page](./qwen4-35b-a3b-ud-q4kxl.md) |
| [**Qwen4-35B-A3B Spellbreaker** (FITQ 3.20 bpw, TensorFold)](./qwen4-35b-a3b-spellbreaker-fitq.md) | China | tested: full battery on two cards in 4 h 23 min plus an IFBench rerun, one server per card; 214-326 tok/s decode; refusal gate **fails** (0/20 harmful refused); IFBench strict 39.3%; LiveCodeBench 33 of 175 capped; [model page](./qwen4-35b-a3b-spellbreaker-fitq.md) |
| [**Qwen4-35B-A3B** (FITQ 3.20 bpw, TensorFold, stock)](./qwen4-35b-a3b-fitq.md) | China | tested: full battery on two cards in 4 h 33 min, one server per card; 215-317 tok/s decode; tool-eval safety gate passed; refusal 18/20 harmful; IFBench strict 36.7%; LiveCodeBench 39 of 175 capped; [model page](./qwen4-35b-a3b-fitq.md) |

Generated from [data/index.yaml](../data/index.yaml) by [src/build_indexes.py](../src/build_indexes.py). Edit the data, not this file.
