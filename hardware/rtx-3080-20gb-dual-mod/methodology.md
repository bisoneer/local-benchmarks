# Methodology — 2× RTX 3080 20 GB (modded)

**Last updated:** 2026-12-03

The battery on this box is the same one that runs on the [RTX 3090](../rtx-3090/README.md): [bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery). The harness definitions are in the [rtx-3090 methodology](../rtx-3090/methodology.md#what-each-harness-does). This page covers what changes on two modded 3080 cards: how models were served, how legs were scheduled, the settings that moved scores, and what these runs did not record.

## Hardware

| Component | Detail |
|---|---|
| GPU | 2× NVIDIA GeForce RTX 3080 20 GB (modded, no ECC) |
| CPU | 2× Intel Xeon Gold 6138, 80 threads total |
| RAM | 262 GiB |
| OS | Ubuntu 24.04.4 LTS on the [system table](README.md#system). The Inkling 2 Mini run notes record Ubuntu 26.04.1 LTS, kernel 7.0.0-44. See [open items](#open-items). |

**Power.** The Inkling 2 Mini run capped both cards at 275 W from 20:57 CST on 2026-12-02, 33 minutes into the run. MATH-500 ran almost entirely uncapped. LiveCodeBench ran almost entirely capped. The Qwen3.8-Flash-Next run records no power cap.

## Serving layouts

Two layouts ran on this box. Speed and score comparisons across them need this.

**Qwen3.8-Flash-Next (IQ3_XXS).** One Strata 0.1.57 server with DFlash2. The model spans both cards at about 19.4 GB each. 64K context, int8 KV. The context-depth run used a second launch of the same server at 131,072 context.

**Inkling 2 Mini (FITQ 2.89 bpw).** Two TensorFold servers (`tensorfold-fitq:420bd93-sm86`), one per card, on ports 8000 and 8001. Each holds a full copy of the model: 16.8 GB at load, 19.5 GB after the prompt cache filled. 262,144 context, int8 KV, one stream per server, DFlash2 drafter on.

## Scheduling

The Inkling run used a shared queue. GPU 0 took the leg list from the front (MATH-500 first). GPU 1 took it from the back (LiveCodeBench first). Each free card took the next leg. No split was planned in advance. The whole battery ran 5 h 43 min across 2,565 items.

Per-leg decode rates from this run are lane numbers under load, not clean single-card readings. The other card generated during every leg except the last 19 minutes of LiveCodeBench.

The Qwen run had one server, so it had no queue.

Scheduling here follows the queue above. The agent-driven pipeline on the [rtx-3090 page](../rtx-3090/methodology.md) is not documented for this box.

## Run settings

| Setting | Qwen3.8-Flash-Next | Inkling 2 Mini FITQ |
|---|---|---|
| Thinking | Off for the first battery. MATH-500, GPQA-Diamond and MMLU reran with thinking on (2026-11-09). | On for the whole battery. Writing leg off. |
| Context | 64K served | 262,144 served. Legs ran at 131,072. |
| Seed and temperature | Not recorded | Seed 42, temperature 0 |
| Token caps | MATH-500 2,048 and GPQA-D 1,024 on the first pass. Both 4,096 on the thinking-on reruns. MMLU 4,096 throughout. | 8,192 on scored legs. LiveCodeBench 114,688 with the loop guard off. |
| HermesAgent-20 thinking | Forced off (`--no-thinking`). The pack defaults to on. | Forced on, matching the pack default. |

## Answer readers and capped items

**MATH-500 reader.** The battery prompt never asks for `\boxed{}`, so the model answers in prose. On the Inkling run, the pinned battery's tolerant reader (`41c13de`) scored 464/500 = 92.8% live. The strict `\boxed{}` reader scores the same outputs at 235/500 = 47.0%. `regrade_math500.py` gives 463 under the current regrade.

The Qwen page does not record which reader it used. The Inkling footnotes say the other rows in this repo use the strict reader. Do not rank 92.8% against strict-graded rows.

**Capped items.** The battery marks a leg partial when items hit the token cap. These pages give the percentage over scored items and the figure with every capped item counted wrong.

| Leg | Scored | Headline | All capped counted wrong |
|---|---|---|---|
| GPQA-Diamond | 93/102 | 91.2% | 47.0% (93/198) |
| LiveCodeBench | 80/88 | 90.9% | 45.7% (80/175) |

LiveCodeBench ran 175 problems on the Inkling run. The Qwen run and the 3090 rows ran 100. Those scores are not comparable.

Tool-eval excluded 5 scenarios on the Inkling run (TC-45, TC-65, TC-66, TC-67, TC-69) and scored 64 of 69.

## Repeatability under speculative decoding

Speculative decoding makes temperature 0 nondeterministic on this box. Two tests on the 3080 pair:

- **Test 1.** Five MMLU prompts that flipped between cards were each sent twice to each card at temperature 0. On 5 of 10 card-and-prompt pairs, the same card gave two different outputs for the same request.
- **Test 2.** Five prompts, 4 repeats, 2 cards, 40 requests. Drafter on: 6 of 10 card-and-prompt pairs varied. Drafter on with `top_k=1` forced: 4 of 10 varied. Drafter off: 0 of 10 varied, and all 40 runs matched.

Drafter off ran the same 40 requests in 401 s. With the drafter on, they took 211 s.

The likely cause is that verifying drafted tokens runs different kernel shapes than one-token decoding, so near-tie logits resolve differently. That mechanism is a hypothesis. It was not tested.

**What this means for the numbers.** Every Inkling score on this box lands within four items of the 3090 run. Read gaps that size as drafter noise. A hardware effect is not ruled out, but it is unmeasured. The drafter-off test was not run on the 3090.

## Open items

1. **LiveCodeBench sampler.** The result JSON records temperature 0.0. The adapter sets no sampler. The server launched at temperature 0.7, top-p 0.95, top-k 20. The effective sampler was probably the server default. Not confirmed from request logs.
2. **Qwen run settings.** Seed, temperature, battery commit and MATH-500 reader are not recorded on its pages.
3. **OS version.** The Inkling run notes record Ubuntu 26.04.1 LTS, not 24.04.4. The Inkling test pages still list Ubuntu 24.04 in their hardware line.
4. **Power cap on the Qwen run.** Not recorded.
5. **Model load and swap timing on this box.** Not recorded.
6. **Dispatch.** The agent-driven pipeline on the rtx-3090 page is not documented for this box. The queue above is all the run notes record.
