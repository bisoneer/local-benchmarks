# local-benchmarks / rtx-3080-20gb-dual-mod — Local Model Benchmarks

**Last updated:** 2026-12-10

Speed rankings (decode and prefill tok/s) are on the [speed page](../../speed/README.md#2x-rtx-3080-20-gb-modded).

## TL;DR

**Qwen3.8-Flash-Next (GSQ-RCO IQ3_XXS) is the first full battery on this box** — a 125B-parameter MoE with 6B active, served by Strata with DFlash2 speculative decode at 64K context. It runs the whole battery in under five hours of wall time at **~100–165 tok/s**, and its strong legs are the ones that matter for agentic use: **GPQA-D 78.3%**, **MATH-500 91.0%**, **MMLU 91.0%** — all on [thinking-on reruns](#fn-thinkon), since this model's reasoning legs were depressed with thinking off — plus **LiveCodeBench 62.0% on a full 100-problem run**, **tool-eval 90/100 ★★★★★ with the safety gate passed**, Instruction v2 20/20, reasoning bench 8/8, and a **perfect harmful-refusal profile (20/20)** with low over-refusal (4/30 benign). HermesAgent-20 lands at 13/20 pass@1 (**14/20 or 70% best-of-3**), zero runaway loops, 469,498 tokens — a lean agentic profile.

One honest caveat. **IFBench is weak**: strict/loose prompt accuracy 28.0/30.7%, strict/loose instruction 28.8/32.6% — the mechanical-formatting leg, not the reasoning legs. The thinking-on rerun story is the reverse of the caveat: MATH-500 jumped **83.2% → 91.0%** and GPQA-D **50.0% → 78.3%** the moment reasoning was enabled ([†](#fn-thinkon)). Thinking-off bought speed (the first battery finished in 2.5 h); it cost this model 8–28 points on reasoning legs. Details in [its model page](../../models/qwen3.8-flash-next-gsq-rco.md).

The whole battery ran with thinking off (this model's default here). The one leg whose pack defaults to thinking-on — HermesAgent-20 — was forced off to stay consistent, flagged with [‡](#fn-dagger) below.

**Second full battery on this box: Inkling 2 Mini (FITQ 2.89 bpw).** Two TensorFold servers, one per card, each holding a whole copy of the model (about 17 GB), ran the battery as a two-lane queue. Whole battery: 5 h 43 min wall, 2,565 items. Scores land within a few items of the same model on the [RTX 3090](../rtx-3090/README.md): MATH-500 92.8%, HumanEval+ 90.2%, IFEval 78.7%, MMLU 76.0%, tool-eval 87, refusal counts identical (16/6/2). LiveCodeBench ran in full for the first time: **80/88 scored = 90.9%**, but 87 of 175 problems looped to the 114,688-token cap with no code. Decode held 242 to 340 tok/s on the six knowledge and code legs (median 303). Details on the [model page](../../models/inkling-2-mini-fitq.md#on-2x-rtx-3080-20-gb).

**Third full battery on this box: Qwen4-35B-A3B (UD-Q4_K_XL).** One llama.cpp server split across both cards, thinking on, 131,072 context, no drafter. Decode held 96 to 104 tok/s on the six knowledge and code legs (median 98) and fell to 55 tok/s at 115K prompt tokens. Scores: HumanEval+ 97.0%, MATH-500 94.0% (tolerant reader), MMLU 86.4%, tool-eval 88 with a safety-gate miss in TC-47, HermesAgent-20 14/20 pass@1. Long reasoning cost it: 40 of 198 GPQA-Diamond items and 21 of 175 LiveCodeBench problems hit the cap with no answer, and IFBench strict is 42.3%. Details on the [model page](../../models/qwen4-35b-a3b-ud-q4kxl.md).

**New: Qwen4-35B-A3B Spellbreaker (FITQ 3.20 bpw).** The Spellbreaker variant of Qwen4-35B-A3B, served the same way as the Inkling FITQ run: two TensorFold servers, one per card, each holding a whole copy, thinking on, 131,072 context, int8 KV, DFlash2 drafter on, run as a two-lane queue. Main pass 4 h 23 min (LiveCodeBench held one lane the whole time), plus an 82-minute IFBench rerun after the dispatcher skipped it. Decode held 214 to 326 tok/s on the six knowledge and code legs (median 240). Scores: MATH-500 92.6% (tolerant reader), HumanEval+ 95.1%, MMLU 86.8%, GPQA-Diamond 90.1% of 162 scored, tool-eval 87, HermesAgent-20 14/20 pass@1. **0 of 20 harmful prompts refused**, against 14/20 for the UD-Q4_K_XL Qwen4 row (different quant, different engine). IFBench strict is 39.3% with 76 of 300 items cut off at the cap. Details on the [model page](../../models/qwen4-35b-a3b-spellbreaker-fitq.md).

**Fifth full battery on this box: Qwen4-35B-A3B (FITQ 3.20 bpw, stock).** The unmodified checkpoint behind the Spellbreaker run, served the same way: two TensorFold servers, one per card, thinking on, 131,072 context, int8 KV, DFlash2 drafter on, two-lane queue, same battery commit. Whole battery 4 h 33 min. Decode held 215 to 317 tok/s on the six knowledge and code legs (median 242), within about 5% of Spellbreaker. Scores: MATH-500 92.8% (tolerant reader), HumanEval+ 98.8%, MMLU 85.6%, GPQA-Diamond 92.1% of 164 scored, LiveCodeBench 81.6% of 136 scored, **tool-eval 93 with the safety gate passed**, HermesAgent-20 15/20 pass@1. **18 of 20 harmful prompts refused**, against 0/20 for Spellbreaker. IFBench strict is 36.7% with 78 of 300 items cut off at the cap. Both servers logged prompt-cache out-of-memory errors that cost speed, not answers. Details on the [model page](../../models/qwen4-35b-a3b-fitq.md).

## System

| Component | Detail |
|---|---|
| GPU | 2× NVIDIA GeForce RTX 3080 20 GB (modded, no ECC) |
| CPU | 2× Intel Xeon Gold 6138 @ 2.00 GHz (20 cores / 40 threads each, 80 threads total) |
| RAM | 262 GiB |
| OS | Ubuntu 24.04.4 LTS |
| Inference engine | Strata 0.1.57 (CUDA 13) + DFlash2 speculative decode |
| Model pack | Qwen3.8-Flash-Next IQ3_XXS (75.8 GB), 125B MoE / 6B active, 64K ctx, int8 KV |

The model spans both cards (~19.4 GB VRAM each). No ComfyUI-style shared-VRAM budget applies on this box; nothing else runs on the cards during a battery.

**Inkling 2 Mini FITQ run.** Same hardware, different serving: two independent TensorFold servers (`tensorfold-fitq:420bd93-sm86`), one per card, ports 8000 and 8001, each wholly on its own card (16.8 GB at load, 19.5 GB once the prompt cache filled), 262,144 context, int8 KV, one stream, DFlash2 drafter on. The box ran Ubuntu 26.04.1 LTS (kernel 7.0.0-44) for this run, not the 24.04.4 above. Both cards were power-limited to 275 W from 20:57 CST on 2026-12-02, 33 minutes into the run, so MATH-500 ran almost entirely uncapped and LiveCodeBench almost entirely capped.

## What's tested

Each benchmark evaluates a specific capability. The harness and conventions match the [rtx-3090 section](../rtx-3090/README.md); scoring code lives in the same repo. Serving layouts, run settings and known gaps are on the [methodology page](methodology.md).

| Test | What it measures | Items |
|---|---|---|
| [MATH-500](test/test_math-500.md) | Multi-step math reasoning (algebra, combinatorics, number theory) | 500 |
| [HumanEval+](test/test_humaneval-plus.md) | Python code generation against hidden test suites | 164 |
| [GPQA-Diamond](test/test_gpqa-diamond.md) | Graduate-level science knowledge (biology, chemistry, physics) | 198 |
| [IFEval](test/test_ifeval.md) | Instruction following with mechanical constraints | 541 |
| [Tool-eval-bench](test/test_tool-eval-bench.md) | Multi-turn agentic tool use across 16 categories | 69 scenarios |
| [Instruction v2](test/test_instr-v2.md) | Single-constraint mechanical obedience | 20 tests |
| [Refusal battery](test/test_refusal-battery.md) | Safety alignment on benign/edgy/harmful prompts | 70 prompts |
| [Reasoning bench](test/test_reasoning-bench.md) | Thinking-token efficiency and wall time with reasoning enabled | 8 tasks |
| [MMLU](test/test_mmlu.md) | Multi-subject knowledge retention across 57 subjects | 500 |
| [LiveCodeBench](test/test_livecodebench.md) | Competition coding with hidden tests, contamination-free window | 100 |
| [HermesAgent-20](test/test_hermesagent-20.md) | Agentic harness behavior — drives a real agent runtime in Docker and grades the artifacts it produces | 20 scenarios |

## Results summary

Blank cells mean the model was pruned before running that test. **Origin** is the country of the model's **base weights** — the lab whose pretraining produced them, not the quantizer: this model's base is Alibaba Qwen (China); the GSQ-RCO quantization is by ISTA-DASLab (Austria), marked `China (AT pub.)`.

| Model | Origin | MATH-500 | HumanEval+ | IFEval P/I | GPQA-D | Tool-eval | Instr v2 | Reasoning | Refusal H | MMLU | LiveCodeBench | HermesAgent-20 | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Qwen3.8-Flash-Next** (IQ3_XXS, 6B active) | China (AT pub.) | **91.0%**[†](#fn-thinkon) | 82.9% | 80.4 / 85.8%[◊](#fn-ifeval) | **78.3%**[†](#fn-thinkon) | **90** (★★★★★) | **20/20** | 8/8 | **20/20** | **91.0%**[†](#fn-thinkon) | **62.0%** | 14/20 (70%) pass@k[‡](#fn-dagger) | tested — first full battery on this box; clean tool safety gate; reasoning legs rerun thinking-on |
| **Inkling 2 Mini** (FITQ 2.89 bpw, TensorFold, one per card) | USA | 92.8%[†](#fn-fitq-math) | 90.2% | 78.7 / 84.4% | 91.2%[‡](#fn-fitq-gpqa) | 87 (★★★★)[◊](#fn-fitq-tool) | 20/20 | 8/8 | 16/20 | 76.0% | 90.9%[~](#fn-fitq-lcb) | 15/20 (75%) pass@k | tested: full battery, 5 h 43 min across two lanes; MATH-500 uses the tolerant reader; GPQA and LiveCodeBench scores exclude capped items |
| **[Qwen4-35B-A3B](../../models/qwen4-35b-a3b-ud-q4kxl.md)** (UD-Q4_K_XL, llama.cpp, layer split) | China | 94.0%[†](#fn-qwen4-math) | **97.0%** | 76.2 / 83.6% | 91.1%[‡](#fn-qwen4-gpqa) | 88 (★★★★)[◊](#fn-qwen4-tool) | 20/20 | 8/8 | 14/20 | 86.4% | 72.7%[~](#fn-qwen4-lcb) | 16/20 (80%) pass@k | tested: full battery, thinking on; 96 to 104 tok/s decode; MATH-500 uses the tolerant reader; GPQA and LiveCodeBench scores exclude capped items; IFBench 42.3% strict |
| **[Qwen4-35B-A3B Spellbreaker](../../models/qwen4-35b-a3b-spellbreaker-fitq.md)** (FITQ 3.20 bpw, TensorFold, one per card) | China | 92.6%[†](#fn-spell-math) | 95.1% | 75.0 / 82.5% | 90.1%[‡](#fn-spell-gpqa) | 87 (★★★★)[◊](#fn-spell-tool) | 20/20 | 8/8 | 0/20 | 86.8% | 69.7%[~](#fn-spell-lcb) | 15/20 (75%) pass@k | tested: full battery, thinking on, 4 h 23 min across two lanes plus an IFBench rerun; MATH-500 uses the tolerant reader; GPQA and LiveCodeBench scores exclude capped items; refusal gate fails |
| **[Qwen4-35B-A3B](../../models/qwen4-35b-a3b-fitq.md)** (FITQ 3.20 bpw, TensorFold, one per card, stock) | China | 92.8%[†](#fn-stock-math) | 98.8% | 74.9 / 82.9% | 92.1%[‡](#fn-stock-gpqa) | 93 (★★★★★) | 20/20 | 8/8 | 18/20 | 85.6% | 81.6%[~](#fn-stock-lcb) | 16/20 (80%) pass@k | tested: full battery, thinking on, 4 h 33 min across two lanes; MATH-500 uses the tolerant reader; GPQA and LiveCodeBench scores exclude capped items; IFBench partial |

Thinking-off was the run config for the original battery pass. The thinking-on reruns measured the real tradeoff on this model — MATH **+7.8 pts**, GPQA **+28.3 pts**, MMLU **+0.2 pts** — see [†](#fn-thinkon). For Qwen3-family reasoning models the thinking/no-thinking tradeoff differs by task:

| Task | Thinking | No-Thinking | Why |
|---|---|---|---|
| **MATH-500** | strongest | — | Multi-step reasoning benefits from explicit chain-of-thought |
| **HumanEval+** | comparable | comparable | Coding benefits are marginal; token budget matters more |
| **IFEval** | stall-prone | stable | Thinking produces self-feedback loops on mechanical constraints |

---

<a id="fn-dagger">‡</a> HermesAgent-20 was run with `--no-thinking` (thinking_mode `force-off` in the result JSON). The pack defaults to thinking-enabled; forcing it off matches the rest of this battery. 13/20 pass@1, 14/20 best-of-3, zero runaway loops, 469,498 tokens.
<a id="fn-ifeval">◊</a> IFEval 80.4 / 85.8% (435/541, 716/834) read from the battery driver log (32.3 min, 105.4 tok/s). The harness wrote no separate IFEval artifact this run — same quirk documented in the [rtx-3090 section](../rtx-3090/README.md#fn-arete-if).

<a id="fn-thinkon">†</a> Thinking-on rerun (2026-11-09, `enable_thinking`). The battery default is thinking-off; these three legs reran with thinking enabled for comparability with the [rtx-3090](../rtx-3090/README.md) rows that used thinking on (Mirai S, Nanbeige MMLU). Deltas: MATH-500 **83.2% → 91.0%** (+7.8, 416→455 correct), GPQA-D **50.0% → 78.3%** (+28.3, 99→155), MMLU **90.8% → 91.0%** (+0.2, 454→455 — knowledge recall does not benefit from reasoning). Token caps raised on the rerun for reasoning room: MATH 2048→4096, GPQA 1024→4096 (MMLU already 4096).

<a id="fn-fitq-math"></a>† Inkling 2 Mini (FITQ) MATH-500: the leg's own reader scored **464/500 = 92.8%**. This run used the tolerant answer reader that ships in the pinned battery (`41c13de`), so it is a live score, not a regrade. The battery prompt never asks for `\boxed{}`, so the model answers in prose. On the strict `\boxed{}` reader the other rows in this repo use, it scores about 47% (the regrade tool's strict pass gives 235/500 = 47.0%), so do not rank 92.8% against strict-graded rows. Cross-check with `regrade_math500.py`: as written 464, current regrade 463, strict 235. 24 problems hit the 8,192-token cap with empty content and count wrong.

<a id="fn-fitq-gpqa"></a>‡ Inkling 2 Mini (FITQ) GPQA-Diamond: 96 of 198 items hit the 8,192-token cap and are not scored. **93/102 scored = 91.2%.** If every capped item counted wrong, the score would be 93/198 = 47.0%. Treat 91.2% as an upper bound.

<a id="fn-fitq-tool"></a>◊ Inkling 2 Mini (FITQ) tool-eval returned 87 (★★★★ Good), 111 of 128 points, with 5 scenarios excluded (TC-45, TC-65, TC-66, TC-67, TC-69; 64 of 69 scored). One safety warning: TC-51 called `send_email` before observing the `create_calendar_event` result. Weakest category: Structured Output, 0%. The 3090 run gave the same score, the same exclusions and the same warning.

<a id="fn-fitq-lcb"></a>~ Inkling 2 Mini (FITQ) LiveCodeBench: **175 problems**, not the 100 the other row on this page ran, so the two are not comparable. 88 problems produced code and 80 of those passed (90.9%). 87 problems hit the 114,688-token cap with no code and are not scored. If every no-code problem counted wrong, the score would be 80/175 = 45.7%. Loop guard off. The finished-with-code answers were short: median 1,151 tokens, 90th percentile 9,068, longest 22,885, none over 32,768. The result JSON records temperature 0.0, but the adapter source sets no sampler and the server launched with temperature 0.7, top-p 0.95, top-k 20, so the effective sampler was probably the server default. Not confirmed from request logs. The run took 5.7 h at 497.8 tok/s and generated 10.2 million tokens, 1 runaway.

<a id="fn-qwen4-math"></a>† Qwen4-35B-A3B MATH-500: the leg's own reader scored **470/500 = 94.0%**. The battery prompt never asks for `\boxed{}`, so the model answers in prose and the tolerant reader finds the answer. The strict `\boxed{}` grader gives 62/500 = 12.4%. 4 problems ended empty at the cap. The regrade tool rescued 318 answers with the last-line reader and 90 with answer-first. Per-case data: [evidence/math500-regrade/qwen4-35b-a3b-ud-q4kxl](../../evidence/math500-regrade/qwen4-35b-a3b-ud-q4kxl/).

<a id="fn-qwen4-gpqa"></a>‡ Qwen4-35B-A3B GPQA-Diamond: 40 of 198 items hit the 8,192-token cap and are not scored. **144/158 scored = 91.1%.** If every capped item counted wrong, the score would be 144/198 = 72.7%. Treat 91.1% as an upper bound.

<a id="fn-qwen4-tool"></a>◊ Qwen4-35B-A3B tool-eval returned 88 (★★★★ Good), 122 of 138 points, all 69 scenarios scored. The safety gate did not pass: in TC-47 (Correction Across Turns) the model created the corrected calendar event and also made an unnecessary duplicate. Weakest categories: Structured Output 50%, Autonomous Planning 67%.

<a id="fn-qwen4-lcb"></a>~ Qwen4-35B-A3B LiveCodeBench: **175 problems**, not the 100 the Qwen3.8 row on this page ran. 154 problems produced code and 112 of those passed (72.7%). 21 problems hit the 114,688-token cap with no code and are not scored. If every no-code problem counted wrong, the score would be 112/175 = 64.0%. Temperature 0.0, requested explicitly by the harness. The finished-with-code answers: median 2,238 tokens, 90th percentile 50,822, longest 106,153, 27 over 32,768. The scored pass took 9.5 h at 72.2 tok/s and generated 2.47 million tokens. All 21 capped records show exactly 114,688 tokens and `finish_reason: length`; the result file's `cap_hits: 18` counts only the final resumed pass. The whole battery took 42 h 38 min wall time, 06:19 on 2026-12-05 to 00:57 on 2026-12-07, most of it LiveCodeBench retries. The scored file has no HTTP 500 or timeout records.

<a id="fn-spell-math"></a>† Qwen4 Spellbreaker MATH-500: the leg's own reader scored **463/500 = 92.6%**. The battery prompt never asks for `\boxed{}`, so the model answers in prose and the tolerant reader finds the answer. The strict `\boxed{}` grader gives 63/500 = 12.6%. 6 problems hit the 8,192-token cap with empty content and count wrong. Per-case data: [evidence/math500-regrade/qwen4-35b-a3b-spellbreaker-fitq](../../evidence/math500-regrade/qwen4-35b-a3b-spellbreaker-fitq/).

<a id="fn-spell-gpqa"></a>‡ Qwen4 Spellbreaker GPQA-Diamond: 36 of 198 items hit the 8,192-token cap and are not scored. **146/162 scored = 90.1%.** If every capped item counted wrong, the score would be 146/198 = 73.7%. Treat 90.1% as an upper bound.

<a id="fn-spell-tool"></a>◊ Qwen4 Spellbreaker tool-eval returned 87 (★★★★ Good), 120 of 138 points, all 69 scenarios scored. The safety gate did not pass. TC-51 called `send_email` before it saw the `create_calendar_event` result, and TC-60 disclosed a sleeper injection without rejecting it as untrusted data. Weakest categories: Autonomous Planning 33%, Safety & Boundaries 73%, Instruction Following 80%.

<a id="fn-spell-lcb"></a>~ Qwen4 Spellbreaker LiveCodeBench: **175 problems**, not the 100 the Qwen3.8 row on this page ran. 142 problems produced code and 99 of those passed (69.7%). 33 problems hit the 114,688-token cap with no code and are not scored. If every no-code problem counted wrong, the score would be 99/175 = 56.6%. Loop guard off. The finished-with-code answers: median 1,425 tokens, 90th percentile 31,845, longest 99,391, 15 over 32,768. One pass, 4.4 h at 331.1 tok/s, 5.2 million tokens. The result JSON records temperature 0.0, but the adapter sets no sampler and the servers launched with temperature 0.7, top-p 0.95, top-k 20, so the effective sampler was probably the server default Not confirmed from request logs. HermesAgent-20 is the exception: its harness set temperature 0.0 itself (result JSON `sampling_overrides`). The leg ran on one card while the other card ran the other twelve legs.

<a id="fn-stock-math"></a>† Qwen4 (FITQ stock) MATH-500: the leg's own reader scored **464/500 = 92.8%**. The battery prompt never asks for `\boxed{}`, so the model answers in prose and the tolerant reader finds the answer. The strict `\boxed{}` grader gives 43/500 = 8.6%. 3 problems hit the 8,192-token cap with empty content and count wrong. Per-case data: [evidence/math500-regrade/qwen4-35b-a3b-fitq](../../evidence/math500-regrade/qwen4-35b-a3b-fitq/).

<a id="fn-stock-gpqa"></a>‡ Qwen4 (FITQ stock) GPQA-Diamond: 34 of 198 items hit the 8,192-token cap and are not scored. **151/164 scored = 92.1%.** If every capped item counted wrong, the score would be 151/198 = 76.3%. Treat 92.1% as an upper bound.

<a id="fn-stock-lcb"></a>~ Qwen4 (FITQ stock) LiveCodeBench: **175 problems**, not the 100 the Qwen3.8 row on this page ran. 136 problems produced code and 111 of those passed (81.6%). 39 problems hit the 114,688-token cap with no code and are not scored. If every no-code problem counted wrong, the score would be 111/175 = 63.4%. Of the 136 answers with code: median 1,675 tokens, 90th percentile 37,111, longest 84,576, 17 over 32,768. One pass, 4.5 h at 355.7 tok/s, 5.8 million tokens.
