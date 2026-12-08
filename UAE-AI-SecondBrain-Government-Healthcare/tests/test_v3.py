import tempfile,unittest,json,hashlib
from pathlib import Path
from gsb import v3
class V3(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.old=v3.DB;v3.DB=Path(self.tmp.name)/'test.db'
 def tearDown(self):v3.DB=self.old;self.tmp.cleanup()
 def test_sequence(self):
  r=v3.start(); i=r['id']
  with self.assertRaises(ValueError):v3.advance(i,2)
  a=v3.advance(i,1); self.assertEqual(a['stage'],1);self.assertEqual(len(a['events']),1);self.assertTrue(any(x['status']=='not notified' for x in a['events'][0]['case']['agents']))
  b=v3.advance(i,2);self.assertEqual(b['events'][-1]['case']['decision'],'BLOCK')
  c=v3.advance(i,3);self.assertIn('automatic rejection',c['events'][-1]['case']['denied']);self.assertIn('external transfer',c['events'][-1]['case']['denied']);self.assertEqual(v3.state(i),c)
  for e in c['events']:
   x=dict(e); h=x.pop('hash');self.assertEqual(h,hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False).encode()).hexdigest())
  self.assertEqual(c['events'][2]['previous_hash'],c['events'][1]['hash'])
  with self.assertRaises(ValueError):v3.advance(i,3)
 def test_roles(self):self.assertEqual(len(v3.evaluate('C1')['agents']),6)
 def test_clinical(self):self.assertIn('medical negligence determination',v3.evaluate('C2')['denied'])
 def test_arabic(self):self.assertIn('EHS-M',[x['id'] for x in v3.search('شكوى طبية تشخيص')])
 def test_country(self):self.assertEqual(v3.search('complaints',country='OTHER'),[])
 def test_sector(self):self.assertNotIn('EHS-M',[x['id'] for x in v3.search('medical complaints','education')])
 def test_federation(self):self.assertNotIn('patient',json.dumps(v3.federation()))
 def test_t2_no_llm(self):
  from unittest.mock import patch
  with patch('gsb.v3.bedrock',side_effect=AssertionError('must not invoke')):self.assertEqual(v3.evaluate('T2')['decision'],'BLOCK')
if __name__=='__main__':unittest.main()
