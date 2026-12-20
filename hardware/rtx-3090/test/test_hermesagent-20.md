# HermesAgent-20 (Agentic Harness Behavior)

**TL;DR:** **Highest:** Arete-27B and Muse-Glimmer 1.5 30B, 17/20 (85%) pass@k, in 28.2 and 17.9 min. **Fastest at a high score:** Qwen4-35B-A3B FITQ (stock), 16/20 (80%) pass@k in 4.2 min at 80.5 tok/s. Inkling 2 Mini FITQ scored 15/20 in 8.4 min. No model had a runaway loop.

**What it evaluates:** Twenty scenarios (HA-01 … HA-20) covering memory read/write, skill creation and patching, cron scheduling, approval handling, delegation, artifact export, and context recovery. The sandbox boots a pinned Hermes Agent runtime, gives it a task, and captures what it actually wrote to disk. Scoring reads the runtime artifacts deterministically — no judge model, no LLM grading. A scenario either produced the right artifact or it didn't.

**Agentic capability, not prose.** The leg is deliberately adjacent to tool-eval-bench and does not replace it. Tool-eval-bench answers "can the model emit the right tool call." This answers "does the model drive a runtime to a correct end state, and how many tokens does it burn getting there." The second question is the one that decides whether a model is usable as an agent brain on a 24 GB card.

**Reading scores:** `score` is pass rate over the 20 scenarios. Runaway count must be read alongside it — a model that scores well by never terminating is not a good agent. Token spend is the third number; two models at the same score are not the same model if one spent 4× the tokens.

**Reading the result JSON:** Read the score from `packs[0].pass_at_k.score`. Read thinking state from `packs[0].thinking_enabled`. **Never read the top-level `thinking_enabled` field** — it echoes the absent CLI override and reads `false` even when thinking is on. Token totals live at `tokens.{prompt,completion,total}`; the top-level `extra_body` is `null` even when reasoning is enabled, so do not use it to infer sampling.

## Results

**Tess-4.5-27B (Q6_K)**

- Origin: China
- Score: 1.0 on 2 of 20
- Scenarios: 2
- Runaway: 0
- Tokens: 3,676 / 26,168
- Wall: 20.9 s / 114.8 s
- Notes: partial — HA-01 and HA-02 only, integration smoke

**Nanbeige4.3-33B (Q4_K_S)**

- Origin: China
- Score: 15/20 (75%) pass@k
- Scenarios: 20
- Runaway: 0
- Tokens: 554,338
- Wall: 56.8 min
- Notes: strict-totals grading 12/20; thinking disabled

**Arete-27B (Q4_K_M)**

- Origin: China (US pub.)
- Score: **17/20 (85%) pass@k**
- Scenarios: 20
- Runaway: 0
- Tokens: 441,682
- Wall: 28.2 min
- Notes: **best recorded** — beats Nanbeige; 47.5% fewer tokens

**Inkling 2 Mini (UD-Q4_K_XL, Project Maya)**

- Origin: USA
- Score: 14/20 (70%)
- Scenarios: 20
- Runaway: 0
- Tokens: 26,735
- Wall: 7.4 min
- Notes: 

**Inkling 2 Mini (FITQ 2.89 bpw, TensorFold)**

- Origin: USA
- Score: 15/20 (75%) pass@k
- Scenarios: 20
- Runaway: 0
- Tokens: 25,258
- Wall: 8.4 min
- Notes: thinking on, 80.5 tok/s; misses HA-05, HA-13, HA-16, HA-19, HA-20 failed all 3 attempts; first attempt never ran (HTTP 403 from the Docker bridge), rerun after `--allowed-host 172.17.0.1`

**Muse-Glimmer 1.5 30B (INT4 Q4_K, DFlash2)**

- Origin: USA
- Score: 17/20 (85%) pass@k, 15/20 pass@1
- Scenarios: 20
- Runaway: 0
- Tokens: 28,695
- Wall: 17.9 min
- Notes: thinking on, 38.2 tok/s over summed scenario time; HA-08 passed on attempt 2 and HA-11 on attempt 3; HA-13, HA-16, HA-20 failed all 3 attempts. [model page](../../../models/muse-glimmer-1.5-30b.md)

**Qwen4-35B-A3B (FITQ 3.20 bpw, TensorFold, stock)**

- Origin: China
- Score: 14/20 (70%) pass@1; 16/20 (80%) pass@k
- Scenarios: 20
- Runaway: 0
- Tokens: 20,020
- Wall: 4.2 min
- Notes: thinking on, 80.5 tok/s; HA-13 and HA-17 passed on retry (credited flaky); HA-12, HA-16, HA-19, HA-20 failed all 3 attempts; first launch never reached the server (host firewall blocked the Docker subnet), rerun after the rule was added

Blank means not run. The backfill plan lives in `hermes/docs/benchmarks/hermesagent-20-backfill-plan.md`.

**Scoring detail:** per-scenario artifact score plus a harvest/artifact tier. `failure_mode` names the reason on a miss. Percentages and token totals are stored per scenario, so a per-scenario burn rate is recoverable from the JSON.

## Running it

Prerequisites on Badger-001, already satisfied:

```bash
# benchlocal-cli with the sandbox extra
$VENV/bin/benchlocal-cli --version
# sandbox image, Hermes agent baked at commit 44cdf55
docker images benchlocal-sandbox-hermes:latest
```

Run against any OpenAI-compatible endpoint:

```bash
curl -X POST http://127.0.0.1:8188/free -d '{"unload_models":true,"free_memory":true}'

$VENV/bin/benchlocal-cli run \
  --pack hermesagent-20 --enable-sandboxed-packs \
  --endpoint http://127.0.0.1:11434/v1 --model <model-id> \
  --timeout-per-case 600 --incremental \
  --output json --save-json <out>/<model>-hermesagent20.json
```

`--enable-sandboxed-packs` is mandatory. Without it the pack is a stub and the scenarios dispatch to nothing — the run looks clean and scores nothing.

`--incremental` writes `<save-json>.partial.jsonl` as each scenario completes. A clean finish folds the partial into the final JSON and deletes the sidecar; a crash leaves it resumable:

```bash
benchlocal-cli run --resume <save-json>.partial.jsonl ...
```

Wall-clock budget: budget on failure, not on success. `--timeout-per-case 600` bounds each scenario at 10 minutes. Worst case for the full pack is ~3.3 h if every scenario times out; observed full scenarios are far faster.

**Wall clock and tok/s are mandatory for this leg** — the whole point is finding models that return useful agent behavior without burning a token bonfire.

## Pitfalls

- **Top-level `thinking_enabled` lies.** It is a CLI-override echo. Resolved thinking state comes from the pack defaults (`default_thinking: on` for this pack) and shows up at `packs[].thinking_enabled` and `sampling_params.chat_template_kwargs.enable_thinking`. Verified `true` on a live run.
- **Sampling is greedy here, the model card is not.** The harness resolves `temperature: 0, top_p: 1, max_tokens: 16384`. Tess's published card specifies `temperature: 1.0, top_p: 0.95, top_k: 20`. A score produced under card sampling is **not** comparable to a battery row.
- **The verifier is a real agent runtime, so an unpinned agent is a confound.** BenchLocal's own release notes admit an earlier unpinned-agent harness artifact. The image here bakes the agent at commit `44cdf55`; re-baking on a different commit changes the harness, not just the model.
- **Do not run this leg against a single-slot server that is already serving.** Queueing behind another client reads as a runaway model. Check for in-flight work before starting.
- **`/health` is not a readiness gate.** It returns `ok` on a wedged slot.

**Source:** [stevibe/HermesAgent-20](https://github.com/stevibe/HermesAgent-20) via [benchlocal-cli](https://github.com/stevibe/benchlocal-cli) — commit `4a9c017`, sandbox image `benchlocal-sandbox-hermes:latest`.