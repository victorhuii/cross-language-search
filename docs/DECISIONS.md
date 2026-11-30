# Design choices

Cross-language Search — implementation rationale and tradeoffs.

| Choice | Why it fits this project | Cost or boundary |
| --- | --- | --- |
| Sparse classical retrieval and alignment | Make tokenization, weighting and translation behavior inspectable without paid APIs. | Small news-domain alignment can mismatch Wikipedia-derived documents. |
| LF-delimited corpus parsing | Preserve embedded carriage returns without shifting parallel sentence alignment. | Source-format assumptions still require validation. |
| Held-out query IDs and per-query metrics | Keep evaluation judgments out of index/translation training. | Collection-conditional recall and incomplete judgments limit generalization. |

## Evidence and scope

100 held-out queries; translation-expansion relevance and latency tradeoffs. Historical benchmark, long queries and modest sample; no state-of-the-art multilingual-search claim.

Ownership: **Independent educational study**. Attribution and source notices remain in the [README](../README.md).

See [architecture](ARCHITECTURE.md) and [portfolio notes](PORTFOLIO.md) for implementation details and existing evidence. This documentation update does not add a new benchmark or training run.

## Working browser retrieval

The hosted application runs the same lexical/BM25 and learned top-three translation expansion on new German queries. Numeric postings are divided into 256 token-hash segments; 79 document segments contain source-linked excerpts. A worker verifies each segment hash and keeps a bounded 64-segment memory cache. All 20,163 original documents retain their full-document lengths/postings, so shortening displayed excerpts does not change ranking. No raw bitext, qrels or Python pickle is served.

Twenty-four independent query/method cases match Python top-ten IDs exactly, with maximum score difference below 0.000000000001. These are implementation checks; the original held-out evaluation and model parameters were not rerun or tuned. Reported interactive elapsed time includes segment loading and is not the original cached Python latency metric.
