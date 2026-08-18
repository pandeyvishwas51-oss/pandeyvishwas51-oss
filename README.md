# Vishwas Pandey

AI engineer. I build tools for LLM systems, web data, and the messy parts in
between, then I ship them as open source so other people can use them.

Most of my work sits in three areas: retrieval and agents that hold up outside a
demo, scraping and anti-bot research, and detecting or handling AI-generated
text. If a problem needs a small, sharp tool that actually runs, that is the
kind of thing I like to build.

### What I am working on now
- Making retrieval-augmented generation trustworthy when the data keeps
  changing, not just when the vectors line up.
- Anti-bot and fingerprinting research: understanding how detection works so
  scrapers and defenders both get smarter.
- A local-first take on AI-text detection and watermarking.

### Selected projects
- **[freshness-aware-rag](https://github.com/pandeyvishwas51-oss/freshness-aware-rag)**
  Re-rank vector search by time decay and source authority, not cosine
  similarity alone. For RAG that has to stay current.
- **[unsynth](https://github.com/pandeyvishwas51-oss/unsynth)**
  Local-first toolkit for detecting AI-generated text and studying statistical
  watermarks. No API keys, runs offline.
- **[sentinelscrape](https://github.com/pandeyvishwas51-oss/sentinelscrape)**
  Adaptive anti-bot fingerprint engine: probe, detect drift with ML, test
  patches, push to scrapers. Cloudflare and DataDome research.
- **[crawlsync](https://github.com/pandeyvishwas51-oss/crawlsync)** /
  **[scrapeguard](https://github.com/pandeyvishwas51-oss/scrapeguard)** /
  **[schemaweaver](https://github.com/pandeyvishwas51-oss/schemaweaver)**
  A small toolkit around web crawling: semantic diffs between crawl datasets,
  scraper health monitoring, and schema inference from unstructured extractions.
- **[vahi](https://github.com/pandeyvishwas51-oss/vahi)**
  Invoice OCR and fuzzy lookup for finance teams. PDF to Excel with custom
  schemas, plus bank-statement reconciliation.

### Stack
Python and TypeScript day to day. LLM app plumbing (RAG, agents, evals),
FastAPI and Next.js, Postgres, vector stores, Playwright for the scraping side,
Docker for shipping.

### Reach me
Open an issue on any repo, or find me through the links on my profile. I read
everything.
