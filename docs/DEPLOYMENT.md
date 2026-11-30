# Deployment

[Open the working browser search](https://cross-language-search.pages.dev). New queries execute lexical or translation-expanded BM25 over the complete frozen 20,163-document collection in a worker. This is no longer a recorded-only report.

Cloudflare Pages: repository root; build `python3 scripts/build_demo.py`; output `site`. No backend, database, API keys, runtime Python or training is required.

```sh
npm ci --ignore-scripts
npm test
python3 scripts/build_demo.py
python3 scripts/check_demo.py
npx wrangler pages deploy --force site --project-name cross-language-search --branch main
```

Direct uploads require republishing after changes. GitHub CI tests and packages the app without Cloudflare credentials. The compatibility flag selects Pages rather than automatic Workers migration.

`browser/model.json` contains document lengths, fixed top-three alignment candidates and segment identities. The worker fetches segments on demand and verifies their SHA-256 before use. Its memory cache is bounded to 64 segments. Query text is processed in the browser; source-index requests vary with the required segments. Historical excerpts link their source articles and carry the data-license notice. See [attribution](../ATTRIBUTION.md). Raw parallel text, qrels, full source archives and executable pickle stay local.

To deliberately refresh from the trusted frozen artifact, use `scripts/export_browser.py --checkpoint PATH`. Normal builds do not load it, train an alignment model or touch the held-out query protocol. All exported data files are below the Pages per-asset size limit.

Twenty-four independent query/method cases match Python top-ten IDs and scores within 0.000000000001. Worker/form tests exercise actual segment loading, new queries and errors. Interactive elapsed time includes network loading; it is not a new evaluation benchmark. Actual browser/device visual QA remains separate from DOM/worker/numerical checks.
