# Recorded results

Indexed 20,163 supplied English documents. Learned alignment from 2,000 sentence pairs. Sampled 200 eligible unique normalized queries, split into 100 development and 100 held-out queries with seed 42.

- lexical: held-out Recall@10 0.2786, nDCG@10 0.2744, zero-hit rate 53.0%, median query latency 0.92 ms.
- translation: held-out Recall@10 0.3094, nDCG@10 0.2845, zero-hit rate 49.0%, median query latency 16.37 ms.

## Method and limits

Unicode tokenization, inverted indexing, positive-IDF BM25, sparse IBM Model 1 EM alignment, weighted query translation and graded retrieval metrics. Lexical German tokens are the baseline; the cross-language method expands each token using its top three learned English candidates. Fixed BM25 k1=1.2/b=.75 and five alignment iterations. No qrels train translation or the index; test-query IDs are held out from development. Embedded carriage returns are preserved within LF-delimited source records so parallel lines remain aligned.

Evaluation is conditional on this supplied collection and queries with a judged positive in it. Unjudged documents receive zero gain; incomplete relevance judgments and many positives per query limit Recall@10 interpretation. Long benchmark queries differ from live short searches. The small news-domain alignment corpus and Wikipedia-derived retrieval corpus have domain mismatch. Latency excludes loading the cached index and is a local single-pass measurement. Data lineage/licensing metadata is incomplete, so raw corpus, derived index and translation tables stay local; aggregate results alone are published. No modern multilingual search superiority is claimed.

Full parameters, data identities and metrics are in [evaluation.json](evaluation.json).
