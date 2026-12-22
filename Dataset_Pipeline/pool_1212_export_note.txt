benchmark_1212_v1: the 1,212 one-source-per-problem programs (Stage 3 of the benchmark construction)
with official Project CodeNet problem statements, all in English.
Sources: dataset/intermediate_manifests/stage03_primary_sources.jsonl (programs, masks) and
statements/codenet_statements_1212_en.jsonl (CodeNet problem_descriptions/<pid>.html -> text, untruncated, with title;
Japanese statements translated to English by Claude ({'codenet_original_en': 1133, 'translated': 76, 'codenet_original_en_minor_ja_kept': 3}); see statements/translation_report.json).
Per task: original.py, masked.py (one [MASK] block), ground_truth.py (the masked lines), statement.txt, metadata.json.
No tests are included. Task ids are sorted by CodeNet problem_id.
