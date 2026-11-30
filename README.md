# Cross-language Search

<!-- project-navigation:start -->
[Architecture](docs/ARCHITECTURE.md) · [Design choices](docs/DECISIONS.md) · [Portfolio](docs/PORTFOLIO.md) · [Demo and deployment](docs/DEPLOYMENT.md) · [Open app](https://cross-language-search.pages.dev)
<!-- project-navigation:end -->

A local German-to-English search lab comparing lexical BM25 with translation expansion learned from a small parallel corpus.

## Use online

[Search in your browser](https://cross-language-search.pages.dev). Enter a German query and compare lexical retrieval with translation expansion over all 20,163 documents. No Python installation or search backend is needed. Historical index segments load as required; this is not live web search.

## Run locally

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python server.py --port 8783
```

Open http://127.0.0.1:8783. Setup/training commands below are explicit; the server never trains or downloads on startup. Model artifacts are trusted local files only, never downloaded pickles.

## Fetch and build once

```sh
python fetch.py
python build.py
```

The corpus and trusted local index stay under ignored runtime/. Rebuilding the final evaluation requires a separate disclosed checkout; the ledger prevents accidental repeated tests. The app loads the index once and never calls a translation API.

## Learning concepts

Unicode tokenization, inverted indexing, positive-IDF BM25, sparse IBM Model 1 EM alignment, weighted query translation and graded retrieval metrics. Lexical German tokens are the baseline; the cross-language method expands each token using its top three learned English candidates. Fixed BM25 k1=1.2/b=.75 and five alignment iterations. No qrels train translation or the index; test-query IDs are held out from development. Embedded carriage returns are preserved within LF-delimited source records so parallel lines remain aligned.

## Recorded results

Indexed 20,163 supplied English documents. Learned alignment from 2,000 sentence pairs. Sampled 200 eligible unique normalized queries, split into 100 development and 100 held-out queries with seed 42.

- lexical: held-out Recall@10 0.2786, nDCG@10 0.2744, zero-hit rate 53.0%, median query latency 0.92 ms.
- translation: held-out Recall@10 0.3094, nDCG@10 0.2845, zero-hit rate 49.0%, median query latency 16.37 ms.

![Recorded evaluation figure](docs/assets/evaluation.png)

## Data and attribution

Independent implementation inspired by [the upstream CLIR notebook](https://github.com/sajal2692/data-science-portfolio/blob/main/Cross%20Language%20Information%20Retrieval.ipynb), MIT, Sajal Sharma. Data is fetched from its public data/clir directory; the notebook describes Wikipedia-derived documents and parallel-text sources. The fetched parallel files contain mixed internal carriage returns; only LF terminates aligned records. Exact URL/byte hashes are in evaluation.json. Original text rights remain with their authors; an upstream code license is not asserted to license every dataset.

Evaluation is conditional on this supplied collection and queries with a judged positive in it. Unjudged documents receive zero gain; incomplete relevance judgments and many positives per query limit Recall@10 interpretation. Long benchmark queries differ from live short searches. The small news-domain alignment corpus and Wikipedia-derived retrieval corpus have domain mismatch. Latency excludes loading the cached index and is a local single-pass measurement. Data lineage/licensing metadata is incomplete, so raw corpus, derived index and translation tables stay local; aggregate results alone are published. No modern multilingual search superiority is claimed.

See [full results](docs/RESULTS.md), [machine-readable evaluation](docs/evaluation.json), [portfolio copy](docs/PORTFOLIO.md), [scope](PROJECT_SCOPE.md), and [attribution](ATTRIBUTION.md).

## Checks

```sh
python -m unittest discover -s tests -v
node --check web/app.js
```

CI checks numerical/input behavior and real local HTTP routes. Raw data and local artifacts stay under ignored `runtime/`. The figure is generated from recorded evaluation, not a browser screenshot. Browser visual verification, when unavailable, is not claimed.

## Regenerate figures

```sh
python plot.py
```

Uses the recorded aggregate evaluation, without fetching data or retraining. Optional CNN example strips require the local training-produced fixture.
