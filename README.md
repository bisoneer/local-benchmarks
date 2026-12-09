# Local Benchmarks

Results from running standardized LLM benchmarks on local hardware — MATH-500, HumanEval+, MMLU, LiveCodeBench, GPQA-Diamond, IFEval, tool-eval-bench, HermesAgent-20, refusal, instruction following, and speculative decode comparisons.

Methodology: [bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery). See [Methodology](#methodology) below for the runner and the caveats.

Each system tested gets its own directory under [hardware/](hardware/):

- [rtx-3090](hardware/rtx-3090/README.md) — RTX 3090, i7-8700K, 64 GB, Ubuntu 24.04
- [rtx-3080-20gb-dual-mod](hardware/rtx-3080-20gb-dual-mod/README.md) — 2× modded RTX 3080 20 GB, 2× Xeon Gold 6138, 262 GiB, Ubuntu 24.04

Devices are added as they're tested.

Or start from the models: [models/](./models/README.md) lists every model tested with the hardware it ran on.

Or start from a question:
- [smarts/](./smarts/README.md) rank-orders models by category — coding, math, knowledge, science, instruction, tool use, agentic.
- [speed/](./speed/README.md) rank-orders models by decode and prefill tok/s for each hardware.

## Methodology

The battery itself lives in [bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery). Its runner is `scripts/run_battery.py`. The automation layer, the caveats, and the outside harnesses used alongside the battery are covered in [hardware/rtx-3090/methodology.md](hardware/rtx-3090/methodology.md). The dual RTX 3080 box has its own page: [hardware/rtx-3080-20gb-dual-mod/methodology.md](hardware/rtx-3080-20gb-dual-mod/methodology.md).

## License

Prose and benchmark data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — share and adapt, including commercially, with attribution. © 2026 Justin Brock.

If you cite this work:

> Justin Brock, *Local Benchmarks*, 2026. https://github.com/bisoneer/local-benchmarks