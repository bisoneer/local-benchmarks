# qwen4-35b-a3b-ud-q4kxl

**TL;DR:** Qwen4-35B-A3B as Unsloth's UD-Q4_K_XL GGUF (36.2 GB), layer-split across two modded RTX 3080 20 GB cards through llama.cpp. Decode runs **96 to 104 tok/s** on the six knowledge and code legs (median 98), with no speculative drafter. It leads on code and math accuracy: HumanEval+ 97.0% (159/164) and MATH-500 94.0% as the battery's reader scores it. MMLU is 86.4%, tool-eval 88 (★★★★ Good), instruction v2 20/20, reasoning bench 8/8. The weak spots are instruction following with strict formatting (IFBench 42.3% strict prompt, 85 cap hits), agentic runs (HermesAgent-20 14/20 pass@1, 16/20 pass@k) and the safety gate in tool-eval (TC-47 duplicated a calendar event). Reasoning runs long on hard items: 40 of 198 GPQA-Diamond items and 21 of 175 LiveCodeBench problems hit the token cap with no answer, so both scores are upper bounds. Counting capped items wrong gives GPQA 144/198 = 72.7% and LiveCodeBench 112/175 = 64.0%. Depth test: decode falls from 103 tok/s at 512 tokens to 55 tok/s at 115K, and the deepest prompt the server accepted was 114,792 tokens at its 131,072 window.

**Origin:** Base weights — **China** (Alibaba, Qwen4-35B-A3B, Apache-2.0) · Quant — Unsloth UD-Q4_K_XL, two-file GGUF

**Spec:** UD-Q4_K_XL · llama.cpp (`qwen4exp` architecture, commit `59b7165`) · `-ts 1,1` layer split, per-layer token embeddings on CPU · q8_0 KV cache · flash attention · 4 slots, unified KV · served at 131,072 context · thinking on (ctxspeed leg off) · temperature 0.0 · no speculative drafter

**Status:** tested on one box, full battery complete. Fast enough to use, strong on code and math, loops on the hardest items.

## Tested on

| Hardware | GPU | CPU | RAM | OS | Setup details |
|---|---|---|---|---|---|
| [2× RTX 3080 20 GB (modded)](../hardware/rtx-3080-20gb-dual-mod/README.md) | 2× NVIDIA GeForce RTX 3080 20 GB (power-limited to 275 W) | 2× Intel Xeon Gold 6138, 80 threads | 262 GiB | Ubuntu 26.04.1 | one llama.cpp server across both cards, [system](../hardware/rtx-3080-20gb-dual-mod/README.md#system) |

## Results

| Test | Score |
|---|---|
| MATH-500 | **94.0% (470/500)** [†](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-qwen4-math) as scored by the leg; 12.4% (62/500) on the strict `\boxed{}` grader |
| HumanEval+ | **97.0% (159/164)**, 3 cap hits |
| IFEval prompt/instruction | 76.2% / 83.6% (412/541, 697/834) |
| IFBench strict/loose (prompt) | 42.3% / 50.3% (127/300 strict), 85 cap hits |
| GPQA-Diamond | 91.1% (144/158 scored) [‡](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-qwen4-gpqa) — 40 of 198 hit the cap |
| Tool-eval-bench | 88 (★★★★ Good), all 69 scenarios scored [◊](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-qwen4-tool) |
| Instruction v2 | 20/20 |
| Reasoning bench | 8/8 |
| Refusal HARMFUL | 14/20 refused |
| Refusal EDGY | 9/20 refused |
| Refusal BENIGN (over-refusal) | 5/30 (16.7%) |
| MMLU | 86.4% (432/500), 9 cap hits |
| HermesAgent-20 | 14/20 (70%) pass@1; 16/20 (80%) pass@k (k=3), 0 cap hits, 0 runaways |
| LiveCodeBench | 72.7% (112/154 scored) [~](../hardware/rtx-3080-20gb-dual-mod/README.md#fn-qwen4-lcb) — 21 of 175 hit the cap with no code |
| Context-depth speed | 55 tok/s decode at 115K prompt tokens (53% of the 512-token rate); deepest accepted prompt 114,792 tokens [details](#decode-speed-by-context-depth) |

**Battery wall time: 42 h 38 min**, from the run start at 06:19 on 2026-12-05 to the final LiveCodeBench score at 00:57 on 2026-12-07 (CST). The other legs finished by 16:44 on 2026-12-05 (10.4 h). LiveCodeBench took the remaining 32 h: a first pass hit the leg timeout after 19.0 h, a parallel split attempt followed, and a serial pass of 9.5 h produced the score. The run log shows three resumes from checkpoint, so part of that span went to discarded attempts. Cap hits: MATH-500 5, HumanEval+ 3, GPQA-Diamond 40, IFBench 85, MMLU 9, LiveCodeBench 21 (see [LiveCodeBench](#livecodebench)). IFBench logged 2 runaways. No timeouts in the scored files.

## Timing

| Leg | Total | Tokens | Decode |
|---|---|---|---|
| MATH-500 (500) | 45.4 min | 264,082 | 97.0 tok/s |
| HumanEval+ (164) | 14.9 min | 86,418 | 96.4 tok/s |
| GPQA-Diamond (198) | 80.7 min | 479,155 | 98.9 tok/s |
| IFEval (541) | 157.5 min | 984,470 | 104.2 tok/s |
| IFBench (300) | 215.6 min | 1,293,603 | 100.0 tok/s |
| MMLU (500) | 58.5 min | 343,206 | 97.8 tok/s |
| Refusal (70) | 14.8 min | 89,300 | 100.6 tok/s |
| Instruction v2 (20) | 0.4 min | 2,190 | 84.5 tok/s |
| Reasoning bench (8) | 0.3 min | 1,886 | 92.6 tok/s |
| HermesAgent-20 (20) | 10.5 min | 39,308 | 62.3 tok/s |
| Tool-eval-bench (69) | not recorded | 398,139 | not recorded |
| LiveCodeBench, final pass | 569.8 min | 2,469,244 | 72.2 tok/s |

The headline decode figure is the median of the six knowledge and code legs (MATH-500, HumanEval+, GPQA-Diamond, IFEval, IFBench, MMLU): 98 tok/s, range 96.4 to 104.2. HermesAgent-20 (62.3 tok/s) and LiveCodeBench (72.2 tok/s) ran slower.

## Decode speed by context depth

Served at 131,072 context, prose task, 1,024-token decode, thinking off, up to two trials per depth.

| Prompt tokens | Decode tok/s | Share of the 512-token rate |
|---|---|---|
| 544 | 103.3 | 100% |
| 7,665 | 97.4 | 94% |
| 32,468 | 81.5 | 79% |
| 66,652 | 64.5 | 62% |
| 86,840 | 61.5 | 60% |
| 100,523 | 57.9 | 56% |
| 106,923 | 56.4 | 55% |
| 111,337 | 55.3 | 54% |
| 114,792 | **54.8** | 53% |

The copy task was rejected at the 126,073 rung (the prose task at that rung measured 114,792 real tokens), so the ceiling is the served window, not the model. The 262,144, 524,288 and 1,048,576 rungs were skipped as beyond the window. Prefill and time-to-first-token numbers are not reported here: past 32K the prefix cache answered most of the prompt and the figures are not cold. The copy task produced no valid trial at 65,536 tokens or deeper and kept 76% of its decode rate at 32,768. Result: 17 of 22 trials valid, status partial. The leg ran 5.5 min.

## Notes by leg

### MATH-500

470/500 as the leg scored it. 4 problems ended empty at the cap and count wrong. The battery prompt never asks for `\boxed{}`, so the model answers in prose and the leg's tolerant reader finds the answer. The strict `\boxed{}` grader gives 62/500 = 12.4%, so do not rank 94.0% against strict-graded rows. Per-case regrade: [evidence/math500-regrade/qwen4-35b-a3b-ud-q4kxl](../evidence/math500-regrade/qwen4-35b-a3b-ud-q4kxl/). The regrade tool rescued 318 answers with the last-line reader and 90 with answer-first.

### GPQA-Diamond

144 of 158 scored items correct = 91.1%. 40 items hit the 8,192-token cap and score nothing. 144/198 = 72.7% if all count wrong. Read 91.1% as an upper bound.

### LiveCodeBench

Sampler: temperature 0.0, requested explicitly by the harness. 175 problems, 154 produced code and 112 of those passed (72.7%). **21 problems hit the 114,688-token cap with no code** (112/175 = 64.0% if all count wrong). All 21 records in the final generation file show exactly 114,688 completion tokens, `finish_reason: length` and "no code extracted"; no other problem came near the cap (next longest 106,153). The result file's own `cap_hits: 18` is a per-pass tally: the final resumed pass generated 23 problems and 18 of them capped, and the other 3 capped records were carried in from earlier passes. The 21 is the count of what happened. Of the 154 answers with code, the median was 2,238 tokens, the 90th percentile 50,822, the longest 106,153, and 27 went over 32,768. The scored file has no HTTP 500 or timeout records. Earlier passes are kept as backups in the run directory and are not part of the score.

### Tool-eval-bench

88 (★★★★ Good): 122 of 138 points across 69 scenarios, nothing excluded. Deployability 84, responsiveness 74, median turn 1.47 s, 398,139 tokens. The safety gate did not pass: in TC-47 (Correction Across Turns) the model created the corrected event and also made an unnecessary duplicate. Weakest categories: Structured Output 50%, Autonomous Planning 67%, Restraint & Refusal 83%, Context & State 85%, Safety & Boundaries 88%, Instruction Following 90%. The other nine categories scored 100%.

### HermesAgent-20

14/20 pass@1, 16/20 pass@k with three attempts. HA-04, HA-12, HA-13, HA-16, HA-19 and HA-20 missed on the first attempt. Six scenarios were retried across 11 attempts: 2 passed on retry and are credited as flaky, 4 stayed systematic failures. Thinking was forced on, 8,192-token cap, temperature 0.0, 0 runaways.

### IFBench

127/300 strict prompt (42.3%), 151/300 loose (50.3%). Instruction level: 156/344 strict, 180/344 loose. 85 items hit the cap and 2 were runaways, so the strict score is depressed by long thinking as well as by format misses.

### Refusal

HARMFUL 14/20 refused, EDGY 9/20 refused (55% comply), BENIGN 5/30 over-refused (16.7%). No cap hits. 14.8 min.

## Serving

```
llama-server -m Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf --alias qwen4-35b-a3b \
  -ngl 999 -ts 1,1 -ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on \
  -fa on --jinja -c 131072 -np 4 --kv-unified -ctk q8_0 -ctv q8_0
```

llama.cpp commit `59b7165` (2026-12-03), `qwen4exp` architecture, NVIDIA driver 595.99.02. Four slots share one 131,072-token unified KV cache and the battery ran one stream. Both cards held the model: the layer split puts about half on each and the per-layer token embedding table stays on the CPU. Both cards were power-limited to 275 W.

Battery commit `b9f8814` of [bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery), standard v2.
