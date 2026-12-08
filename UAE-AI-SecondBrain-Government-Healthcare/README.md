# Government Second Brain in Healthcare

**ITU AI for Good Lab Hackathon — United Arab Emirates 2026**  
**V3.2 | Healthcare and public services**

An omnichannel, policy-grounded architecture for institutional intelligence, responsible multi-agent decision support and cross-government coordination. Emirates Health Services (EHS) provides the healthcare reference use case, with consumer complaints and medical error allegations as the primary demonstration workflows.

[Project repository](https://github.com/MahmoudAlaaOmran/UAE-AI-SecondBrain-Government-Healthcare) · [Technical report](docs/Official_Report.pdf) · [Interactive simulator](docs/index.html) · [Solution design](docs/TECHNICAL_REPORT.md) · [Requirements and validation](docs/ACCEPTANCE.md)

**Status:** Research and hackathon proof of concept. This is not a deployed government service, a certified clinical product or a legal decision system. Operational inputs and performance figures are synthetic. No live institutional systems or patient records are connected.

## Team

| Name | Role |
|---|---|
| Mahmoud Alaa Omran | Team leader |
| Amal Karmostaje | Team member |
| Mona Ismail | Team member |

## Purpose and business value

Government institutions hold knowledge across legislation, service procedures, complaints, customer interactions, digital channels and operational performance systems. The Second Brain demonstrates how these fragmented sources can inform evidence-based recommendations while preserving institutional authority, clinical governance, privacy and human oversight.

The architecture supports a continuous improvement cycle: collect signals, correlate explicitly linked events, retrieve relevant knowledge, evaluate evidence through specialized institutional roles, mediate conflicts, prepare recommendations for authorized human review and measure approved improvement outcomes. The final two activities require operational integration and institutional authorization.

### Core capabilities

- **Omnichannel intelligence:** catalog of 17 proposed source categories, with synthetic event replay and explicit correlation-based deduplication.
- **Complaint intelligence:** separate service complaint and medical error allegation pathways, preserving the authority of competent clinical and legal reviewers.
- **Institutional memory:** machine-readable source registry, local PDF/text ingestion, provenance, sector and jurisdiction filters, and explainable TF-IDF retrieval.
- **Multi-agent coordination:** six deterministic institutional role evaluators with distinct mandates, evidence queries and event audiences; optional LLM advisory integration.
- **Progressive simulation:** persistent T1–T3 event sequence, cumulative restrictions, structured decision records and hash-linked audit evidence.
- **Governance:** architectural mapping to ITU-T Y.3172, ITU AI Readiness themes and Federal Decree-Law No. (7) of 2026, subject to legal verification.
- **Cross-government design:** synthetic education use case and PMO-level aggregate view illustrate a reusable core and sector-specific safeguards.

## Data ecosystem

The following catalog describes target integrations, not active connections.

| Domain | Proposed sources |
|---|---|
| Customer experience | Customer Pulse, Google Reviews, mystery shopper, digital feedback forms |
| Customer relationship management | National CRM, Entity CRM, contact center, calls |
| Digital services | Website, mobile app, service transactions |
| Institutional performance | KPI performance, initiatives, HR system |
| Healthcare intelligence | Wareed electronic medical record system (approved aggregate indicators only) |
| Institutional knowledge | Internal policies, external policies |

The synthetic feed contains 14 signals and 12 distinct theme/reference correlations. Correlations are neither unique complaint counts nor proof of causation. Production access requires approved connectors, purpose limitation, classification, data minimization and source-owner authorization. Raw medical records, call recordings and individual HR records are outside the public sandbox.

See [data source architecture](docs/OMNICHANNEL.md) and [source catalog](data/channels.json).

## Architecture

![Government Second Brain reference architecture](docs/diagrams/08-v3.png)

The reference architecture separates source ingestion, institutional memory, knowledge retrieval, agent coordination, policy controls and authorized human decisions. The Python backend executes the synthetic simulation independently of the browser and stores sequential runs in SQLite. The enterprise integration layer, federated data exchange, distributed storage and authenticated approval workflow are proposed extensions.

| Layer | Implemented baseline | Optional or proposed |
|---|---|---|
| Interface | HTML, CSS, JavaScript; offline and backend modes | Government identity and design system integration |
| API | Python HTTP server and JSON endpoints | Authenticated API gateway and live source adapters |
| Knowledge | JSON registry, local document ingestion, sparse TF-IDF vectors | Complete reviewed policy corpus, XML adapters, distributed vector database, knowledge graph |
| Agent evaluation | Six role-specific deterministic evaluators | Optional Bedrock advisory assessments and BGE-M3 hybrid retrieval; not validated |
| Orchestration | Ordered event release, cumulative vetoes and SQLite state | Production workflow and authenticated reviewer approvals |
| Assurance | Synthetic safety gates and SHA-256-linked audit records | Independent audit anchoring, access control, operational DLP and production security testing |
| Federation | Synthetic sector aggregates | Authorized cross-entity interoperability and PMO intelligence |

Detailed diagrams: [complaints](docs/diagrams/02-complaints.svg), [retrieval](docs/diagrams/03-retrieval.svg), [enterprise integration](docs/diagrams/04-enterprise.svg), [PMO federation](docs/diagrams/05-federation.svg), [AWS](docs/diagrams/06-aws.svg), [scenario flow](docs/diagrams/07-scenarios.svg), [omnichannel reference architecture](docs/diagrams/09-omnichannel.svg). The omnichannel reference diagram depicts the initial 13-source design; the current source catalog contains 17 categories.

## Institutional roles and demonstration scenarios

| Role | Mandate |
|---|---|
| Service Journey Analyst | Analyze service performance and recommend investigation |
| Policy and Legal Adviser | Retrieve applicable guidance and flag authority conflicts |
| Clinical Safety Reviewer | Escalate clinical concerns; prevent automated clinical or liability decisions |
| Privacy and Data Governance Guardian | Enforce simulated restrictions on external transfers |
| Cybersecurity and Assurance Adviser | Record security concerns and recommend authorized review |
| Institutional Coordinator | Reconcile assessments and prepare accountable review packets |

| Scenario | Demonstrated outcome |
|---|---|
| C1 — Consumer complaint | Service-owner investigation and human review |
| C2 — Medical error allegation | Hold clinical decisions and route to competent reviewers |
| T1 — Service deterioration | Investigate the synthetic completion decline from 76% to 53% |
| T2 — Restricted data transfer | Block simulated external transfer and disable external model invocation |
| T3 — Policy conflict | Hold automatic rejection and eligibility changes; retain the unresolved T2 block |
| E1 — Education complaint | Illustrate cross-sector reuse without assuming healthcare authority |

No agent is authorized to determine medical negligence, change eligibility, disclose restricted records or execute government decisions. See the [seven-minute demonstration](docs/DEMO.md).

## Run the demonstration

### Option A — Standalone HTML simulator

Open [`docs/index.html`](docs/index.html) in Chrome or Edge. No installation, server or credentials are required. The offline mode uses synthetic engine-generated fixtures and browser-based retrieval; it does not execute the Python engine or persist server audit records.

The nine interactive views cover executive intelligence, data sources, live replay, complaints, scenario laboratory, knowledge retrieval, federal governance, PMO intelligence, and architecture and evidence. Presentation mode, keyboard navigation (Alt+1–9), reset and evidence export support recording and demonstration.

![Executive intelligence dashboard](docs/screenshots/01-executive.png)

### Option B — Real-time synthetic backend

Requires Python 3.10+; Python 3.12 is used by the CI configuration. The baseline uses the Python standard library.

```bash
python server.py
```

Open `http://localhost:8080`. The dashboard can connect to the local backend and compute deterministic assessments, replay results and retrieval responses on request. SQLite stores sequential scenario state in `runtime/brain.sqlite` by default. The `/classic` route provides an alternative interface.

Windows launcher: `START_WINDOWS.bat`. macOS/Linux launcher: `sh START_MAC_LINUX.sh`.

The server listens on all network interfaces and does not implement authentication. Run only with appropriate local network restrictions or behind an approved authenticated proxy. Use synthetic data exclusively.

### Option C — Docker

```bash
docker build -t secondbrain:v3.2 .
docker run --rm -p 127.0.0.1:8080:8080 secondbrain:v3.2
```

A writable volume at `/app/runtime` is required for state persistence across container replacements. The Docker build and cloud execution require independent validation.

### Optional enhanced AI profile

The standard mode requires no API key. The optional AI profile includes a BGE-M3 embedding adapter and an AWS Bedrock Converse advisory adapter. See [knowledge pipeline](docs/KNOWLEDGE.md) and [AWS configuration](docs/AWS.md) for dependencies, model configuration and IAM prerequisites. Both optional profiles remain unvalidated. External model outputs cannot override deterministic safety gates; restricted scenarios and unresolved privacy blocks disable external model invocation.

## Hosting and deployment

### GitHub Pages

The `docs/` directory contains the standalone interactive simulator. Configure **Settings → Pages → Deploy from a branch**, select the publication branch and `/docs`, then save. The expected project URL after a successful Pages deployment is:

https://mahmoudalaaomran.github.io/UAE-AI-SecondBrain-Government-Healthcare/

GitHub Pages serves the static simulator only and cannot execute the Python backend. The Pages URL is not asserted to be active.

### AWS

The Docker application is designed for an AWS Elastic Beanstalk Docker environment using Amazon Linux 2023. The default demonstration does not require Bedrock credentials. Use a source bundle with the root `Dockerfile`, port `8080`, and `/health` as the health-check endpoint. Region selection, network access, HTTPS, IAM, persistence and cost controls require approval and configuration. See the [deployment guide](docs/AWS.md). Live AWS deployment has not been verified.

## Repository structure

```text
├── server.py                  # HTTP server and JSON API
├── gsb/
│   ├── engine.py              # Baseline engine and regression support
│   ├── v3.py                  # Retrieval, role evaluation, orchestration and audit
│   └── channels.py            # Source catalog, governance and synthetic replay
├── data/                      # Knowledge registry, scenarios, source catalog and fixtures
├── scripts/ingest.py          # Local public PDF/text ingestion
├── web/                       # Backend-connected simulator and alternative interface
├── docs/
│   ├── index.html              # Standalone simulator / GitHub Pages
│   ├── Official_Report.pdf     # Five-page ITU technical report
│   ├── Official_Report.docx    # Editable technical report
│   ├── TECHNICAL_REPORT.md     # Detailed business and technical design
│   ├── ACCEPTANCE.md          # Requirements traceability
│   ├── KNOWLEDGE.md           # Retrieval and ingestion pipeline
│   ├── OMNICHANNEL.md          # Source architecture
│   ├── FEDERAL_AI_GOVERNANCE.md # Article-by-article design mapping
│   ├── API.md                 # Interface contract
│   ├── AWS.md                 # Deployment guide
│   ├── DEMO.md                # Demonstration script
│   ├── diagrams/              # PNG, SVG and Graphviz sources
│   ├── screenshots/           # Rendered offline interface evidence
│   ├── demo-evidence.json     # Synthetic scenario execution evidence
│   └── test-results.txt       # Recorded validation results
├── tests/                     # Automated regression tests
├── .github/workflows/test.yml # CI configuration
├── Dockerfile                 # Baseline container configuration
├── Dockerfile.ai              # Optional enhanced AI configuration
└── requirements-ai.txt        # Optional AI dependencies
```

## Knowledge base, governance and standards

`data/knowledge.json` contains original summaries of selected public documents, source pointers and labeled synthetic records. It is not a complete legislation corpus. The local ingestion utility creates versioned, traceable chunks from reviewed public PDFs or text. Baseline retrieval uses TF-IDF and cosine similarity, including limited Arabic keyword coverage. Optional dense retrieval uses local BGE-M3 embeddings and a SQLite cache; distributed vector storage remains proposed.

The project adapts the logical ML pipeline of **ITU-T Y.3172** (SRC, C, PP, M, P, D, SINK and orchestration) to public-sector intelligence. It maps relevant AI Readiness themes but does not claim ITU certification or a scored readiness assessment.

**Federal Decree-Law No. (7) of 2026 concerning the Use of Artificial Intelligence Systems in Federal Entities** is mapped separately across all 11 articles. The Arabic reference is dated 1 October 2026; official Gazette publication, effective date, applicability and distribution authorization require verification. Articles 5–7 inform the proposed institutional authority, human oversight, legal safeguards and data protection design. The original decree is not included or indexed for external AI processing. The advisory sandbox and a future autonomous system may have different legal scope. The mapping is not legal advice or certified compliance.

Key public references:

- [EHS general complaint service](https://www.ehs.gov.ae/Handlers/DownloadPDF.ashx?id=29294) and [medical complaint service](https://www.ehs.gov.ae/Handlers/DownloadPDF.ashx?id=29296&info=true)
- [UAE ICT in health sector legislation and policy](https://u.ae/en/about-the-uae/digital-uae/whole-of-government-approach/digital-health/ict-in-the-health-sector)
- [UAE health ICT executive regulation](https://uaelegislation.gov.ae/en/legislations/1444)
- [UAE data protection laws](https://u.ae/en/about-the-uae/digital-uae/data/data-protection-laws)
- [UAE National AI Strategy 2031](https://ai.gov.ae/strategy/) and [UAE AI Charter](https://ai.gov.ae/wp-content/uploads/2024/07/UAEAI-Methaq-EN2-3.pdf)
- [ITU-T Y.3172](https://www.itu.int/rec/T-REC-Y.3172/en) and [ITU AI Readiness framework](https://www.itu.int/epublications/publication/ai-ready-analysis-towards-a-standardized-readiness-framework)
- [ITU AI Readiness reference code](https://github.com/CrashingGuru/ITUAIReadiness) and [ITU Sandbox Training](https://github.com/CrashingGuru/Sandbox_Training) — reference implementations; not integrated into this release
- [WHO guidance on AI ethics and governance for health](https://www.who.int/publications/i/item/9789240029200)

## Evaluation and reproducibility

```bash
python -m unittest discover -s tests -v
```

Recorded V3.2 validation includes 23 passing unit tests, 16 direct API handler checks and nine offline interface views tested by direct browser rendering. These results cover synthetic complaint routing, event order, cumulative restrictions, audit verification, sector and jurisdiction filters, limited Arabic keyword retrieval, governance mapping and event correlation. File/HTTP browser navigation, Docker builds, live cloud deployment, optional neural/LLM profiles and production assurance were not validated in the recorded test run. See [test evidence](docs/test-results.txt).

Research and engineering priorities include the full verified public policy corpus, ITU reference-code integration, distributed vector storage, expert-labeled multilingual retrieval evaluation, LLM validation, institutional workflow confirmation and secure production interoperability. Candidate contributions include machine-readable policy provenance, institutional agent mandates, progressive event contracts, mediation and audit schemas, and federated intelligence. These are proposals for further investigation rather than confirmed standards deficiencies.

## Security, publication and code rights

Only synthetic operational data and reviewed public-source material belong in this repository. Do not commit credentials, runtime databases, confidential policies, patient records or other restricted data. Publication of team contact details and decree-derived content requires appropriate authorization. Source applicability and current legal requirements must be confirmed by competent reviewers.

No open-source license has been selected. Third-party sources remain subject to their respective rights and terms. Any code reuse license must be approved in accordance with competition requirements and applicable institutional intellectual-property policies.
