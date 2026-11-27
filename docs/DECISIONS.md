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
