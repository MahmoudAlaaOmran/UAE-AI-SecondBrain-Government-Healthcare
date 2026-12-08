"""Fixed synthetic signals; no live connector, raw data or autonomous action."""
import json
from collections import Counter
from .engine import ROOT
def load(name):return json.loads((ROOT/'data'/name).read_text())
def catalog():return {'status':'Proposed connectors; no live data', 'sources':load('channels.json')}
def governance():return load('governance_mapping.json')
def intelligence():
 rows=load('channel_signals.json'); groups={}
 for row in rows:
  groups.setdefault((row['theme'],row['correlation_id']),set()).add(row['source'])
 counts=Counter(theme for theme,_ in groups)
 return {'status':'Synthetic fixtures only; signals are not complaint counts or EHS metrics','raw_signals':len(rows),'distinct_theme_correlations':len(groups),'themes':[{'theme':k,'distinct_correlations':v,'channels':sorted({x['source'] for x in rows if x['theme']==k})} for k,v in sorted(counts.items())],'rule':'Explicit synthetic correlation IDs only; no identity matching. Initiatives and policies are context, not counted as complaints.','action':'Service owner reviews corroborating evidence and may link an approved improvement initiative; no causal claim or automatic action.'}


def replay_feed(step=0):
    rows=load('channel_signals.json')
    if type(step) is not int or not 0 <= step <= len(rows): raise ValueError('invalid replay step')
    seen=set(); events=[]
    for i,row in enumerate(rows[:step],1):
        key=(row['theme'],row['correlation_id']); duplicate=key in seen; seen.add(key)
        events.append({**row,'sequence':i,'duplicate':duplicate})
    return {'mode':'synthetic replay; not a live connector','step':step,'total':len(rows),'distinct':len(seen),'events':events}
