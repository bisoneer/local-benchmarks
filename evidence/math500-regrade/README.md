# MATH-500 regrade evidence

Per-case regrades behind the tolerant-reader MATH-500 rows: Inkling 2 Mini (FITQ 93.0%, Maya 95.6%) Muse-Glimmer 1.5 30B (INT4 Q4_K, 96.8% as scored, 40.6% strict) Qwen4-35B-A3B (UD-Q4_K_XL, 94.0% as scored, 12.4% strict) Qwen4-35B-A3B Spellbreaker (FITQ 3.20 bpw, 92.6% as scored, 12.6% strict) and Qwen4-35B-A3B (FITQ 3.20 bpw stock, 92.8% as scored, 8.6% strict). Made with `scripts/tools/regrade_math500.py` in `bisoneer/local-model-battery`.

Each folder holds `math500-regrade-summary.json` (counts) and `math500-regrade-cases.csv` (one row per problem).

CSV columns: `gold` is the dataset answer. `span` is the text the grader read as the model's answer. `as_written` is the score the run recorded. `strict` takes the answer from `\boxed{}` or inline math only. `current` is strict, then the tolerant readers (last line, answer-first, units stripped). `rescued_by` names the reader that passed it.
