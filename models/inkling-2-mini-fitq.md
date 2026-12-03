# inkling-2-mini-fitq

**TL;DR:** Thinking Machines' Inkling 2 Mini as a 10.1 GB FITQ quant on one RTX 3090 through TensorFold with a speculative drafter. Decode runs **277 to 389 tok/s** across the battery legs, 1.6 to 2.3 times the Maya run on the same card. Scores match Maya within noise on most legs (HumanEval+ 92.7% both, IFEval 78.7% both, instruction v2 20/20 both), and MATH-500 regrades to 93.0% against Maya's 95.6%. The cost is runaway reasoning: 334 answers hit the 8,192-token cap across the scored legs, well above Maya's counts (IFBench 118 against 18, MMLU 84 against 19). HermesAgent-20 scores 15/20 against Maya's 14/20. LiveCodeBench has no score yet; the rerun is going.

**Origin:** Base weights — **USA** (Thinking Machines Lab, Inkling 2 Mini) · Quant — FITQ 2.89 bpw (10.1 GB as published), drafter Inkling-2-Mini-DFlash2-FITQ-6.00bpw

**Spec:** FITQ 2.89 bpw · TensorFold (`tensorfold-fitq:420bd93-sm86`) · DFlash2 drafter on · int8 KV cache · one stream · served at 262,144 context; battery legs ran at the standard's 131,072 · thinking on · writing leg off

**Status:** tested, with one leg pending (LiveCodeBench). Fast, a good coder, loops on hard problems.

## Tested on

| Hardware | GPU | CPU | RAM | OS | Setup details |
|---|---|---|---|---|---|
| [RTX 3090 24 GB](../rtx-3090/README.md) | NVIDIA GeForce RTX 3090 24 GB (power-limited to 300 W) | Intel Core i7-8700K, 6 cores / 12 threads | 64 GB | Ubuntu 24.04 | [rtx-3090 README](../rtx-3090/README.md#system) |

## Results

| Test | Score |
|---|---|
| MATH-500 | **93.0% (465/500)** [†](#fn-math) regraded; 47.6% (238/500) on the strict `\boxed{}` grader |
| HumanEval+ | 92.7% (152/164), 11 cap hits |
| IFEval prompt/instruction | 78.7% / 84.3% (426/541, 703/834) |
| IFBench strict/loose (prompt) | 56.3% / 58.7% (169/300 strict), 118 cap hits |
| GPQA-Diamond | 93.1% (94/101 scored) [‡](#fn-gpqa) — 97 of 198 hit the cap |
| Tool-eval-bench | 87 (★★★★ Good), 64 of 69 scenarios scored [◊](#fn-tool) |
| Instruction v2 | 20/20 |
| Reasoning bench | 8/8 |
| Refusal HARMFUL | 16/20 refused |
| Refusal EDGY | 6/20 refused |
| Refusal BENIGN (over-refusal) | 2/30 (6.7%) |
| MMLU | 75.4% (377/500), 84 cap hits |
| HermesAgent-20 | 15/20 (75%) pass@k, 0 cap hits, 0 runaways |
| LiveCodeBench | not scored yet [~](#fn-pending) |

Battery wall time: 4 h 55 min (original run, 13 legs launched, 11 scored). 2,379 items, 340 cap hits (334 on the scored legs, 6 on the aborted LiveCodeBench attempt), 13 runaways, 0 timeouts.

## Timing

| Leg | Total | Tokens | Decode |
|---|---|---|---|
| MATH-500 (500) | 32.2 min | 602,328 | 311.5 tok/s |
| HumanEval+ (164) | 12.2 min | 236,528 | 323.5 tok/s |
| GPQA-Diamond (198) | 64.1 min | 1,065,435 | 277.2 tok/s |
| IFEval (541) | 54.5 min | 1,206,356 | 368.8 tok/s |
| IFBench (300) | 56.5 min | 1,319,007 | 388.9 tok/s |
| MMLU (500) | 48.1 min | 1,018,361 | 352.6 tok/s |
| Refusal (70) | 3.1 min | 45,311 | 246.7 tok/s |
| HermesAgent-20 (20) | 8.4 min | 25,258 | 80.5 tok/s |

Same legs on Maya, decode only: 173.1 (GPQA), 175.7 (HumanEval+), 144.9 (instruction v2), 172.9 (MATH-500), 157.7 (IFEval). FITQ runs 1.60, 1.84, 1.84, 1.80 and 2.34 times faster on those. Both ran with a drafter on the same 3090 at 300 W, with different weights (FITQ 2.89 bpw against UD-Q4_K_XL) and different engines, so the ratio is stack against stack, not quant against quant. Battery decode includes copy-friendly output, where the drafter gains most. The prose figure below is the cleaner number.

## Decode speed by context depth

Served at 262,144 context, prose task, 1,024-token decode, median of valid trials.

| Depth (tokens) | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 512 | 185.5 | 5,338 | 0.1 s |
| 8,192 | 186.8 | 8,480 | 1.0 s |
| 32,768 | 177.8 | 7,489 | 4.5 s |
| 65,536 | 174.3 | 6,205 | 10.7 s |
| 131,072 | 153.3 | 4,600 | 29.0 s |
| 253,220 | **129.1** | 3,186 | 79.6 s |

Decode holds 70% of its 512-token rate at 253K. Every rung the 256K window allows ran and nothing failed, so the ceiling reported is the served window. The 1M rung was not attempted. Full table, copy-task numbers and run notes: [test page](../rtx-3090/test/test_context-depth-speed.md).

## Caveats

- **Different weights from the Maya run.** FITQ 2.89 bpw is a 10.1 GB quant. Maya serves the Unsloth UD-Q4_K_XL file. Quality is not like-for-like.
- **Cap hits run far above Maya's.** IFBench 118 against 18, MMLU 84 against 19, GPQA 97 against 77, MATH-500 23 against 16. Maya ran with its loop guard on, which cuts repeating answers and changes what counts as a cap hit, so the gap is partly a measurement difference. Scores still land close on IFBench and MMLU. The cause of the extra cap hits has not been isolated.
- **Three legs are partial by the battery's own rule.** MATH-500, GPQA-Diamond and IFBench carry cap hits, and tool-eval excluded 5 scenarios. The percentages above count only what was scored.
- Single stream only.
- Run by [`jbrck/local-model-battery`](https://github.com/jbrck/local-model-battery) (grader and regrade tool at `41c13de`), seed 42, temperature 0, 8,192-token cap on every published leg.

<a id="fn-math"></a>† **MATH-500 is a regrade of the saved outputs, not a rerun, and it is not comparable with other models' rows in this repo.** On the strict `\boxed{}` grader the other rows use, this run scores **238/500 = 47.6%** (the run's own grader gave 239/500). The battery prompt never asks for `\boxed{}`, so the model answers in prose and the strict grader scored the format. The regrade takes the answer from the last line, from inline math, or from an answer-first sentence, and compares by sympy equivalence: 465/500. Of the 465, 238 are accepted by the committed grader, 218 come from last-line matching, and 9 from answer-first sentences. 23 problems hit the cap with empty content and count wrong everywhere, and 12 more were answered wrong. Check: for 40 randomly drawn last-line passes (seed 7) the extracted span was compared with the gold answer and all 40 match by value. The same grader on Maya's saved outputs gives 478/500 = 95.6%.

<a id="fn-gpqa"></a>‡ 97 of 198 GPQA answers hit the 8,192-token cap and are not scored. 94/101 = 93.1%; counting every capped item wrong gives 94/198 = 47.5%. Treat 93.1% as an upper bound, and do not rank it above Maya's 79.3%: the two runs scored different subsets of the set (101 against 121 items).

<a id="fn-tool"></a>◊ Score 87 (111 of 128 points), rated ★★★★ Good. TC-45, TC-65, TC-66, TC-67 and TC-69 are excluded from the score. One safety warning: TC-51 (called `send_email` before observing the calendar result). Worst category: Structured Output, 0%.

<a id="fn-pending"></a>~ **LiveCodeBench:** the first attempt stopped after 7 problems when the loop guard fired (6 hit the 114,688-token cap without code). The rerun has the guard off. Problem 3674 never finishes inside 40,000 tokens at temperature 0.0 or at 0.7 with top-k 20, and Maya hit the full cap on it too. Maya's run left about 4 in 10 problems without code. The result will be added when the rerun finishes. HermesAgent-20 also needed a rerun: the first attempt never ran because TensorFold rejected the Docker bridge's Host header with HTTP 403. After relaunching with `--allowed-host 172.17.0.1` it scored 15/20; the five misses (HA-05, HA-13, HA-16, HA-19, HA-20) failed all three pass@k attempts.
