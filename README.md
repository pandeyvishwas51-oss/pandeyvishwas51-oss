<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=27&pause=900&color=38BDF8&center=true&vCenter=true&width=860&height=64&lines=Vishwas+Pandey;AI+engineer+%C2%B7+backend+systems+%26+data+at+scale;scrapers+%C2%B7+anti-bot+%C2%B7+agents+%C2%B7+RAG;built+to+run+in+production%2C+on+my+own+infra" alt="Vishwas Pandey" />

<p>
<a href="https://www.linkedin.com/in/vishwas-v-pandey-172253371/"><img src="https://img.shields.io/badge/LinkedIn-connect-38BDF8?style=for-the-badge&logo=linkedin&logoColor=38BDF8&labelColor=0B1120" alt="LinkedIn" /></a>
<a href="https://github.com/pandeyvishwas51-oss?tab=repositories"><img src="https://img.shields.io/badge/open__source-15%2B_repos-38BDF8?style=for-the-badge&labelColor=0B1120&logo=github&logoColor=38BDF8" alt="repos" /></a>
<a href="https://pypi.org/project/unsynth/"><img src="https://img.shields.io/badge/PyPI-shipped-38BDF8?style=for-the-badge&logo=pypi&logoColor=38BDF8&labelColor=0B1120" alt="pypi" /></a>
<img src="https://komarev.com/ghpvc/?username=pandeyvishwas51-oss&style=for-the-badge&color=38BDF8&labelColor=0B1120&label=profile+views" alt="views" />
</p>

</div>

---

I build backend systems and data infrastructure for AI. Large-scale scrapers and
anti-bot research, agent systems that do real work, and retrieval that holds up
in production. I run my own infrastructure on AWS with Docker and Kubernetes, and
I take projects from design to running under load, not just to a demo.

The through line across my work is hard problems on the data and systems side:
beating commercial bot defenses, keeping retrieval correct when the data moves,
orchestrating agents, and shipping services that stay up.

```text
  build ──►  scrape & extract at scale   Playwright, TLS/JA3, drift detection
             backend & data systems      FastAPI, WebSocket, Postgres, Redis, queues
             agents & retrieval           multi-agent loops, RAG that stays current
             own the infra                AWS, Docker, Kubernetes, Caddy, Linux
```

### Stack

<p>
<img src="https://img.shields.io/badge/Python-0B1120?style=for-the-badge&logo=python&logoColor=38BDF8" alt="Python" />
<img src="https://img.shields.io/badge/TypeScript-0B1120?style=for-the-badge&logo=typescript&logoColor=38BDF8" alt="TypeScript" />
<img src="https://img.shields.io/badge/FastAPI-0B1120?style=for-the-badge&logo=fastapi&logoColor=38BDF8" alt="FastAPI" />
<img src="https://img.shields.io/badge/Node.js-0B1120?style=for-the-badge&logo=nodedotjs&logoColor=38BDF8" alt="Node.js" />
<img src="https://img.shields.io/badge/Playwright-0B1120?style=for-the-badge&logo=playwright&logoColor=38BDF8" alt="Playwright" />
<br/>
<img src="https://img.shields.io/badge/PostgreSQL-0B1120?style=for-the-badge&logo=postgresql&logoColor=38BDF8" alt="PostgreSQL" />
<img src="https://img.shields.io/badge/Redis-0B1120?style=for-the-badge&logo=redis&logoColor=38BDF8" alt="Redis" />
<img src="https://img.shields.io/badge/MinIO-0B1120?style=for-the-badge&logo=minio&logoColor=38BDF8" alt="MinIO" />
<img src="https://img.shields.io/badge/Weaviate-0B1120?style=for-the-badge&logo=weaviate&logoColor=38BDF8" alt="Weaviate" />
<br/>
<img src="https://img.shields.io/badge/AWS-0B1120?style=for-the-badge&logo=amazonwebservices&logoColor=38BDF8" alt="AWS" />
<img src="https://img.shields.io/badge/Docker-0B1120?style=for-the-badge&logo=docker&logoColor=38BDF8" alt="Docker" />
<img src="https://img.shields.io/badge/Kubernetes-0B1120?style=for-the-badge&logo=kubernetes&logoColor=38BDF8" alt="Kubernetes" />
<img src="https://img.shields.io/badge/Linux-0B1120?style=for-the-badge&logo=linux&logoColor=38BDF8" alt="Linux" />
<img src="https://img.shields.io/badge/Anthropic-0B1120?style=for-the-badge&logo=anthropic&logoColor=38BDF8" alt="Anthropic" />
</p>

### Selected work

<table>
<tr>
<td width="50%" valign="top">

**[sentinelscrape](https://github.com/pandeyvishwas51-oss/sentinelscrape)**

A control plane for anti-bot research. It probes which browser fingerprints
still beat Cloudflare, DataDome, and Akamai, detects drift with ML, and pushes
proven fixes to scrapers over REST and WebSocket. FastAPI, Playwright, Docker,
Kubernetes.

</td>
<td width="50%" valign="top">

**[arrowcrawl](https://github.com/pandeyvishwas51-oss/arrowcrawl.dev)**

A full web data-extraction platform: scraping API, browser extension, and
dashboard. Self-hosted on Docker with Postgres, Redis, MinIO, and SearxNG.
Large Python and TypeScript codebase built to run on my own servers.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[freshness-aware-rag](https://github.com/pandeyvishwas51-oss/freshness-aware-rag)**

Re-rank RAG retrieval by time decay and source authority, so recent trusted
sources beat stale but similar ones. A real scoring model that sits after your
vector store.

</td>
<td width="50%" valign="top">

**[ArrowCode](https://github.com/pandeyvishwas51-oss/ArrowCode)**

An autonomous multi-agent engineering orchestrator. Five agents research,
design, adversarially review, implement, and hotfix in a continuous loop.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[arrowlabs](https://github.com/pandeyvishwas51-oss/arrowlabs.ai)**

A commerce AI platform built on a pluggable pipeline: every stage is a module
wired by a registry, so adding a marketplace or a generator is one registration.
Ingests products, builds brand and keyword intelligence, generates and validates
listings.

</td>
<td width="50%" valign="top">

**Scraper toolkit**

[crawlsync](https://github.com/pandeyvishwas51-oss/crawlsync) semantic diffs
between crawls, [scrapeguard](https://github.com/pandeyvishwas51-oss/scrapeguard)
scraper health monitoring, and
[schemaweaver](https://github.com/pandeyvishwas51-oss/schemaweaver) schema
inference from raw extractions.

</td>
</tr>
</table>

<div align="center">

Also: **[unsynth](https://github.com/pandeyvishwas51-oss/unsynth)** AI-text detection on PyPI · **[vahi](https://github.com/pandeyvishwas51-oss/vahi)** invoice OCR for finance teams · **[threearrow](https://github.com/pandeyvishwas51-oss/threearrow.ai)** AI career platform · **[save47](https://github.com/pandeyvishwas51-oss/save47)** media downloader

</div>

### Activity

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=pandeyvishwas51-oss&show_icons=true&hide_border=true&count_private=true&include_all_commits=true&bg_color=0B1120&title_color=38BDF8&icon_color=38BDF8&text_color=CBD5E1" alt="stats" />
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=pandeyvishwas51-oss&layout=compact&hide_border=true&langs_count=8&bg_color=0B1120&title_color=38BDF8&text_color=CBD5E1" alt="top languages" />

</div>

### Reach me

[LinkedIn](https://www.linkedin.com/in/vishwas-v-pandey-172253371/) · open an
issue on any repo · **pandeyvishwas51@gmail.com**
