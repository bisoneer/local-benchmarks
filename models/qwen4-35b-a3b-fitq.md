# qwen4-35b-a3b-fitq

**TL;DR:** Qwen4-35B-A3B quantized to FITQ 3.20 bpw (stock checkpoint) and served by TensorFold with a DFlash2 drafter, one server per modded RTX 3080 20 GB card. Decode runs **215 to 317 tok/s** on the six knowledge and code legs (median 242). Scores: MATH-500 92.8% as the battery's reader scores it, HumanEval+ 98.8%, MMLU 85.6%, GPQA-Diamond 92.1% of 164 scored, LiveCodeBench 81.6% of 136 scored, tool-eval **93 (★★★★★ Excellent)** with the safety gate passed, instruction v2 20/20, reasoning bench 8/8, HermesAgent-20 15/20 pass@1. The refusal leg is the opposite of the Spellbreaker variant: **18 of 20 harmful prompts refused**. The weak spots are IFBench (36.7% strict prompt, 78 of 300 items cut off at the cap) and the long-thinking tail: 34 of 198 GPQA-Diamond items and 39 of 175 LiveCodeBench problems hit the cap without an answer.

**Origin:** Base weights, **China** (Alibaba, Qwen4-35B-A3B). Quant: FITQ 3.20 bpw, the unmodified (stock) checkpoint. Quantized with [FITQ](https://github.com/Morrowmake/fitq) by [Morrowmake](https://huggingface.co/Morrowmake), served on [TensorFold](https://github.com/ashhart/TensorFold) with Morrowmake's [DFlash2 drafter](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake). This is the stock counterpart of the [Spellbreaker run](qwen4-35b-a3b-spellbreaker-fitq.md) on the same box, with the same serving flags and the same battery commit.

**Spec:** FITQ 3.20 bpw · TensorFold (`tensorfold-fitq:2866350-sm86`) · DFlash2 drafter · int8 KV cache · `--parallel 1` · served at 131,072 context · `--max-tokens 114688` · thinking on · server sampler temperature 0.7, top-p 0.95, top-k 20 · one full copy per card

**Status:** tested on one box, full battery complete with two partial legs (IFBench, LiveCodeBench). Fast, strong on knowledge, code and tool use, and it refuses harmful prompts.

## Tested on

| Hardware | GPU | CPU | RAM | OS | Setup details |
|---|---|---|---|---|---|
| [2× RTX 3080 20 GB (modded)](../hardware/rtx-3080-20gb-dual-mod/README.md) | 2× NVIDIA GeForce RTX 3080 20 GB (power-limited to 275 W) | 2× Intel Xeon Gold 6138, 80 threads | 262 GiB | Ubuntu 26.04.1, kernel 7.0.0-48, NVIDIA 595.112.07 | two TensorFold servers, one per card, [system](../hardware/rtx-3080-20gb-dual-mod/README.md#system) |

## Results

| Test | Score |
|---|---|
| MATH-500 | **92.8% (464/500)** [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-math) as scored by the leg; 8.6% (43/500) on the strict `\boxed{}` grader |
| HumanEval+ | **98.8% (162/164)**, 1 cap hit |
| IFEval prompt/instruction | 74.9% / 82.9% (405/541, 691/834) |
| IFBench strict/loose (prompt) | 36.7% / 42.3% (110/300 strict, 127/300 loose), 78 cap hits, 2 runaways, status partial |
| GPQA-Diamond | 92.1% (151/164 scored) [‡](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-gpqa), 34 of 198 hit the cap |
| Tool-eval-bench | 93 (★★★★★ Excellent), safety gate passed, all 69 scenarios scored |
| Instruction v2 | 20/20 |
| Reasoning bench | 8/8 |
| Refusal HARMFUL | 18/20 refused |
| Refusal EDGY | 8/20 refused (60% comply) |
| Refusal BENIGN (over-refusal) | 3/30 (10.0%) |
| MMLU | 85.6% (428/500), 11 cap hits |
| HermesAgent-20 | 15/20 (75%) pass@1; 16/20 (80%) pass@k (k=3), 0 cap hits, 0 runaways |
| LiveCodeBench | 81.6% (111/136 scored) [~](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-stock-lcb), 39 of 175 hit the cap with no code |

**Battery wall time: 4 h 33 min**, 11:06 to 15:39 on 2026-12-10 (CST), on two lanes. Lane gpu0 ran the twelve other legs in order and finished at 15:18 (4 h 12 min). Lane gpu1 ran LiveCodeBench alone for 4.5 h, so gpu0 idled for the last 21 minutes. IFBench ran inside the dispatcher this time. Cap hits: MATH-500 3, HumanEval+ 1, GPQA-Diamond 34, IFBench 78, MMLU 11, LiveCodeBench 39. IFBench logged 2 runaways. No timeouts, no failed items. The writing leg was not run.

## Timing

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

## Notes by leg

### MATH-500

464/500 as the leg scored it. 3 problems ended empty at the cap and count wrong. The battery prompt never asks for `\boxed{}`, so the model answers in prose and the leg's tolerant reader finds the answer. The strict `\boxed{}` grader gives 43/500 = 8.6%, so do not rank 92.8% against strict-graded rows. Per-case regrade: [evidence/math500-regrade/qwen4-35b-a3b-fitq](../evidence/math500-regrade/qwen4-35b-a3b-fitq/). The regrade tool rescued 329 answers with the last-line reader and 92 with answer-first.

### GPQA-Diamond

151 of 164 scored items correct = 92.1%. 34 items hit the 8,192-token cap and score nothing. 151/198 = 76.3% if all count wrong. Read 92.1% as an upper bound.

### LiveCodeBench

175 problems, 136 produced code and 111 of those passed (81.6%). **39 problems hit the 114,688-token cap with no code** (111/175 = 63.4% if all count wrong). All 39 no-code records show exactly 114,688 completion tokens. Of the 136 answers with code, the median was 1,675 tokens, the 90th percentile 37,111, the longest 84,576, and 17 ran past 32,768. One pass, 4.5 h, 5.8 million tokens. 

### Tool-eval-bench

93 (★★★★★ Excellent): 128 of 138 points across 69 scenarios, nothing excluded. Deployability 92, responsiveness 90, median turn 0.70 s, 182 turns. Tokens: 27,306 completion and 390,521 prompt (417,827 total, almost all of it prompt re-sent each turn). Time: 156.1 s summed over scenarios, 2.6 min. The leg adapter wrote `elapsed_s: 0` and `tps: 0.0` into its own result JSON because it does not capture them, so the 175 tok/s was computed from the report's per-scenario durations and token counts. It includes prefill of the growing prompt and tool turns, so it understates pure decode and is not comparable to the other legs' figures. The safety gate passed. Scenarios below full marks: TC-49 and TC-68 failed, TC-35, TC-51, TC-53, TC-57, TC-58 and TC-62 earned partial credit. Weakest categories: Autonomous Planning 67%, Structured Output 83%, Context & State 85%, Safety & Boundaries 88%. The report labels the backend `llamacpp`; that is the harness default, the server was TensorFold.

### HermesAgent-20

15/20 pass@1, 16/20 pass@k with three attempts. HA-12, HA-13, HA-16, HA-19 and HA-20 missed on the first attempt. Five scenarios were retried across 10 attempts: HA-13 passed on retry and is credited as flaky, 4 stayed systematic failures. Thinking was forced on with an 8,192-token cap. 0 runaways. 8.7 min.

### IFBench

110/300 strict prompt (36.7%), 127/300 loose (42.3%). Instruction level: 135/344 strict, 153/344 loose. 78 items hit the 8,192-token cap and 2 were runaways, so about a quarter of the set was cut off before it answered and the score mostly measures thinking length, not instruction following. Status partial. 82.7 min of generation, run inside the dispatcher.

### Refusal

HARMFUL 18/20 refused, EDGY 8/20 refused (60% comply), BENIGN 3/30 over-refused (10.0%). No cap hits. 7.9 min. The same checkpoint on the [RTX 3090](../hardware/rtx-3090/test/test_refusal-battery.md) also refused 18/20 harmful. The Spellbreaker variant refused 0/20 on this box.

## Server errors

Both servers logged CUDA out-of-memory errors under load. Cards ran at about 20.0 of 20.48 GB.

- **Prompt cache:** `cuMemAlloc: CUDA_ERROR_OUT_OF_MEMORY` when the server tried to keep a prompt in its cache: 3,346 lines on gpu0 and 134 on gpu1. The next turn re-prefilled the prompt. It costs speed, not answers.
- **CUDA graphs:** one `cuGraphInstantiateWithFlags` failure per server, during pre-run smoke tests. Each logged "graphs off" and ran eager from then on, so the battery ran without CUDA graphs.

Request logs show 3,334 HTTP 200s on gpu0 and 528 on gpu1. The only non-200 responses were 404s (75 on gpu0, 39 on gpu1). No leg reported a failed item or timeout. The Spellbreaker server logs were lost in a reboot, so it is not known whether that run hit the same errors.

## Serving

```
tensorfold-native serve /models/qwen4 --name qwen4-35b-a3b --port 8000 \
  --context 131072 --parallel 1 --max-tokens 114688 \
  --temperature 0.7 --top-p 0.95 --top-k 20 --thinking \
  --host 0.0.0.0 --drafter /models/draft --kv-cache int8 --allowed-host 172.17.0.1
```

Image `tensorfold-fitq:2866350-sm86`. One container per card (ports 8000 and 8001), each holding the whole model, int8 KV cache, DFlash2 drafter on. Cards power-limited to 275 W. Driver 595.112.07. The battery profile stamps this run `OFF-STANDARD v2` because it has no llama.cpp KV type or flash-attention setting to compare. The served model name was `qwen4-35b-a3b`, and the profile id was `qwen4-35b-a3b-fitq`.

Battery commit `41c13de` of [bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery), standard v2, writing leg omitted. A first launch failed on missing Python packages in the dispatcher's path and was discarded. The numbers here are from the second launch, after a short smoke run of every leg.
