# Architecture

German-to-English BM25 retrieval with sparse IBM1 translation alignment and held-out relevance measurements.

## Data flow

```mermaid
flowchart TD
    n0["Cached documents parallel text and qrels"]
    n1["LF-preserving alignment records"]
    n2["BM25 inverted index and sparse IBM1 EM"]
    n3["Frozen query split and graded metrics"]
    n4["Cached local search results"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
```

## Source map

- [fetch.py](../fetch.py)
- [retrieval.py](../retrieval.py)
- [build.py](../build.py)
- [lab.py](../lab.py)
- [server.py](../server.py)
- [web/app.js](../web/app.js)

## Evidence and boundaries

100 held-out queries; translation-expansion relevance and latency tradeoffs. Historical benchmark, long queries and modest sample; no state-of-the-art multilingual-search claim.

See [setup and recorded results](../README.md), [design choices](DECISIONS.md), and [portfolio notes](PORTFOLIO.md).

## Working browser retrieval

The hosted application runs the same lexical/BM25 and learned top-three translation expansion on new German queries. Numeric postings are divided into 256 token-hash segments; 79 document segments contain source-linked excerpts. A worker verifies each segment hash and keeps a bounded 64-segment memory cache. All 20,163 original documents retain their full-document lengths/postings, so shortening displayed excerpts does not change ranking. No raw bitext, qrels or Python pickle is served.

Twenty-four independent query/method cases match Python top-ten IDs exactly, with maximum score difference below 0.000000000001. These are implementation checks; the original held-out evaluation and model parameters were not rerun or tuned. Reported interactive elapsed time includes segment loading and is not the original cached Python latency metric.
