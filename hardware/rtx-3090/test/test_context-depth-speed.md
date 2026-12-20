# Context-depth speed

**TL;DR:** **Fastest at short depth:** Qwen4-35B-A3B Spellbreaker, 199.0 tok/s at 512 tokens. **Fastest at depth:** Qwen4-35B-A3B FITQ, 147.2 tok/s at 507K tokens (79% of its 512-token rate). Inkling 2 Mini on Project Maya decodes 74.6 tok/s at 237K and takes a 1,015,652-token prompt with a 1M window, where decode falls to 6.5 tok/s.

## What the leg does

The leg climbs a ladder of eight prompt depths (512 up to 1,048,576 tokens) and stops at the first rung the server refuses, clips, times out on, or crashes at. It then bisects between the last good rung and the failed one to within 4,096 tokens. The result carries a `ceiling` block: deepest depth that worked, first depth that failed, and why.

Before the climb it reads the served window from the server's `/props` and holds back any rung that does not fit. That saves the hours a certain-to-fail prefill would burn. `--ignore-window` skips the check. The window is a launch setting, not the hardware limit. To find the hardware limit, relaunch the server with a larger window and rerun.

Two tasks run at each depth, two trials each:

- **prose:** the prompt is filler text the model is told to ignore, followed by a request for a long essay on the printing press. Output length does not depend on the filler, so this measures real decode speed at that depth.
- **copy:** the model is asked to reproduce the final 400 words of the filler word for word. The answer is already in the prompt, so this shows how much a speculative drafter gains on copied text. The numbers are noisy and are not a decode rate.

Filler is real text from the corpus. Past one corpus pass, later passes reshuffle the words inside each piece so a drafter cannot win on repetition. Prefill is timed apart from decode (time to first token). Seed 42, temperature 0, thinking off, 1,024-token decode window.

## Results: Inkling 2 Mini (UD-Q4_K_XL, Project Maya)

Served at 245,760 context (240K), drafter on. Hardware: [RTX 3090 24 GB](../README.md#system), power-limited to 300 W.

| Depth (tokens) (Prompt tokens) | Decode tok/s (Decode vs 512) | Prefill tok/s | Time to first token |
|---|---|---|---|
| 512 (531) | 123.6 (100%) | 1,048 | 0.5 s |
| 8,192 (8,195) | 119.5 (97%) | 2,091 | 3.9 s |
| 32,768 (33,139) | 110.3 (89%) | 2,026 | 16.4 s |
| 65,536 (66,410) | 101.8 (82%) | 1,881 | 35.3 s |
| 131,072 (133,401) | 89.4 (72%) | 1,637 | 81.5 s |
| 237,326 (237,154) | **74.6** (**60%**) | 1,362 | 174.2 s |

Prose task, median of valid trials. Decode loses 40% over the window. Prefill peaks near 8K and falls 35% by 237K.

**Ceiling:** `served_window`. Every rung the 240K window allows ran, and nothing failed. The 262,144, 524,288 and 1,048,576 rungs were held back as past the window. The hardware limit is not measured.

**Run:** 24 trials, 22 minutes, 19 valid. Five trials were marked invalid: four copy trials where the model stopped after 15 to 94 tokens, and one prose prompt that landed 14.6% over its depth at the 512 rung. No timeouts, no cap hits.

## Copy task, 240K window

| Depth | Valid trials | Decode tok/s | Copy ratio |
|---|---|---|---|
| 512 | 1 of 2 | 189.0 | 0.5 |
| 8,192 | 1 of 2 | 246.7 | 1.0 |
| 32,768 | 2 of 2 | 226.7 | 1.0 |
| 65,536 | 2 of 2 | 166.2 | 0.2 |
| 131,072 | 1 of 2 | 135.5 | 0.3 |
| 237,326 | 1 of 2 | 114.2 | 0.1 |

The drafter reaches 247 tok/s when the model copies cleanly, and the copy ratio swings between 0.0 and 1.0 with no pattern in depth. Use the prose column for any decode comparison.

## Results: 1M window (the ceiling run)

The 240K run stopped at its own window, so Maya was relaunched with `--max-context 1048576` and the leg rerun. Same model, same drafter, same 3090. Nothing failed: every rung the window allows ran, from 512 to 1,016,057 tokens. The 1,048,576 rung was held back because the wrapper would push it past the window.

| Depth (tokens) (Prompt tokens) | Decode tok/s (Decode vs 512) | Prefill tok/s | Time to first token |
|---|---|---|---|
| 512 (531) | 89.5 (100%) | 226 | 2.3 s |
| 8,192 (8,195) | 87.6 (98%) | 705 | 11.7 s |
| 32,768 (33,139) | 83.2 (93%) | 743 | 44.6 s |
| 65,536 (66,410) | 77.9 (87%) | 732 | 90.7 s |
| 131,072 (133,401) | 57.8 (65%) | 692 | 192.9 s |
| 262,144 (262,192) | 28.2 (32%) | 626 | 418.8 s |
| 524,288 (523,547) | 15.6 (17%) | 535 | 979.2 s |
| 1,016,057 (1,015,652) | **6.5** (**7%**) | 412 | 2,462 s (41 min) |

Prose task, median of valid trials. The 512 prefill figure is not a rate: the prompt is too short to time.

**Ceiling:** `served_window`, 1,015,652 prompt tokens. The hardware limit is still not measured, because the window is the cap Maya was launched with. The model took everything the window allowed.

**Run:** 32 trials, 4 hours 51 minutes, 26 valid. Six trials were marked invalid: five copy trials where the model stopped after 15 to 94 tokens, and one prose prompt that landed 14.6% over its depth at the 512 rung. No timeouts, no cap hits.

### What the big window costs

The same model decodes slower everywhere on the 1M window than on the 240K one.

| Depth | 240K window | 1M window | Loss |
|---|---|---|---|
| 512 | 123.6 tok/s | 89.5 tok/s | 28% |
| 8,192 | 119.5 | 87.6 | 27% |
| 32,768 | 110.3 | 83.2 | 25% |
| 65,536 | 101.8 | 77.9 | 23% |
| 131,072 | 89.4 | 57.8 | 35% |

Prefill drops from about 2,000 to about 700 tok/s over the same range. Decode also steps down harder past 66K on the 1M window (78 to 58 tok/s between 66K and 133K), where the 240K window glides.

GPU memory in use was 23.2 GB on the 1M window, about the same as the 240K window, so a 1M-token cache cannot sit wholly in VRAM. My read is that part of it spills to system RAM, which would explain both the flat loss and the steep fall past 131K. I did not confirm that. At the end of the run the host showed 5 of 5 GB swap used and 1 GB of free RAM. That is an observation, not a cause.

Use the 240K numbers for how the model serves day to day. Use the 1M numbers to see how far the 3090 stretches and what it costs.

### Copy task, 1M window

| Depth | Valid trials | Decode tok/s | Copy ratio |
|---|---|---|---|
| 512 | 1 of 2 | 88.9 | 1.0 |
| 8,192 | 1 of 2 | 87.2 | 1.0 |
| 32,768 | 2 of 2 | 83.2 | 1.0 |
| 65,536 | 2 of 2 | 77.8 | 0.1 |
| 131,072 | 1 of 2 | 63.6 | 0.1 |
| 262,144 | 1 of 2 | 21.7 | 0.9 |
| 524,288 | 1 of 2 | 15.7 | 0.8 |
| 1,016,057 | 2 of 2 | 6.2 | 0.9 |

Copy decode matches prose at every depth. The 240K window's drafter gain on copied text (up to 247 tok/s) is gone here.

## Caveats

- One model. Both ceilings are launch settings (240K and 1M). The hardware limit is past 1M and unmeasured.
- Two trials per cell. The prose spread between the two trials is under 6%, but two is a small sample.
- The 10% depth tolerance marks some shallow trials invalid. The leg resizes a prompt once when it lands off its depth. A second resize would recover most of them.
- Maya single stream only.

Source: `local-model-battery` at `de5596c`. 240K run tag `live-240k`, 1M run tag `live-1m`.

## Results: Inkling 2 Mini (FITQ 2.89 bpw, TensorFold)

Served at 262,144 context (256K) with the DFlash2 drafter, int8 KV cache, one stream. Same card as the Maya runs: [RTX 3090 24 GB](../README.md#system), power-limited to 300 W.

| Depth (tokens) (Prompt tokens) | Decode tok/s (Decode vs 512) | Prefill tok/s | Time to first token |
|---|---|---|---|
| 512 (529) | 185.5 (100%) | 5,338 | 0.1 s |
| 8,192 (8,195) | 186.8 (101%) | 8,480 | 1.0 s |
| 32,768 (33,139) | 177.8 (96%) | 7,489 | 4.5 s |
| 65,536 (66,411) | 174.3 (94%) | 6,205 | 10.7 s |
| 131,072 (133,401) | 153.3 (83%) | 4,600 | 29.0 s |
| 253,220 (253,580) | **129.1** (**70%**) | 3,186 | 79.6 s |

Prose task, median of valid trials. Decode loses 30% over the window, against 40% for Maya at 240K, and runs 1.5 to 1.7 times faster at every depth (185.5 against 123.6 at 512, 129.1 against 74.6 at the deepest rung). Prefill peaks near 8K and falls 62% by 253K.

At 32,768 the first prose trial had a prefix-cache hit (1.0 s to first token), so the table shows the cold second trial for prefill and first-token time. Decode there is the median of both (164.1 and 191.6).

**Ceiling:** `served_window`. Every rung the 256K window allows ran, the deepest at 254,260 prompt tokens, and nothing failed. The 262,144, 524,288 and 1,048,576 rungs were held back as past the window. The hardware limit is not measured.

**Run:** 24 trials, 23 valid. The one invalid trial is a prose trial at the 512 rung (590 prompt tokens), which the harness flagged invalid and dropped from the medians.

Copy task, same window: the drafter pushes decode to 485.6 tok/s at 512 and 228.8 at 253K, and the model reproduced the filler 47% as well at the deepest rung as at the shallowest (prose answers: 70%). All 12 copy trials were valid. Use the prose column for any decode comparison.

## Results: Qwen4-35B-A3B (FITQ 3.20 bpw, TensorFold)

Run on one RTX 3090 24 GB at a 300 W limit. TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`) serving `Qwen4-35B-A3B-FITQ-3.20bpw` with the standalone DFlash2 drafter, int8 KV, one stream, **524,288 context**. Weights take 13.9 GiB on the GPU and a 20.5 GB per-layer embedding table sits in host RAM. The prompt cache was set to 0.25 GiB. Thinking off, temperature 0, 1,024-token decode, **four trials per depth** (the other runs on this page used two).

**This run is not like-for-like with the two sections above.** It wraps `ctxspeed_bench.py` and changes two things, because the stock leg gave invalid trials on this model: the model refused the filler's writing-suite and IFBench text (content about crime and jailbreaks) and stopped under the 128-token floor, and it copied the wrong fragment on the copy task. The wrapper drops those two files from the filler (MMLU, GPQA, MATH-500 and HumanEval+ remain) and marks the copy target with PASSAGE START and END lines. The prose prompt is a different essay request. Depth is still what the server counted. Wrapper: [bisoneer/context-speed](https://github.com/bisoneer/context-speed/blob/main/scripts/ctxspeed_robust.py).

| Depth (tokens) (Prompt tokens) | Decode tok/s (Decode vs 512) | Prefill tok/s | Time to first token |
|---|---|---|---|
| 512 (506) | 186.6 (100%) | 1,760 | 0.3 s |
| 8,192 (8,114) | 169.4 (91%) | 2,678 | 3.1 s |
| 32,768 (33,355) | 171.2 (92%) | 2,648 | 12.6 s |
| 65,536 (67,993) | 171.5 (92%) | 2,592 | 26.1 s |
| 131,072 (134,232) | 163.1 (87%) | 2,435 | 55.2 s |
| 262,144 (268,930) | 158.6 (85%) | 2,263 | 118.8 s |
| 507,418 (516,986) | **147.2** (**79%**) | 2,000 | 258.5 s |

Prose task, median of four valid trials per depth. Decode loses 21% over a 517K prompt. Prefill falls 25% from its 8K rate (2,678) to 2,000 at the top, so the deepest cold prompt took 4.3 minutes to first token.

**Ceiling:** `served_window`. The server took every rung the 524,288 window allows. The deepest prompt was 518,289 tokens, and nothing failed. The 524,288 and 1,048,576 rungs were not sent because they sit at or past the window. The hardware limit is not measured.

**Run:** 56 trials, 56 valid, status pass, 64.7 min. Copy task, same window: decode 645 tok/s at 512, 593 at 32K and 483 at 507K (75% retention), copy ratio 1.0 at every depth. Use the prose column for any decode comparison.

Raw result: [bisoneer/context-speed](https://github.com/bisoneer/context-speed/blob/main/data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-512k.json). No battery was run on this config. The scored Qwen4 results are the llama.cpp build on the 3080s: [Qwen4-35B-A3B (UD-Q4_K_XL)](../../../models/qwen4-35b-a3b-ud-q4kxl.md).

## Results: Qwen4-35B-A3B Spellbreaker (FITQ 3.20 bpw, TensorFold)

Same setup as the stock Qwen4 run above: one RTX 3090 24 GB at a 300 W limit, TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`), standalone DFlash2 drafter (the stock Qwen4 drafter), int8 KV, one stream, **524,288 context**, 0.25 GiB prompt cache. Thinking off, temperature 0, 1,024-token decode, four trials per depth. Weights: [bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw](https://huggingface.co/bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw). It uses the same wrapper as the stock run, with the same two changes, so it is like-for-like with that section and not with the Inkling sections.

| Depth (tokens) (Prompt tokens) | Decode tok/s (Decode vs 512) | Prefill tok/s | Time to first token |
|---|---|---|---|
| 512 (487) | 199.0 (100%) | 1,756 | 0.3 s |
| 8,192 (7,904) | 169.7 (85%) | 2,370 | 3.2 s |
| 32,768 (33,656) | 164.0 (82%) | 2,607 | 12.9 s |
| 65,536 (68,427) | 165.9 (83%) | 2,561 | 26.8 s |
| 131,072 (135,538) | 161.6 (81%) | 2,446 | 55.5 s |
| 262,144 (267,965) | 155.6 (78%) | 2,261 | 118.7 s |
| 507,418 (517,562) | **144.2** (**72%**) | 2,005 | 258.6 s |

Prose task. The 512 point is a single valid trial (the other landed 13.3% over its target length), so the retention column is measured against it. It reads high (199 tok/s against 187 for stock at 512), which makes retention look lower than stock's. Compare tok/s, not percentages. Against the stock build on this card, prose decode is 0.9% to 4.2% lower from 32K up and level at 8K (169.7 against 169.4 tok/s). At 507K it is 144.2 against 147.2 tok/s (-2.0%). Time to first token matches stock at every depth.

Copy task, same window: decode 711 tok/s at 512, 585 at 32K and 461 at 507K. Use the prose column for any decode comparison.

Raw result: [bisoneer/context-speed](https://github.com/bisoneer/context-speed/blob/main/data/raw/qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-512k.json). The scored results for this model are the battery run on the 3080s: [Qwen4-35B-A3B Spellbreaker (FITQ)](../../../models/qwen4-35b-a3b-spellbreaker-fitq.md).

## Results: Muse-Glimmer 1.5 30B (INT4 Q4_K, DFlash2)

Run on one RTX 3090 24 GB at a 300 W limit. llama.cpp `8b8662c`, Q4_K (15.69 GB) with the 1.88 GB DFlash2 drafter (`--spec-type draft-dflash2 --spec-draft-n-max 15`), **1,048,576 context**, q4_0 KV, flash attention on, one slot, prompt cache off. 23,055 MiB of VRAM in use during the climb. Thinking off was requested; the chat template always reasons, so all 32 trials ended at the 1,024-token cap and the decode window is reasoning text. Two trials per depth, stock `ctxspeed` leg (battery commit `be66885`).

| Depth (tokens) (Prompt tokens) | Decode tok/s (Decode vs 512) | Prefill tok/s | Time to first token |
|---|---|---|---|
| 512 (515) | 200.2 (100%) | 999 | 0.5 s |
| 8,192 (7,697) | 113.8 (57%) copy-assisted | 1,375 | 5.7 s |
| 32,768 (32,140) | 83.0 (42%) | 1,346 | 25.1 s |
| 65,536 (60,628) | 70.5 (35%) | 1,266 | 47.9 s |
| 131,072 (120,269) | 77.4 (39%) copy-assisted | 1,112 | 108.6 s |
| 262,144 (240,668) | 49.8 (25%) | 890 | 270.2 s |
| 524,288 (483,296) | 34.8 (17%) | 630 | 768.8 s |
| 1,015,928 (938,429) | **24.1** (**12%**) | 408 | 2,298.0 s |

Prose task, median of valid trials. Prefill and time to first token are the slowest valid trial at each depth. Decode falls 88% over the window. Prefill peaks near 8K (1,375) and falls 70% by 938K. The two 512-token prose trials read 133.1 and 267.3 tok/s, so the 200.2 baseline is a midpoint of two far-apart readings: compare tok/s, not percentages. Copy-assisted rungs are prose rungs where both trials reproduced the reference text (copy ratio above 0.5), which hands the drafter text to lift from context, so those two rates read high.

**Ceiling:** `served_window`. The server took every rung its window allows, the deepest at 938,429 prompt tokens, and nothing failed. The hardware limit is not measured.

**Run:** 32 trials, 31 valid. The invalid trial is the second 512-token copy trial, 21.3% over its target depth.

Copy task, same window (longest prompt last):

| Depth | Valid trials | Decode tok/s | Copy ratio |
|---|---|---|---|
| 512 | 1 of 2 | 294.3 | 0.8 |
| 8,192 | 2 of 2 | 105.8 | 1.0 |
| 32,768 | 2 of 2 | 126.8 | 0.8 |
| 65,536 | 2 of 2 | 93.7 | 0.9 |
| 131,072 | 2 of 2 | 153.1 | 0.7 |
| 262,144 | 2 of 2 | 80.5 | 0.5 |
| 524,288 | 2 of 2 | 54.3 | 0.3 |
| 1,015,928 | 2 of 2 | 85.7 | 0.0 |

The copy task reads 85.7 tok/s at 938K against 24.1 for prose, with a copy ratio near 0, so the model was not copying. Use the prose column for any decode comparison. No run without the drafter exists for this model, so the drafter's gain is not measured.

Raw result: [bisoneer/context-speed](https://github.com/bisoneer/context-speed/blob/main/data/raw/muse-glimmer-1.5-30b-q4k-dflash2-1m-q4kv.json). The battery results for this model are on its [model page](../../../models/muse-glimmer-1.5-30b.md).
