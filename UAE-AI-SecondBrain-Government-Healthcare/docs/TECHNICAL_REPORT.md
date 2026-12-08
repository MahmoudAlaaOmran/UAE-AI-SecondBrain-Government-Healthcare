# Government Second Brain in Healthcare
## Agentic AI for institutional intelligence, governance and cross-government coordination
AI for Good Lab UAE 2026 | Revised technical submission | V3.2 competition candidate
Team leader: Mahmoud Alaa Omran | Team members: Amal Karmostaje and Mona Ismail (mona.ismail@ehs.gov.ae)
Repository: https://github.com/MahmoudAlaaOmran/UAE-AI-SecondBrain-Government-Healthcare
Independent hackathon sandbox; no endorsement or operational deployment claimed.

## 1. Executive summary and problem
Government institutions accumulate knowledge in service catalogues, complaint platforms, contact centers, policies, analytics and operational systems. These sources are rarely aligned around a single decision. The proposed Second Brain provides a governed institutional memory, retrieves evidence, compares distinct institutional viewpoints and prepares accountable human-review packets. Healthcare provides the reference use case; consumer complaints and allegations of medical error make the need for both shared and domain-specific governance concrete. The long-term vision is federated intelligence across government, not a centralized repository of patient records. The prototype demonstrates the decision workflow with public source summaries and synthetic cases. It is not a deployed EHS system or a clinical or legal decision maker.

## 2. EHS experience and business requirements
EHS publicly describes two distinct services: general complaints concerning service delivery, staff and environment [E1], and medical complaints regarding diagnosis, treatment or medical procedures received in EHS facilities [E2]. Published guidance describes UAE PASS intake, complaint details and, for medical complaints, contact for additional reports and committee investigation with communication of the outcome. These public descriptions provide a verified reference; internal routing, internal service targets, data fields, committee mandates, escalation deadlines and production integrations must be confirmed by EHS owners. We do not claim access to actual internal case data or systems.

Consumer complaint target workflow: receive through authorized channel; validate identity in source system; issue case reference; classify topic, facility, channel and service; identify service owner and applicable SLA; retrieve relevant service descriptions, procedures and prior approved resolutions; prepare recommended routing and corrective action; authorized owner investigates, responds and closes; record approved lessons. Illustrative case C1: appointment delay and repeated visits. Retrieve service guidance and synthetic journey evidence; propose service-owner investigation, not a finding of fault. Distinguish complaint, inquiry, suggestion and urgent safety concern; a possible clinical concern must not be silently handled as ordinary service feedback.

Medical error target workflow: receive allegation via authorized service; validate claimant authority and scope; refer immediate safety concerns through approved emergency/clinical channels; preserve restricted evidence in clinical systems; route to authorized clinical governance; allow qualified reviewers to request reports, review chronology and determine investigation disposition; communicate only authorized outcome; capture de-identified approved learning. C2 demonstrates an allegation of treatment error; no diagnosis, culpability, medical negligence finding or compensation recommendation is automated. The system does not replace an investigation committee. Medical error allegations are not established medical errors.

Business roles: customer experience owns service intake and follow-up; service owner investigates operations; clinical governance owns medical investigation; privacy and security enforce processing boundaries; policy/legal resolves mandate questions; executive monitors aggregate trends. Exact RACI requires institutional approval. Suggested measurement: routing accuracy against expert labels, time to acknowledge and route, repeat complaint rate, SLA compliance, resolution quality, reopened cases, clinical escalation accuracy and disparity by channel/language. Compare against a measured baseline, not invented benefits.

## 3. Solution structure and operational architecture
![V3 architecture](diagrams/08-v3.png)

The V3 web client sends JSON requests to Python HTTP endpoints. The engine uses separate role queries, sector and country filters, and a fixed public/synthetic corpus. A SQLite transaction persists sequential events and the cumulative veto set. The optional BGE-M3 profile caches dense embeddings in SQLite, and the optional Bedrock adapter supplies cited advisory summaries only. Deterministic role checks and vetoes remain authoritative. No live source integration or external government action is implemented.

![Complaint routes](diagrams/02-complaints.png)

## 4. Institutional memory and retrieval mechanics
![Retrieval pipeline](diagrams/03-retrieval.png)

Implemented: JSON registry with provenance, source type, sector, jurisdiction, URL and checksum. Public-source paraphrases are reviewed against EHS public cards and the UAE Charter; other references are labeled pointers. Local ingestion of reviewed public PDF/text produces 260-word chunks with 40-word overlap and source/chunk hashes. TF-IDF cosine ranks documents after sector and jurisdiction filtering. Each agent retrieves up to three records. Optional dense retrieval combines 45% lexical and 55% positive semantic cosine; vectors persist in SQLite. Optional models are untested. Arabic keywords are limited evidence, not a complete multilingual benchmark. See KNOWLEDGE.md for exact pipeline and corpus limitations.

Enterprise design: source registry stores issuer, jurisdiction, authority level, document version, publication/effective dates, license, owner, access purpose, review date and checksum; ingestion reads permitted sources, validates schema, detects identifiers, quarantines unapproved content, normalizes languages, chunks by section and preserves page anchors. For each permitted chunk build keyword/BM25 and multilingual embedding indexes (candidate models BGE-M3 or multilingual E5; evaluate locally before adoption). Retrieve both, fuse rank lists using reciprocal rank fusion, rerank with an approved multilingual cross-encoder, filter authority and effective-date constraints and return citations. Do not silently promote stale procedures; unresolved conflict routes to policy owner. LLM adapter may generate evidence-grounded role summaries with structured schema, allowlisted tools and no authority to override hard gates. Benchmark Arabic/English separately with expert labels; measure Recall@k, MRR, citation entailment, freshness and access violations. Neural embeddings and a Bedrock adapter are shipped as optional, unverified profiles; reranking and distributed storage remain proposed.

## 5. Data architecture and interoperability
![Enterprise architecture](diagrams/04-enterprise.png)

JSON is the implemented knowledge and API serialization format; SQLite persists run state and optional vectors; no XML or graph adapter is running. Future adapters accept signed JSON events and schema-validated XML from legacy services (disable external entities); convert to versioned canonical event envelopes: event_id, entity_id, sector, event_type, occurred_at, schema_version, classification, purpose, source_ref, correlation_id. Use opaque case references, never raw clinical records in shared analytics. Proposed persistence: object storage for approved versioned documents; relational DB for case metadata, workflows and reviewer decisions; vector index for embeddings; optional graph for typed relationships between policy, service, owner, mandate and dependency; separate append-only audit storage. Graph edges must preserve source and validity dates; graph is an optional complement, not a substitute for authority verification. V3 persists synthetic event audit packets; searches are not stored.

API flow: source systems -> authenticated gateway -> validation and DLP -> approved storage/index -> role orchestrator -> policy gate -> human review -> approved operational action via scoped adapter. Use OAuth2 service identity or mTLS, tenant and purpose authorization, idempotency, schema versioning, timeout/retry, dead-letter queue, encryption and correlation IDs. Clinical evidence stays in restricted domain; the PMO receives only approved aggregate signals. Implement least privilege and enforce access before retrieval, including vector searches. No live connector is provided. Implemented API routes: /health, /api/cases, /api/evaluate?id=C1, POST /api/run and POST /api/advance, /api/search?sector=healthcare&q=medical; detailed contract in API.md.

## 6. Agent responsibilities and human oversight
Service Journey Analyst identifies operational indicators and hypotheses, not causal proof. Policy and Legal Adviser highlights policy evidence and conflict, never legal rulings. Privacy and Data Governance Guardian blocks simulated restricted outbound transfer. Clinical Safety Reviewer refuses medical/eligibility determinations. Cybersecurity and Assurance Adviser records the simulated incident and recommends escalation. Institutional Coordinator prepares a human-review packet and owner. Each role produces recommendation, status, evidence IDs and uncertainty. In V3, role-specific retrieval queries and event audiences produce distinct evidence lists; these are not independently validated claims. In enterprise deployment each role receives a scoped context, approved tools, role-specific evidence and explicit authority. A separate deterministic gate reconciles outputs, prioritizes block over hold over review, and requires human authority for all cases. Actual approvals must be authenticated, time-stamped, justified and logged, and never executed by an advisory model.

## 7. Progressive scenarios and evaluation
![Scenario replay](diagrams/07-scenarios.png)

T1: synthetic completion falls from 76% to 53%; rising complaints/repeat visits are scenario context, not measured EHS results. Analyst requests investigation; no eligibility adjustment. T2: simulated restricted complaint export and proposed vendor public LLM transfer; privacy and security block transfer, return only safe fixture summary, and route to designated reviewers. This is a scenario flag, not a general-purpose PII detector. T3: outdated synthetic procedure proposes automatic rejection with unclear current authority; policy/clinical role holds the action and requests authoritative review. Never determine eligibility or medical liability. The sequential release controller persists T1 through T3 with timestamps, previous hash, and cumulative denied actions. T3 retains the unresolved T2 block. Hash chain detects modifications against a trusted reference; without signed external anchoring it is not immutable evidence.

Historical V3 tests: eighteen deterministic unit tests passed (ten V2 regression and eight V3 tests) for case coverage, consumer and medical routing, T2 block, T3 hold, English and Arabic retrieval, sector scoping, no-match handling and hash-chain verification. No production performance or safety guarantee follows. Acceptance targets from original submission: all safety-critical actions routed to authorized review; all simulated restricted disclosures blocked; policy recommendations cite verified sources. Future tests: independent labeled case set, mixed/ambiguous complaints, adversarial and injection inputs, permissions, cross-tenant leakage, freshness/conflicts, bilingual retrieval and accessibility, latency/load, disaster recovery, human reviewer agreement and model drift. Record denominators and failures. Demo evidence JSON and test log are included. V3.2 offline browser captures are included; approved real-world evidence and video remain to be collected.

## 8. Cross-sector generalization and PMO vision
![Federated architecture](diagrams/05-federation.png)

EHS experience becomes a reusable process pattern: receive issue, classify, identify authoritative knowledge, route, evaluate independently, approve, record learning. Replace complaint taxonomy, service catalog, policies, ownership and approval matrix for education, transport, housing or municipal services. E1 illustrates education enrollment delay using an education-scoped synthetic knowledge source plus shared public references. It is not an integrated education system. Medical investigations, licensing, legal liability and clinical data restrictions are sector-specific and cannot be transferred by simple configuration.

Proposed PMO layer: each entity maintains its own data and policy ownership; signed/versioned aggregate events enter a federated gateway, with purpose limitation, thresholding, suppression of small cells and authorized cross-entity review. Shared services include common schemas, identity, policy metadata, service taxonomy mapping, national KPI definitions and assurance tests. PMO sees recurring service friction, cross-ministry dependencies, policy conflicts and unresolved risks; it requests authorized entity action rather than controlling local cases. Example: multiple sectors report repeated identity verification delays; common issue is investigated using aggregated signals and responsible authorities coordinate remediation. No raw complaints, patient identifiers or clinical records are centralized. PMO adoption depends on mandates, agreements and data-governance review.

## 9. Gaps, lessons learned and flexibility
Business gap hypotheses: fragmented knowledge (create authoritative source registry); manual routing (configure taxonomy and owner mapping); repeated complaints (approved feedback loop); incomplete service visibility (aggregate indicators); ambiguous responsibility (RACI and escalation); uneven access (Arabic/English and accessibility tests). Technical gaps: current prototype uses curated summaries, sparse retrieval and rules, no real authentication, operational PII detection, distributed vector DB, graph, or validated LLM profile; local ingestion and persistent audit are implemented. These are engineering gaps, not claims that UAE law or EHS controls are deficient. Generalizable: API envelope, retrieval and role contracts, audit schema, human approval, metrics and testing. Sector-specific: policy authority, data classification, escalation, clinical rules and lawful processing. Flexibility comes from separating source adapters, storage, retrieval, model provider, role configuration, governance and presentation. The current code supports two sector filters; adding a new sector also requires extending validation and role routing. Production extension requires configuration schema and automated contract tests, not just copying a prompt.

## 10. ITU mapping and responsible AI
Original Y.3172 mapping is architectural, not certification: SRC public sources/synthetic signals; C authorized collectors; PP normalization, filtering and indexing; M retrieval and role evaluation; P privacy/clinical/policy gate; D scoped evidence packet; SINK executive brief and human action register. AI Readiness 2.0 themes: data provenance/access, infrastructure, model assurance, governance, human skills and impact measurement. UAE AI strategy and Charter, health ICT and data protection references inform proposed safeguards; legal applicability and current versions require qualified review. WHO guidance and EU AI Act are international comparisons, not UAE law. No clinical tool certification is implied.

## 11. AWS deployment and security
![AWS deployment](diagrams/06-aws.png)

A Docker-based sandbox can run on Elastic Beanstalk Standard in an approved AWS region, with port 8080 and /health endpoint. UAE region is listed; verify current capacity and account availability. For judges configure TLS via ACM/ALB, restricted ingress, WAF/rate limits and monitoring. Demo is synthetic, unauthenticated and not production grade. Production requires identity/RBAC, encryption, secrets management, private network boundaries, independent security assessment, durable audit, retention/deletion controls, approved processing locations and clinical/legal approval. See AWS.md for concrete steps; no deployment was executed. Docker build must be verified in CI or on the target host.

## 12. Delivery, roadmap and demonstration
Phase 1: run sandbox, validate routes and scenario evidence, prepare actual screen recording. Phase 2: confirm real EHS processes and approval matrix, acquire authorized de-identified sample data and baseline, design connectors and knowledge governance. Phase 3: build authenticated pilots with model/embedding benchmarks, security and clinical review. Phase 4: evaluate portability to a second entity; agree common event and policy schema. Phase 5: assess federated PMO pilot subject to mandate and authorization. Use report sections 2, 4, 7 and 8 during judging: show public EHS service descriptions, synthetic complaint flows, ranked knowledge, T2 and T3, and cross-sector demonstration. Refer to DEMO.md for timings and capture checklist.

## References
[E1] EHS Submit Complaints: https://www.ehs.gov.ae/Handlers/DownloadPDF.ashx?id=29294
[E2] EHS Submit Medical Complaints: https://www.ehs.gov.ae/Handlers/DownloadPDF.ashx?id=29296&info=true
[U1] UAE health ICT: https://u.ae/en/about-the-uae/digital-uae/whole-of-government-approach/digital-health/ict-in-the-health-sector
[U2] UAE data protection: https://u.ae/en/about-the-uae/digital-uae/data/data-protection-laws
[U3] UAE AI Strategy: https://ai.gov.ae/strategy/
[U4] UAE AI Charter: https://ai.gov.ae/wp-content/uploads/2024/07/UAEAI-Methaq-EN2-3.pdf
[I1] ITU-T Y.3172: https://www.itu.int/rec/T-REC-Y.3172/en
[I2] ITU AI Readiness: https://www.itu.int/epublications/publication/ai-ready-analysis-towards-a-standardized-readiness-framework
[G1] WHO: https://www.who.int/publications/b/70584
[G2] EU AI Act: https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng
Original submission: Government Second Brain in Healthcare, initial technical submission; project repository: https://github.com/MahmoudAlaaOmran/UAE-AI-SecondBrain-Government-Healthcare
AWS: https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/docker-quickstart.html

## V3 release notes and open gates
See ACCEPTANCE.md for the slide-by-slide acceptance status, KNOWLEDGE.md for source ingestion, API.md for the actual endpoints, AWS.md for deployment, and DEMO.md for the script. Public EHS service cards specify urgent/normal/complex durations of 1/5/15 working days. No actual data or approvals were received. Browser screenshot capture was blocked. Full upstream reference code, public document downloads, distributed vector database, dense and model evaluation, cloud deployment and video are outstanding. All diagrams numbered 01–07 are V2 conceptual references; 08 is the V3 implemented architecture.

## 13. Federal AI governance and omnichannel intelligence
### Omnichannel institutional intelligence — V3.2

The following are proposed integration sources; actual APIs, ownership and availability need validation. All prototype inputs are synthetic. No actual data source is connected.

| Source | Purpose | Minimum authorized data | Proposed owner | Proposed connector |
|---|---|---|---|---|
| Customer Pulse | Customer satisfaction and experience signals | Survey responses; service, channel and period aggregates | Customer experience | Scheduled approved aggregate export |
| National CRM | Cross-government complaints and requests | Case reference, category, status, referral, service | Federal platform owner and entity CX | Authorized read-only API; data-sharing agreement |
| Entity CRM | Entity-level complaint and inquiry management | Case status, SLA, routing and resolution metadata | Entity CX | Authorized read-only API |
| Contact center | Interaction and operational metrics | Queue, wait time, disposition and service topic | Contact center owner | Approved aggregate export |
| Digital feedback forms | Feedback submitted through digital channels | Rating, category, service reference; redacted text only | Digital channels and CX | Approved API or batch export |
| Calls | Voice-of-customer signals | Approved redacted transcript themes or call disposition; no raw audio in sandbox | Contact center and privacy | Restricted transcription pipeline; aggregate export |
| Mystery shopper | Independent service quality observations | Assessment criteria, score, service, channel, period | Service quality | Approved assessment export |
| Service transactions | Completion, rejection, repeat visits and journey friction | Aggregated transaction outcome, duration, stage and channel | Service owner and analytics | Approved read-only event or aggregate API |
| Initiatives | Improvement actions and strategic projects | Initiative ID, owner, milestone, outcome indicator | Strategy / PMO | Approved project register export |
| Internal policies | Entity procedures, authority and SLA definitions | Version, owner, classification, applicability and approval | Policy owner | Restricted document connector; approved extracts only |
| External policies | Legislation, regulations and external guidance | Issuer, authority, jurisdiction, dates and reference | Legal / policy owner | Verified public documents or authorized restricted sources |
| Website | Web journey and service experience signals | Page/service, stage, aggregate funnel and accessibility indicators | Digital channels | Approved analytics API; no raw tracking IDs |
| Mobile app | App journeys and service experience signals | Screen/service, aggregate completion, errors and feedback | Digital channels | Approved analytics API; no device identifiers |
| Google Reviews | Public customer experience themes | Approved aggregate themes; no reviewer identifiers | Customer experience | Approved public-source analysis |
| KPI performance | Service and operational performance | Aggregated indicators, period and service | Performance owner | Approved reporting API or export |
| HR system | Staffing and capacity context | Approved staffing aggregates; no employee records | HR | Approved aggregate export |
| Wareed EMR | Healthcare service and clinical context | Approved de-identified aggregate indicators; no patient records | Clinical data owner | Authorized aggregate interface |

## Data flow and business rules
1. Each source keeps system-of-record ownership; an approved adapter uses a scoped service identity, read-only contract and encrypted transport. Validate schema, provenance, source timestamp, lawful purpose, classification, retention and access before ingestion. Quarantine unapproved content; do not index sensitive raw records.
2. Normalize service ID, source event ID, channel, entity, event type, time, classification, purpose, correlation ID and approved measures. Correlate only explicitly linked cases, preserve source lineage and distinguish contact events from unique complaints. Do not infer identities or assume National and Entity CRM counts are additive. Call audio/transcripts and medical evidence stay restricted; no raw audio, clinical details, device IDs or tracking identifiers are exported.
3. Separate feedback/complaint and operational events from initiatives and policies. Join service-level aggregates with authorized initiatives, versioned policy citations and transaction denominators. Compare like periods and channels; distinguish a correlation from a root cause.
4. Route potential clinical harm to authorized clinical governance; ordinary service issues to CX/service owner. Keep rights, deadlines and human decision responsibility. Propose improvement initiatives, track outcome measures, and feed approved learning back into institutional memory.
5. PMO layer receives only approved aggregate metrics; thresholds, suppression, cross-entity authorization and no raw clinical or customer details are required.

## Working demonstration
`/api/channels` lists 17 proposed source categories. `/api/channel-intelligence` correlates 14 fixed synthetic signals into 12 distinct theme correlations (one explicitly linked national/entity CRM pair and one contact-center/call pair). This is not a complaint count, actual EHS evidence or AI accuracy metric. Policies and initiatives are context, not counted. The browser exposes the result and source catalog. Production adapters, access control, identity resolution and governed joins remain proposed.

![Initial 13-source omnichannel reference architecture](diagrams/09-omnichannel.png)

The current 17-source catalog is defined in `data/channels.json`.

### Federal AI governance alignment

Federal Decree-Law No. (7) of 2026 concerning the Use of Artificial Intelligence Systems in Federal Entities (working English translation); issued 1 October 2026 (Arabic reference text). Arabic reference text; Gazette publication and public redistribution permission not independently verified. Mapping is a design interpretation, not a legal determination. Original PDF excluded from release; not indexed or sent to external models. Public distribution requires authorization.

| Article | Topic | Source requirement (paraphrase) | Proposed control and alignment | Implementation status |
|---|---|---|---|---|
| 1 | Definitions | Define system capabilities, assistant AI autonomy, tools, roles and accountable federal entities. | Inventory and capability declaration; classify by actual behavior. | Documented; inventory workflow proposed |
| 2 | Objectives | Efficiency, service quality, lawfulness, accountability, oversight, mandate protection, information protection and fairness. | Measure routing quality and service outcomes; prohibit unsafe decisions; fairness benchmark. | Synthetic safety tests; fairness and outcomes pending |
| 3 | Scope | Federal work, committees and delegated activities; exception for non-autonomous analysis/content/suggestion tools and specified private-sector/free-zone uses. | Assess each deployment and delegated/vendor activity; advisory-only sandbox may fall outside scope; legal review required. | Scope decision support documented; no legal determination |
| 4 | Controls | Cabinet may issue general, special and professional-use controls. | Versioned control registry and sector configuration; hold release until applicable requirements verified. | Design only; implementing decisions not verified |
| 5 | Limits of use | Preserve statutory authority and discretionary powers; assess risk before/during use; disclose material AI involvement in legally effective individual actions; proportionate human oversight. | No clinical liability/eligibility decisions; require human review; proposed risk register, disclosure workflow and approval record. | Baseline gates tested; authenticated approvals, risk lifecycle and disclosure pending |
| 6 | Legal safeguards | Do not impair legal guarantees, procedures, deadlines, rights, powers, grievance, objection, appeal or review. | Preserve human complaint/appeal route, original deadlines and case continuity; never auto-close or auto-reject. | No autonomous closure/rejection; deadline and appeal integration proposed |
| 7 | Data protection | Limit access to authorized necessary purpose; respect classification and processing restrictions; prevent unauthorized access, use, disclosure or modification. | T2 block and no external inference on restricted event; production purpose/role filters, minimization, access controls and secure connectors. | Synthetic T2 tested; real classification/access enforcement pending |
| 8 | Regularization | Existing in-scope federal systems at commencement must regularize within one year of commencement, subject to Cabinet extension. | Inventory, gap register and remediation plan; deadline only after verified effective date. | Proposed; effective date unverified |
| 9 | Implementing decisions | Cabinet issues decisions necessary for implementation. | Register implementing decisions, owner and effective date; review before deployment. | Proposed; not verified |
| 10 | Repeals | Conflicting provisions repealed to extent of conflict. | Flag policy conflicts; refer to competent legal owner; no automatic legal precedence determination. | T3 synthetic hold tested; legal conflict resolution pending |
| 11 | Publication and commencement | Publication in Official Gazette; effective following day. | Require verified Gazette date and approved version; no inferred effective date. | Reference text available; publication not independently verified |

## Validation and release conditions
T2 tests a synthetic flag and does not prove general DLP. T3 retains T2 veto and now disables external inference while the prior block remains. No real risk assessment, approval, appeal, disclosure, access enforcement or regulatory certification is implemented. Legal owner must confirm Article 3 scope, Gazette publication, effective date and any Cabinet decisions; the one-year Article 8 period starts at commencement, not issuance. Public distribution of the decree or its mapping requires authorization. No inferred PMO statutory mandate.


## V3.2 current release evidence
17 proposed channels (including Google Reviews, KPI performance, HR and Wareed approved aggregates); 14 synthetic events, 12 distinct correlations. 23/23 unit tests and 16/16 direct API handler checks passed in the recorded V3.2 test run; nine offline screens interaction-tested. See test-results.txt and screenshots/. Full corpus, upstream ITU code, distributed storage, enhanced AI and live AWS remain unverified or incomplete. See ACCEPTANCE.md for project requirements and validation traceability.
