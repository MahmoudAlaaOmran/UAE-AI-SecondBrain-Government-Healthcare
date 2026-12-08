# Government Second Brain in Healthcare | V3.2 competition candidate
AI for Good Lab UAE 2026 • EHS reference use case • synthetic sandbox, not a government deployment.

**Existing project repository:** [https://github.com/MahmoudAlaaOmran/UAE-AI-SecondBrain-Government-Healthcare](https://github.com/MahmoudAlaaOmran/UAE-AI-SecondBrain-Government-Healthcare). This ZIP is an unpublished replacement release for that repository.

**Acceptance:** [27 November feedback and mentoring criteria](docs/ACCEPTANCE.md). [Official five-page report](docs/Official_Report.pdf).

V3 extends V2 with sequential, persisted T1→T2→T3 events, role-specific evidence, cumulative vetoes, a simulated PMO aggregate view, public-source provenance and an optional Bedrock advisory adapter and BGE-M3 hybrid retrieval profile. The default runs offline with TF-IDF and deterministic role evaluators; the AI profile requires installation and verification. No clinical or legal decisions or external actions are executed.

## Run
```sh
python server.py
# open http://localhost:8080
python -m unittest discover -s tests -v
```
Docker: `docker build -t secondbrain:v3 .` then `docker run --rm -p 8080:8080 secondbrain:v3`. Mount a writable volume at `/app/runtime` if persistence across containers is required. Run on a private or access-restricted network. No actual personal or confidential data.

## Optional AI profile (not locally executed)
`docker build -f Dockerfile.ai -t secondbrain:ai .` downloads model weights at build time. Run with port 8080 and `GSB_BEDROCK_MODEL` and `GSB_BEDROCK_REGION` set only after selecting an approved available model and region and configuring IAM; no embedded credentials. The default Dockerfile supports `--build-arg ENABLE_BEDROCK=1` for Bedrock without dense retrieval. Bedrock calls only curated synthetic summaries and public evidence; T2 skips all external calls. Model output is advisory, validated for citation IDs, and cannot alter safety gates. Fallback is explicitly labeled. Local dense retrieval can be enabled with `pip install -r requirements-ai.txt`, download approved weights before running, then set `GSB_RETRIEVAL=dense`. Dense profile is not tested here. SQLite stores embeddings, not a distributed database.

## Public knowledge
`data/knowledge.json` contains verified paraphrases of three official documents, additional reference pointers and labeled simulations. Original files and full corpus are not bundled. Use `scripts/ingest.py` with a reviewed manifest to chunk public PDFs/text, preserving hashes and page anchors. See `docs/KNOWLEDGE.md`. No ITU upstream code was downloaded; independent implementation, with upstream links and integration pending. Do not represent this as complete compliance.

## Submission
- `docs/Official_Report.pdf` — five-page report; `docs/Official_Report.docx` editable.
- `docs/TECHNICAL_REPORT.md` — detailed design, business workflows and gap analysis.
- `docs/ACCEPTANCE.md` — explicit status against mentoring and individual feedback.
- `docs/API.md`, `docs/AWS.md`, `docs/DEMO.md` — interfaces, deployment, judging script.
- `docs/demo-evidence.json`, `docs/test-results.txt` — actual local evidence; V3.2 offline screenshots available.

For AWS, see `docs/AWS.md`. This candidate has not been deployed, published, or validated against live EHS systems. Use a separate Git branch; remove obsolete V2 documents. Public release should exclude personal contact information, confidential documents and runtime databases.

Diagrams 01–07 are conceptual reference diagrams carried forward from V2; 08 is the V3 baseline architecture. The `gsb/engine.py` module is retained for V2 regression tests; the server imports `gsb/v3.py`.

## V3.1: federal governance and customer channels
Adds 13 proposed source categories, fixed synthetic correlation intelligence and Article 1–11 design mapping. See [omnichannel design](docs/OMNICHANNEL.md) and [governance mapping](docs/FEDERAL_AI_GOVERNANCE.md). Supplied decree publication and distribution permission are unverified: review before public upload. Original PDF not bundled or indexed. No live integrations.

## V3.2 competition package (8 December 2026)
**Team:** Mahmoud Alaa Omran (team leader), Amal Karmostaje, Mona Ismail (mona.ismail@ehs.gov.ae).

- **Offline recording:** open `docs/index.html` directly; self-contained interactive simulator, no setup. GitHub Pages can publish `/docs` from the selected branch.
- **Real-time sandbox:** run `python server.py` (Python 3.10+), open `http://localhost:8080`; default dashboard auto-connects to the server. `/classic` is the earlier interface. Backend mode computes the replay and case results on request and stores progressive events in SQLite. No actual EHS sources are connected.
- **Recording:** use Presentation mode; Alt+1–9 selects screens; Escape exits presentation mode. Export evidence from scenario lab. `docs/screenshots/` contains rendered offline screenshots.
- **Sources:** 17 proposed categories, 14 synthetic events, 12 distinct correlations. Google Reviews, KPI performance, HR and Wareed added; aggregate-only design.
- **Tests:** 23 unit tests, independent API handler checks and offline browser interaction tests; see `docs/test-results.txt`. Actual file/server browser navigation could not be tested in this environment.
- **Public release:** review permission to publish decree mapping and named team contacts; no original decree PDF or restricted records included. Full original public corpus, upstream ITU reference integration, distributed vector store, neural/Bedrock verification and AWS deployment remain open.
