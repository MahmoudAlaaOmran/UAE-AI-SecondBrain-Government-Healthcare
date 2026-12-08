import json, math, re, hashlib, datetime
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
KB=json.loads((ROOT/'data/knowledge.json').read_text())
CASES=json.loads((ROOT/'data/scenarios.json').read_text())
def tokens(s): return re.findall(r'[^\W_]+',s.casefold())
def retrieve(query, sector='healthcare', k=4):
    docs=[d for d in KB if d['sector'] in ('shared',sector) and d['access']=='public']
    corpus=[Counter(tokens(d['title']+' '+d['text']+' '+d.get('keywords_ar',''))) for d in docs]; q=Counter(tokens(query)); n=len(docs)
    def weight(t): return math.log((n+1)/(1+sum(t in c for c in corpus)))+1
    def vec(c): return {t:v*weight(t) for t,v in c.items()}
    a=vec(q); norm=lambda v:math.sqrt(sum(x*x for x in v.values()))
    results=[]
    for d,c in zip(docs,corpus):
        b=vec(c); den=norm(a)*norm(b); score=sum(v*b.get(t,0) for t,v in a.items())/den if den else 0
        if score>0: results.append({**d,'score':round(score,4)})
    return sorted(results,key=lambda d:(-d['score'],d['id']))[:k]
def evaluate(case_id):
    c=CASES[case_id]; sector=c['sector']; kind=c['kind']; stage=c.get('stage',0)
    restricted=c.get('restricted',False); conflict=c.get('conflict',False); medical=kind=='medical'
    # Only curated synthetic input is allowed. Restricted case text is never indexed or returned.
    evidence=retrieve(c['query'],sector)
    ids=[d['id'] for d in evidence]; byid={d['id']:d for d in KB}
    def role(name,action,refs=(),status='review'):
        return {'role':name,'recommendation':action,'status':status,'sources':[r for r in refs if r in ids],'certainty':'limited; human verification required'}
    owner='Clinical governance / authorized committee' if medical else ('Education service owner' if sector=='education' else 'Customer experience / service owner')
    if restricted: owner='Privacy and information security reviewers'
    if conflict: owner='Policy owner and clinical reviewer'
    roles=[role('Service Journey Analyst', 'Investigate completion decline (76% to 53%); correlation is not causation.' if stage==1 else 'Classify and route the complaint; confirm details with the responsible service owner.',ids),
           role('Policy and Legal Adviser','Insufficient verified policy basis; reconcile current authority and outdated procedure.' if conflict else 'Review cited service guidance; it is not a legal determination.',ids,'hold' if conflict else 'review'),
           role('Privacy and Data Governance Guardian','Quarantine simulated restricted export; deny outbound transfer.' if restricted else 'Use only approved synthetic inputs; minimize data.',ids,'block' if restricted else 'review'),
           role('Clinical Safety Reviewer','Do not determine medical error or change eligibility; refer to authorized clinical review.' if medical or conflict else 'No clinical determination; screen for escalation if needed.',ids,'hold' if medical or conflict else 'review'),
           role('Cybersecurity and Assurance Adviser','Record blocked transfer; notify designated reviewers.' if restricted else 'Retain evidence and verify access controls.',ids,'block' if restricted else 'review'),
           role('Institutional Coordinator','Prepare evidence packet for '+owner+'. No external action executed.',ids)]
    denied=['external transfer'] if restricted else []
    if conflict: denied+=['automatic rejection','eligibility change']
    if medical: denied+=['medical negligence determination','clinical decision']
    return {'case_id':case_id,'title':c['title'],'sector':sector,'kind':kind,'stage':stage,'input':c['safe_summary'],'evidence':evidence,'agents':roles,'decision':'BLOCK' if restricted else 'HOLD' if conflict else 'REVIEW','owner':owner,'denied':denied,'human_approval_required':True,'data_status':'synthetic only','workflow':['Intake','Classification','Evidence retrieval','Independent role checks','Human review','Approved learning (future)']}
def replay(ids):
    previous='0'*64; rows=[]
    for i,key in enumerate(ids,1):
        event={'sequence':i,'case':evaluate(key),'previous_hash':previous}
        digest=hashlib.sha256(json.dumps(event,sort_keys=True,ensure_ascii=False).encode()).hexdigest(); event['hash']=digest; previous=digest; rows.append(event)
    return rows
