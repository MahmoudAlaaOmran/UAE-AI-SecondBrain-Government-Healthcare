"""Import approved public PDFs/text only. No automatic network requests. Manifest is curated by operator."""
import argparse,json,hashlib,pathlib
p=argparse.ArgumentParser(); p.add_argument('manifest'); p.add_argument('--output',default='data/imported.json'); a=p.parse_args(); manifest=pathlib.Path(a.manifest); rows=[]
for d in json.loads(manifest.read_text()):
 if d['access']!='public' or not d.get('approved_for_indexing'): raise ValueError('Only reviewed public documents')
 path=manifest.parent/d['file']; raw=path.read_bytes(); sha=hashlib.sha256(raw).hexdigest()
 if path.suffix.lower()=='.pdf':
  import fitz
  with fitz.open(path) as pdf: pages=[page.get_text() for page in pdf]
 elif path.suffix.lower() in ('.txt','.md'): pages=[raw.decode('utf-8')]
 else: raise ValueError('PDF, TXT or MD only')
 for i,page in enumerate(pages,1):
  words=page.split()
  for j in range(0,len(words),220):
   text=' '.join(words[j:j+260]); rows.append(dict(id=f"{d['id']}-p{i}-c{j//220}",title=d['title'],text=text,url=d['url'],issuer=d['issuer'],jurisdiction=d['jurisdiction'],sector=d['sector'],access='public',status=d['status'],source_kind='imported public document',version=d['version'],effective_date=d.get('effective_date'),citation_anchor=f'page {i}, chunk {j//220}',checksum=hashlib.sha256(text.encode()).hexdigest(),source_checksum=sha))
pathlib.Path(a.output).write_text(json.dumps(rows,ensure_ascii=False,indent=2)); print('Indexed chunks:',len(rows))
