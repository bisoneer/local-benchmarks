# MATH-500 regrade evidence

Per-case regrades behind the Inkling 2 Mini MATH-500 rows (FITQ 93.0%, Maya 95.6%). Made with `scripts/tools/regrade_math500.py` in `jbrck/local-model-battery`.

Each folder holds `math500-regrade-summary.json` (counts) and `math500-regrade-cases.csv` (one row per problem).

CSV columns: `gold` is the dataset answer. `span` is the text the grader read as the model's answer. `as_written` is the score the run recorded. `strict` takes the answer from `\boxed{}` or inline math only. `current` is strict, then the tolerant readers (last line, answer-first, units stripped). `rescued_by` names the reader that passed it.
