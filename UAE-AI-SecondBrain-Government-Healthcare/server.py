from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlparse,parse_qs
import json,os,hashlib,base64,re
from gsb.v3 import evaluate,search,CASES,ROOT,start,state,advance,federation
from gsb.channels import catalog,governance,intelligence,replay_feed
class Handler(BaseHTTPRequestHandler):
 def respond(self,data,status=200,content='application/json; charset=utf-8'):
  body=json.dumps(data,ensure_ascii=False).encode() if not isinstance(data,bytes) else data
  self.send_response(status); self.send_header('Content-Type',content); self.send_header('Content-Length',str(len(body))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Content-Security-Policy', self.policy(body,content)); self.end_headers(); self.wfile.write(body)
 def policy(self,body,content):
  scripts=[]; styles=[]
  if content.startswith('text/html'):
   for tag,items in [('script',scripts),('style',styles)]:
    for match in re.findall(rb'<'+tag.encode()+rb'>(.*?)</'+tag.encode()+rb'>',body,re.S):
     items.append("'sha256-"+base64.b64encode(hashlib.sha256(match).digest()).decode()+"'")
  return "default-src 'self'; script-src 'self' "+' '.join(scripts)+"; style-src 'self' "+' '.join(styles)+"; object-src 'none'; frame-ancestors 'none'; img-src 'self' data:"
 def do_GET(self):
  u=urlparse(self.path); q=parse_qs(u.query)
  try:
   if u.path=='/health':return self.respond({'status':'ok','version':'3.2'})
   if u.path=='/api/feed':return self.respond(replay_feed(int(q.get('step',['0'])[0])))
   if u.path=='/api/channels':return self.respond(catalog())
   if u.path=='/api/governance':return self.respond(governance())
   if u.path=='/api/channel-intelligence':return self.respond(intelligence())
   if u.path=='/api/cases':return self.respond({k:{'title':v['title'],'sector':v['sector']} for k,v in CASES.items() if not k.startswith('T')})
   if u.path=='/api/evaluate':
    ident=q.get('id',['C1'])[0]
    if ident not in ('C1','C2','E1'):raise ValueError()
    return self.respond(evaluate(ident))
   if u.path=='/api/run':return self.respond(state(q['id'][0]))
   if u.path=='/api/federation':return self.respond(federation())
   if u.path=='/api/search':
    sector=q.get('sector',['healthcare'])[0]; text=q.get('q',[''])[0]
    if sector not in ('healthcare','education') or len(text)>200:raise ValueError()
    return self.respond(search(text,sector,q.get('country',['UAE'])[0]))
   files={'/':('simulator.html','text/html'),'/simulator.html':('simulator.html','text/html'),'/classic':('index.html','text/html'),'/app.js':('app.js','application/javascript'),'/style.css':('style.css','text/css')}
   if u.path in files:
    f,t=files[u.path];return self.respond((ROOT/'web'/f).read_bytes(),content=t+'; charset=utf-8')
   return self.respond({'error':'not found'},404)
  except (KeyError,ValueError):return self.respond({'error':'invalid request'},400)
  except Exception:return self.respond({'error':'service unavailable; check server configuration'},503)
 def do_POST(self):
  try:
   if self.headers.get('Content-Type')!='application/json':raise ValueError()
   size=int(self.headers.get('Content-Length','0'))
   if not 0<size<=1024:raise ValueError()
   body=json.loads(self.rfile.read(size))
   if not isinstance(body,dict):raise ValueError()
   if self.path=='/api/run':return self.respond(start(),201)
   if self.path=='/api/advance':return self.respond(advance(body['id'],body['stage']))
   return self.respond({'error':'not found'},404)
  except (KeyError,ValueError,TypeError):return self.respond({'error':'invalid request or stage'},400)
  except Exception:return self.respond({'error':'service unavailable'},503)
 def log_message(self,*args):pass
if __name__=='__main__':ThreadingHTTPServer(('0.0.0.0',int(os.getenv('PORT','8080'))),Handler).serve_forever()
