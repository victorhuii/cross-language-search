# Cross-language Search

Repository: https://github.com/victorhuii/cross-language-search

## Website description

A local German-to-English search lab comparing lexical BM25 with translation expansion learned from a small parallel corpus.

![Measured results](assets/evaluation.png)

[SVG image](assets/evaluation.svg)

## Implementation contribution

Independent implementation inspired by Sajal Sharma’s portfolio. Unicode tokenization, inverted indexing, positive-IDF BM25, sparse IBM Model 1 EM alignment, weighted query translation and graded retrieval metrics. Lexical German tokens are the baseline; the cross-language method expands each token using its top three learned English candidates. Fixed BM25 k1=1.2/b=.75 and five alignment iterations. No qrels train translation or the index; test-query IDs are held out from development. Embedded carriage returns are preserved within LF-delimited source records so parallel lines remain aligned.

## Measured evidence

Indexed 20,163 supplied English documents. Learned alignment from 2,000 sentence pairs. Sampled 200 eligible unique normalized queries, split into 100 development and 100 held-out queries with seed 42.

- lexical: held-out Recall@10 0.2786, nDCG@10 0.2744, zero-hit rate 53.0%, median query latency 0.92 ms.
- translation: held-out Recall@10 0.3094, nDCG@10 0.2845, zero-hit rate 49.0%, median query latency 16.37 ms.

## Resume wording

Built Cross-language Search, a reproducible local project demonstrating a local german-to-english search lab comparing lexical bm25 with translation expansion learned from a small parallel corpus. Use the numerical results above only with their dataset/evaluation limits; do not imply professional or live deployment outcomes.

## Limits and attribution

Evaluation is conditional on this supplied collection and queries with a judged positive in it. Unjudged documents receive zero gain; incomplete relevance judgments and many positives per query limit Recall@10 interpretation. Long benchmark queries differ from live short searches. The small news-domain alignment corpus and Wikipedia-derived retrieval corpus have domain mismatch. Latency excludes loading the cached index and is a local single-pass measurement. Data lineage/licensing metadata is incomplete, so raw corpus, derived index and translation tables stay local; aggregate results alone are published. No modern multilingual search superiority is claimed.

Independent implementation inspired by [the upstream CLIR notebook](https://github.com/sajal2692/data-science-portfolio/blob/main/Cross%20Language%20Information%20Retrieval.ipynb), MIT, Sajal Sharma. Data is fetched from its public data/clir directory; the notebook describes Wikipedia-derived documents and parallel-text sources. The fetched parallel files contain mixed internal carriage returns; only LF terminates aligned records. Exact URL/byte hashes are in evaluation.json. Original text rights remain with their authors; an upstream code license is not asserted to license every dataset.
