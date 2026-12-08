# Omnichannel institutional intelligence — V3.2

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

