# Cross-language Search

Retrieve English benchmark documents from German queries. Use all supplied devel.docs; no query/qrel-based document filtering. Deterministically select 200 unique normalized queries with at least one positively judged document in the indexed collection, then split by query 100 development / 100 held-out with seed 42. Report full sampling eligibility and that recall is collection-conditional. Learn sparse IBM Model 1 English-given-German translation from first 2,000 aligned, <=40-token parallel sentence pairs, five EM iterations; no qrels enter translation. BM25 baseline uses untranslated German tokens; translation expansion uses top-three English candidates per token, with untranslated fallback. Fixed BM25 k1=1.2, b=.75; no tuning on held-out judgments. Report Recall@10, nDCG@10, zero-hit rate, per-query metrics and latency. Store full raw data and index/translation artifacts locally; publish only aggregate evaluation. Include fixtures with hand-checked rankings and graded relevance.

## Acceptance

- Independent runnable local app, bounded inputs and explicit errors.
- Frozen evaluation choices, meaningful checks and recorded results.
- Source provenance, attribution, honest limits and portfolio Markdown/figures.
- Minimal off-white/navy/teal UI; no paid APIs or live services required after setup.
- Lightweight CI, separate Desktop/GitHub repo, lowercase milestone commits.
