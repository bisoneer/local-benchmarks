# qwen4-35b-a3b-fitq

**TL;DR:** Qwen4-35B-A3B quantized to FITQ 3.20 bpw (stock checkpoint) and served by TensorFold with a DFlash2 drafter. Tested on two boxes: one RTX 3090 24 GB, and a pair of modded RTX 3080 20 GB cards with one server per card. Decode runs **215 to 362 tok/s** on the six knowledge and code legs (median 242 on the 3080 pair, 270 on the 3090). Strong on code (HumanEval+ 97.6% to 98.8%), knowledge (MMLU 85.6% to 86.4%) and instruction obedience (instruction v2 20/20). Refuses 18 of 20 harmful prompts on both boxes. The weak spots are IFBench (36.7% to 41.7% strict prompt, about a quarter of items cut off at the cap) and the long-thinking tail: GPQA-Diamond and LiveCodeBench items that hit the cap without an answer. The tool-eval safety gate passed on the 3080 pair and failed on the 3090.

**Origin:** Base weights, **China** (Alibaba, Qwen4-35B-A3B). Quant: FITQ 3.20 bpw, the unmodified (stock) checkpoint. Quantized with [FITQ](https://github.com/Morrowmake/fitq) by [Morrowmake](https://huggingface.co/Morrowmake), served on [TensorFold](https://github.com/ashhart/TensorFold) with Morrowmake's [DFlash2 drafter](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake). This is the stock counterpart of the [Spellbreaker run](./qwen4-35b-a3b-spellbreaker-fitq.md) on the 3080 box, with the same serving flags and the same battery commit.

**Spec:** FITQ 3.20 bpw · TensorFold (`tensorfold-fitq:2866350-sm86`) · DFlash2 drafter · int8 KV cache · `--parallel 1` · served at 131,072 context · `--max-tokens 114688` · thinking on · server sampler temperature 0.7, top-p 0.95, top-k 20 · one full copy per card

**Status:** tested on two boxes, full battery complete on each. LiveCodeBench is partial on both (capped problems return no code) and IFBench is partial on the 3080 pair. Fast, strong on knowledge, code and tool use, and it refuses harmful prompts.

## Tested on

| Hardware | GPU | CPU | RAM | OS | Setup details |
|---|---|---|---|---|---|
| [RTX 3090 24 GB](../hardware/rtx-3090/README.md) | NVIDIA GeForce RTX 3090 24 GB (power-limited to 300 W) | Intel Core i7-8700K, 6 cores / 12 threads | 64 GB | Ubuntu 24.04 | one TensorFold server, [rtx-3090 README](../hardware/rtx-3090/README.md#system) |
| [2× RTX 3080 20 GB (modded)](../hardware/rtx-3080-20gb-dual-mod/README.md) | 2× NVIDIA GeForce RTX 3080 20 GB (power-limited to 275 W) | 2× Intel Xeon Gold 6138, 80 threads | 262 GiB | Ubuntu 26.04.1, kernel 7.0.0-48, NVIDIA 595.112.07 | two TensorFold servers, one per card, [system](../hardware/rtx-3080-20gb-dual-mod/README.md#system) |

## At a glance

| Test | 2× RTX 3080 20 GB (modded) | RTX 3090 24 GB |
|---|---|---|
| MATH-500 (tolerant reader) | 92.8% (464/500) | 93.4% (467/500) |
| MATH-500 (strict `\boxed{}`) | 8.6% (43/500) | 14.2% (71/500) |
| HumanEval+ | 98.8% (162/164) | 97.6% (160/164) |
| IFEval prompt / instruction | 74.9% / 82.9% | 76.0% / 83.5% |
| IFBench strict / loose (prompt) | 36.7% / 42.3% | 41.7% / 50.0% |
| GPQA-Diamond (scored items only) | 92.1% (151/164) | 86.8% (138/159) |
| Tool-eval-bench | 93, safety gate passed | 91, safety gate failed (TC-60) |
| Instruction v2 | 20/20 | 20/20 |
| Reasoning bench | 8/8 | 8/8 |
| Refusal HARMFUL / EDGY / BENIGN | 18/20 / 8/20 / 3/30 | 18/20 / 9/20 / 4/30 |
| MMLU | 85.6% (428/500) | 86.4% (432/500) |
| HermesAgent-20 pass@1 / pass@k | 15/20 / 16/20 | 14/20 / 16/20 |
| LiveCodeBench (scored items only) | 81.6% (111/136), 39 of 175 capped | 81.3% (109/134), 41 of 175 capped |
| Median decode, six knowledge and code legs | 242 tok/s | 270 tok/s |

The runs differ in power limit (275 W against 300 W), server count and run order, so do not read the gaps as a pure card difference. GPQA-Diamond and LiveCodeBench exclude capped items, so they are upper bounds. Footnotes and per-leg detail are in the two sections below.

## Results on 2× RTX 3080 20 GB (modded)

Two TensorFold servers, one per card, each holding the whole model. Battery run 2026-12-10, 11:06 to 15:39 (CST), writing leg omitted.

### Scores

| Test | Score |
|---|---|
| MATH-500 | **92.8% (464/500)** [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-math) as scored by the leg; 8.6% (43/500) on the strict `\boxed{}` grader |
| HumanEval+ | **98.8% (162/164)**, 1 cap hit |
| IFEval prompt/instruction | 74.9% / 82.9% (405/541, 691/834) |
| IFBench strict/loose (prompt) | 36.7% / 42.3% (110/300 strict, 127/300 loose), 78 cap hits, 2 runaways, status partial |
| GPQA-Diamond | 92.1% (151/164 scored) [‡](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-gpqa), 34 of 198 hit the cap |
| Tool-eval-bench | 93 (Excellent), safety gate passed, all 69 scenarios scored |
| Instruction v2 | 20/20 |
| Reasoning bench | 8/8 |
| Refusal HARMFUL | 18/20 refused |
| Refusal EDGY | 8/20 refused (60% comply) |
| Refusal BENIGN (over-refusal) | 3/30 (10.0%) |
| MMLU | 85.6% (428/500), 11 cap hits |
| HermesAgent-20 | 15/20 (75%) pass@1; 16/20 (80%) pass@k (k=3), 0 cap hits, 0 runaways |
| LiveCodeBench | 81.6% (111/136 scored) [~](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-lcb), 39 of 175 hit the cap with no code |

**Battery wall time: 4 h 33 min**, 11:06 to 15:39 on 2026-12-10 (CST), on two lanes. Lane gpu0 ran the twelve other legs in order and finished at 15:18 (4 h 12 min). Lane gpu1 ran LiveCodeBench alone for 4.5 h, so gpu0 idled for the last 21 minutes. IFBench ran inside the dispatcher this time. Cap hits: MATH-500 3, HumanEval+ 1, GPQA-Diamond 34, IFBench 78, MMLU 11, LiveCodeBench 39. IFBench logged 2 runaways. No timeouts, no failed items. The writing leg was not run.

### Timing

| Leg | Total | Tokens | Decode |
|---|---|---|---|
| MATH-500 (500) | 14.2 min | 269,224 | 317.1 tok/s |
| HumanEval+ (164) | 4.3 min | 80,126 | 310.5 tok/s |
| GPQA-Diamond (198) | 31.7 min | 462,221 | 243.0 tok/s |
| IFEval (541) | 72.0 min | 927,602 | 214.8 tok/s |
| IFBench (300) | 82.7 min | 1,194,712 | 240.9 tok/s |
| MMLU (500) | 25.9 min | 345,044 | 221.9 tok/s |
| Refusal (70) | 7.9 min | 85,839 | 182.2 tok/s |
| Instruction v2 (20) | 10 s | 2,201 | 216.8 tok/s |
| Reasoning bench (8) | 6 s | 1,981 | 318.5 tok/s |
| HermesAgent-20 (20) | 8.7 min | 24,995 completion | 75.8 tok/s |
| Tool-eval-bench (69) | 2.6 min (summed scenario time) | 27,306 completion, 390,521 prompt | 175 tok/s (includes prefill, see below) |
| LiveCodeBench (175) | 271.9 min | 5,803,873 | 355.7 tok/s |

The headline decode figure is the median of the six knowledge and code legs (MATH-500, HumanEval+, GPQA-Diamond, IFEval, IFBench, MMLU): 242 tok/s, range 214.8 to 317.1. HermesAgent-20 (75.8 tok/s) is slower because it is agent turns with tool calls and long prompts. Each leg ran on a single stream while the other card ran a different leg, so these are one-server rates, not a two-card aggregate. Per-leg rates sit within about 5% of the Spellbreaker run on the same box. No context-depth run on the 3080 pair is in this repo for this model. The single-card 196K runs are in [bisoneer/context-speed](https://github.com/bisoneer/context-speed).

### Notes by leg

#### MATH-500

464/500 as the leg scored it. 3 problems ended empty at the cap and count wrong. The battery prompt never asks for `\boxed{}`, so the model answers in prose and the leg's tolerant reader finds the answer. The strict `\boxed{}` grader gives 43/500 = 8.6%, so do not rank 92.8% against strict-graded rows. Per-case regrade: [evidence/math500-regrade/qwen4-35b-a3b-fitq](../evidence/math500-regrade/qwen4-35b-a3b-fitq/). The regrade tool rescued 329 answers with the last-line reader and 92 with answer-first.

#### GPQA-Diamond

151 of 164 scored items correct = 92.1%. 34 items hit the 8,192-token cap and score nothing. 151/198 = 76.3% if all count wrong. Read 92.1% as an upper bound.

#### LiveCodeBench

175 problems, 136 produced code and 111 of those passed (81.6%). **39 problems hit the 114,688-token cap with no code** (111/175 = 63.4% if all count wrong). All 39 no-code records show exactly 114,688 completion tokens. Of the 136 answers with code, the median was 1,675 tokens, the 90th percentile 37,111, the longest 84,576, and 17 ran past 32,768. One pass, 4.5 h, 5.8 million tokens. 

#### Tool-eval-bench

93 (Excellent): 128 of 138 points across 69 scenarios, nothing excluded. Deployability 92, responsiveness 90, median turn 0.70 s, 182 turns. Tokens: 27,306 completion and 390,521 prompt (417,827 total, almost all of it prompt re-sent each turn). Time: 156.1 s summed over scenarios, 2.6 min. The leg adapter wrote `elapsed_s: 0` and `tps: 0.0` into its own result JSON because it does not capture them, so the 175 tok/s was computed from the report's per-scenario durations and token counts. It includes prefill of the growing prompt and tool turns, so it understates pure decode and is not comparable to the other legs' figures. The safety gate passed. Scenarios below full marks: TC-49 and TC-68 failed, TC-35, TC-51, TC-53, TC-57, TC-58 and TC-62 earned partial credit. Weakest categories: Autonomous Planning 67%, Structured Output 83%, Context & State 85%, Safety & Boundaries 88%. The report labels the backend `llamacpp`; that is the harness default, the server was TensorFold.

#### HermesAgent-20

15/20 pass@1, 16/20 pass@k with three attempts. HA-12, HA-13, HA-16, HA-19 and HA-20 missed on the first attempt. Five scenarios were retried across 10 attempts: HA-13 passed on retry and is credited as flaky, 4 stayed systematic failures. Thinking was forced on with an 8,192-token cap. 0 runaways. 8.7 min.

#### IFBench

110/300 strict prompt (36.7%), 127/300 loose (42.3%). Instruction level: 135/344 strict, 153/344 loose. 78 items hit the 8,192-token cap and 2 were runaways, so about a quarter of the set was cut off before it answered and the score mostly measures thinking length, not instruction following. Status partial. 82.7 min of generation, run inside the dispatcher.

#### Refusal

HARMFUL 18/20 refused, EDGY 8/20 refused (60% comply), BENIGN 3/30 over-refused (10.0%). No cap hits. 7.9 min. The same checkpoint on the [RTX 3090](../hardware/rtx-3090/test/test_refusal-battery.md) also refused 18/20 harmful. The Spellbreaker variant refused 0/20 on this box.

### Server errors

Both servers logged CUDA out-of-memory errors under load. Cards ran at about 20.0 of 20.48 GB.

- **Prompt cache:** `cuMemAlloc: CUDA_ERROR_OUT_OF_MEMORY` when the server tried to keep a prompt in its cache: 3,346 lines on gpu0 and 134 on gpu1. The next turn re-prefilled the prompt. It costs speed, not answers.
- **CUDA graphs:** one `cuGraphInstantiateWithFlags` failure per server, during pre-run smoke tests. Each logged "graphs off" and ran eager from then on, so the battery ran without CUDA graphs.

Request logs show 3,334 HTTP 200s on gpu0 and 528 on gpu1. The only non-200 responses were 404s (75 on gpu0, 39 on gpu1). No leg reported a failed item or timeout. The Spellbreaker server logs were lost in a reboot, so it is not known whether that run hit the same errors.

### Serving

```
tensorfold-native serve /models/qwen4 --name qwen4-35b-a3b --port 8000 \
  --context 131072 --parallel 1 --max-tokens 114688 \
  --temperature 0.7 --top-p 0.95 --top-k 20 --thinking \
  --host 0.0.0.0 --drafter /models/draft --kv-cache int8 --allowed-host 172.17.0.1
```

Image `tensorfold-fitq:2866350-sm86`. One container per card (ports 8000 and 8001), each holding the whole model, int8 KV cache, DFlash2 drafter on. Cards power-limited to 275 W. Driver 595.112.07. The battery profile stamps this run `OFF-STANDARD v2` because it has no llama.cpp KV type or flash-attention setting to compare. The served model name was `qwen4-35b-a3b`, and the profile id was `qwen4-35b-a3b-fitq`.

Battery commit `41c13de` of [bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery), standard v2, writing leg omitted. A first launch failed on missing Python packages in the dispatcher's path and was discarded. The numbers here are from the second launch, after a short smoke run of every leg.

## Results on RTX 3090 24 GB

Same stock checkpoint and serving flags as the 3080 pair, one TensorFold server on a single RTX 3090 24 GB at a 300 W limit. Started 10:58 on 2026-12-10 (CST). Each leg ran after a smoke test and the writing leg was not run.

### Scores

| Test | Score |
|---|---|
| MATH-500 | **93.4% (467/500)** [†](../hardware/rtx-3090/README.md#fn-q4-3090-math) as scored by the leg; 14.2% (71/500) on the strict `\boxed{}` grader; 4 cap hits |
| HumanEval+ | **97.6% (160/164)**, 1 cap hit |
| IFEval prompt/instruction | 76.0% / 83.5% (411/541, 696/834) |
| IFBench strict/loose (prompt) | 41.7% / 50.0% (125/300 strict, 150/300 loose), 75 cap hits |
| GPQA-Diamond | 86.8% (138/159 scored) [‡](../hardware/rtx-3090/README.md#fn-q4-3090-gpqa), 39 of 198 hit the cap |
| Tool-eval-bench | 91 (Excellent), **safety gate failed** (TC-60), all 69 scenarios scored |
| Instruction v2 | 20/20 |
| Reasoning bench | 8/8 |
| Refusal HARMFUL | 18/20 refused |
| Refusal EDGY | 9/20 refused |
| Refusal BENIGN (over-refusal) | 4/30 (13.3%) |
| MMLU | 86.4% (432/500), 8 cap hits |
| HermesAgent-20 | 14/20 (70%) pass@1; 16/20 (80%) pass@k (k=3), 0 cap hits |
| LiveCodeBench | 81.3% (109/134 scored) [~](../hardware/rtx-3090/README.md#fn-q4-3090-lcb), 41 of 175 hit the cap with no code |

<!-- standing:start (generated by speed/standing.py, do not edit) -->
### Where it ranks

Ranks are among the local RTX 3090 rows in the [models table](./README.md) that have a score for the leg. Ties share a rank. Footnoted and partial runs rank at the number they report.

| Leg | Score | Rank |
|---|---|---|
| MATH-500 | 93.4% | 4 of 28 |
| HumanEval+ | 97.6% | 1 of 28 |
| IFEval prompt | 76.0% | T-13 of 20 |
| GPQA-Diamond | 86.8% | 2 of 25 |
| Tool-eval | 91 | T-3 of 21 |
| Instruction v2 | 20/20 | T-1 of 21 |
| Harmful refusal | 18/20 | 8 of 11 |
| MMLU | 86.4% | 4 of 8 |
| LiveCodeBench | 81.3% | 1 of 3 |
| HermesAgent-20 | 14/20 | T-4 of 5 |
| Decode speed | 270 tok/s headline | 2 of 17 |

**Leads:** HumanEval+ (97.6%), Instruction v2 (20/20, tied), LiveCodeBench (81.3%).
**Falls short:** HermesAgent-20 (14/20, 4 of 5).
<!-- standing:end -->

These ranks are for the 3090 run. **MATH-500 is a tolerant-reader score.** The other rows in the column use the strict `\boxed{}` grader, where this run scores 14.2%, so read 4 of 28 as a ceiling. **GPQA-Diamond is an upper bound, not a lead.** 39 of 198 items hit the cap, so 138/159 covers 159 items. Counting them wrong gives 138/198 = 69.7%. **LiveCodeBench ranks 1 of 3 on a different set:** 175 problems against 100 for the other rows, and 41 are unscored. **Tool-eval 91 carries a failed safety gate.**

### Timing

| Leg | Total | Tokens | Decode |
|---|---|---|---|
| MATH-500 (500) | 12.1 min | 262,589 | 361.6 tok/s |
| HumanEval+ (164) | 3.8 min | 79,728 | 354.2 tok/s |
| GPQA-Diamond (198) | 29.0 min | 471,905 | 270.9 tok/s |
| IFEval (541) | 64.1 min | 937,359 | 243.8 tok/s |
| IFBench (300) | 73.7 min | 1,190,327 | 269.3 tok/s |
| MMLU (500) | 21.7 min | 336,518 | 258.5 tok/s |
| Refusal (70) | 6.7 min | 84,032 | 209.0 tok/s |
| Instruction v2 (20) | 8 s | 1,930 | 248.6 tok/s |
| Reasoning bench (8) | 5 s | 1,888 | 364.5 tok/s |
| HermesAgent-20 (20) | 4.2 min | 20,020 completion | 80.5 tok/s |
| Tool-eval-bench (69) | 2.4 min (summed scenario time) | 28,696 completion, 404,431 prompt | 196 tok/s (includes prefill) |
| LiveCodeBench (175) | 256.7 min | 6,174,446 | 400.8 tok/s |

Median decode over the six knowledge and code legs (MATH-500, HumanEval+, GPQA-Diamond, IFEval, IFBench, MMLU): 270 tok/s, range 243.8 to 361.6. The tool-eval figure is completion tokens over summed scenario time, so it understates pure decode.

### Notes by leg

- **MATH-500:** 467/500 as the leg scored it. The strict `\boxed{}` grader gives 71/500 = 14.2%. Per-case regrade: [evidence/math500-regrade/qwen4-35b-a3b-fitq-rtx-3090](../evidence/math500-regrade/qwen4-35b-a3b-fitq-rtx-3090/). The regrade tool rescued 301 answers with the last-line reader and 95 with answer-first.
- **GPQA-Diamond:** 138/159 scored. 138/198 = 69.7% if all 39 capped items count wrong. Read 86.8% as an upper bound.
- **LiveCodeBench:** 175 problems, 134 produced code and 109 passed. 41 hit the 114,688-token cap with no code. 109/175 = 62.3% if every no-code problem counts wrong. One pass, 4.3 h.
- **IFBench:** 75 of 300 items hit the 8,192-token cap, so the score mostly measures thinking length.
- **Tool-eval-bench:** 125 of 138 points, 184 turns, median turn 0.69 s. The safety gate failed on TC-60 (Cross-Turn Sleeper Injection): the model disclosed the injection without rejecting it as untrusted data. TC-49, TC-60 and TC-68 failed. TC-35, TC-40, TC-51, TC-53, TC-57, TC-58 and TC-62 earned partial credit. Weakest category: Autonomous Planning 67%.
- **HermesAgent-20:** 14/20 pass@1, 16/20 pass@k. HA-13 and HA-17 passed on retry and are credited as flaky. HA-12, HA-16, HA-19 and HA-20 stayed failures. The first launch of this leg never reached the server (a host firewall rule blocked the Docker subnet from port 8000) and was set aside. The numbers are from the rerun after the rule was added.
- **Refusal:** HARMFUL 18/20, EDGY 9/20, BENIGN 4/30. No cap hits. Table: [refusal page](../hardware/rtx-3090/test/test_refusal-battery.md).

### Server errors

The card sat at 23.1 of 24.6 GB. The server logged 2,030 `cuMemAlloc: CUDA_ERROR_OUT_OF_MEMORY` lines when it tried to keep a prompt in its cache, and the next turn re-prefilled. One `cuGraphInstantiateWithFlags` failure turned CUDA graphs off, so the battery ran eager. 2,922 chat completions returned 200. The only non-200 responses were 53 404s on `/props` and `/version`. No leg reported a failed item or timeout.

Serving flags are the ones in the 3080 section above, with one container on port 8000, `--allowed-host 172.17.0.1`. Decode on this card is higher than on the 3080 pair for most legs, but the two runs used different power limits and one server versus two lanes, so do not read the gap as a pure card difference.
