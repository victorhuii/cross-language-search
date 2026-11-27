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
